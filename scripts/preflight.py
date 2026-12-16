#!/usr/bin/env python3
"""Fail-fast validation for a campaign before the AI agent renders."""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
import sys
from pathlib import Path


PLACEHOLDER = re.compile(
    r'(PROJECT_NAME|SOURCE_ID|SOURCE_URL|URL_OR_ID|FOOTAGE_ID|PLACEHOLDER|'
    r'approved-or-source|path/to/|TBD|TODO|yes/no|MEASURE|EVENT_GAIN|VIDEO_END_MINUS_OFFSET|'
    r'example\.png)',
    re.IGNORECASE,
)
STARTER_TEXT = re.compile(
    r'(replace this starter|replace this with|record approved|do not edit the timeline|'
    r'complete this before editing|record reference URLs)',
    re.IGNORECASE,
)


def resolve(ref: object, base: Path) -> Path:
    path = Path(str(ref)).expanduser()
    return path if path.is_absolute() else (base / path).resolve()


def is_blank(value: object) -> bool:
    return value is None or str(value).strip() == ''


def is_placeholder(value: object) -> bool:
    return is_blank(value) or bool(PLACEHOLDER.search(str(value)))


def truthy(value: object) -> bool:
    return value is True or str(value).strip().lower() in {'true', 'yes', 'approved', 'confirmed', 'complete'}


def check_input_file(cfg: dict, key: str, base: Path, errors: list[str], text_gate: bool = False) -> Path | None:
    ref = cfg.get(key)
    if is_placeholder(ref):
        errors.append(f'missing or placeholder config field: {key}')
        return None
    path = resolve(ref, base)
    if not path.exists():
        errors.append(f'missing input {key}: {path}')
        return None
    if not path.is_file():
        errors.append(f'input {key} is not a file: {path}')
        return None
    if path.stat().st_size == 0:
        errors.append(f'input {key} is empty: {path}')
        return None
    if text_gate:
        try:
            text = path.read_text(errors='ignore')
        except Exception as exc:
            errors.append(f'cannot read text input {key}: {exc}')
        else:
            lines = []
            for line in text.splitlines():
                if line.lstrip().startswith('#') or STARTER_TEXT.search(line):
                    continue
                lines.append(line)
            body = '\n'.join(lines).strip()
            if len(body) < 10 or PLACEHOLDER.search(body):
                errors.append(f'input {key} still contains starter/placeholder text: {path}')
    return path


def check_intake_form(path: Path, errors: list[str]) -> None:
    """Reject an intake form that still has blank answers or unchecked gates."""
    text = path.read_text(errors='ignore')
    blank_answers = re.findall(r'^\s*-\s+[^\n:]+:\s*$', text, flags=re.MULTILINE)
    if blank_answers:
        errors.append(f'intake form has blank answers: {path}')
    if re.search(r'^\s*-\s*\[ \]', text, flags=re.MULTILINE):
        errors.append(f'intake form has unchecked approval gates: {path}')
    if re.search(r'\byes/no\b', text, flags=re.IGNORECASE):
        errors.append(f'intake form still contains yes/no placeholders: {path}')


def check_event_plan(cfg: dict, base: Path, errors: list[str]) -> None:
    events_path = check_input_file(cfg, 'events_file', base, errors)
    if events_path is None:
        return
    try:
        plan = json.loads(events_path.read_text())
    except Exception as exc:
        errors.append(f'cannot parse event plan: {exc}')
        return
    events = plan.get('events', [])
    if not isinstance(events, list) or not events:
        errors.append('event plan has no events')
        return
    sources = cfg.get('sources', {})
    if not isinstance(sources, dict):
        errors.append('config sources must be an object mapping semantic keys to local files')
        sources = {}
    duration = float(cfg.get('duration_seconds', 0) or 0)
    resolved_sources: dict[str, Path] = {}
    for key, ref in sources.items():
        if not is_placeholder(ref):
            resolved_sources[str(key)] = resolve(ref, base)

    intro_events = []
    riser_events = []
    for index, event in enumerate(events):
        label = event.get('name') or str(index)
        for field in ('name', 'source', 'visual_event', 'semantic_match'):
            if is_placeholder(event.get(field)):
                errors.append(f'event {label} missing or unresolved {field}')
        try:
            time = float(event.get('time'))
            if time < 0 or (duration > 0 and time >= duration):
                errors.append(f'event {label} time is outside the video: {time}')
        except Exception:
            errors.append(f'event {label} time must be numeric')
        source_ref = event.get('source')
        if source_ref in sources:
            source_path = resolved_sources.get(str(source_ref))
            if source_path is None:
                errors.append(f'event {label} source is unresolved: {source_ref}')
            elif not source_path.exists():
                errors.append(f'event {label} source file is missing: {source_path}')
            elif source_path.stat().st_size == 0:
                errors.append(f'event {label} source file is empty: {source_path}')
        elif not is_placeholder(source_ref):
            source_path = resolve(source_ref, events_path.parent)
            if not source_path.exists():
                errors.append(f'event {label} source file is missing: {source_path}')
        name = str(event.get('name', '')).lower()
        if 'camera-flash' in name or 'intro' in name:
            intro_events.append(event)
        if event.get('end_at') == 'video_end' or 'riser' in name:
            riser_events.append(event)

    numeric_times = []
    for event in events:
        try:
            numeric_times.append(float(event.get('time')))
        except Exception:
            continue
    if not any(abs(value) < 0.001 for value in numeric_times):
        errors.append('event plan has no 0.00s intro cue')
    intro_source = str(cfg.get('intro_source', '')).lower()
    if 'camera-flash' in intro_source:
        competing = []
        for event in events:
            try:
                event_time = float(event.get('time'))
            except Exception:
                continue
            if 0.10 < event_time < 0.30 and ('pop' in str(event.get('name', '')).lower() or 'impact' in str(event.get('name', '')).lower()):
                competing.append(event)
        if competing:
            errors.append('camera-flash-only intro cannot contain a competing 0.10–0.30s intro pop/impact')
    intro_times = []
    for event in intro_events:
        try:
            intro_times.append(float(event.get('time')))
        except Exception:
            continue
    if not intro_events or not any(abs(value) < 0.001 for value in intro_times):
        errors.append('camera-flash intro event must be at 0.00s')
    if not riser_events or not any(event.get('end_at') == 'video_end' for event in riser_events):
        errors.append('event plan must include a metallic riser marked end_at=video_end')


def check_event_map(cfg: dict, base: Path, errors: list[str]) -> None:
    map_path = check_input_file(cfg, 'visual_audio_event_map', base, errors)
    if map_path is None:
        return
    try:
        with map_path.open(newline='') as handle:
            rows = list(csv.DictReader(handle))
    except Exception as exc:
        errors.append(f'cannot parse visual-audio-event-map.csv: {exc}')
        return
    if not rows:
        errors.append('visual-audio-event-map.csv has no event rows')
        return
    required = ('visual_event', 'first_visible_time', 'visual_asset', 'sfx_source', 'sfx_onset_time', 'semantic_match', 'provenance_recorded')
    for row in rows:
        label = row.get('event_id') or 'unknown'
        for key in required:
            if is_placeholder(row.get(key)):
                errors.append(f'event map row {label} missing or unresolved {key}')
        if str(row.get('provenance_recorded', '')).strip().lower() not in {'yes', 'true', 'confirmed'}:
            errors.append(f'event map row {label} must record provenance before editing')


def check_external_lock(cfg: dict, base: Path, errors: list[str]) -> None:
    lock = check_input_file(cfg, 'external_skill_lock', base, errors)
    if lock is None:
        return
    checker = Path(__file__).with_name('verify_external_skill_lock.py')
    completed = subprocess.run(
        [sys.executable, str(checker), '--lock', str(lock), '--root', str(base)],
        text=True,
        capture_output=True,
        check=False,
    )
    if completed.returncode:
        try:
            result = json.loads(completed.stdout)
            for error in result.get('errors', []):
                errors.append(f'external skill lock: {error}')
        except Exception:
            errors.append(f'external skill lock verifier failed: {completed.stdout.strip() or completed.stderr.strip()}')


def check_provenance(cfg: dict, base: Path, errors: list[str]) -> None:
    provenance = check_input_file(cfg, 'asset_provenance', base, errors)
    research = check_input_file(cfg, 'asset_research_log', base, errors)
    if provenance is None or research is None:
        return
    checker = Path(__file__).with_name('check_asset_provenance.py')
    completed = subprocess.run(
        [sys.executable, str(checker), '--provenance', str(provenance), '--research-log', str(research)],
        text=True,
        capture_output=True,
        check=False,
    )
    try:
        result = json.loads(completed.stdout)
    except Exception:
        errors.append(f'asset provenance checker did not return JSON: {completed.stdout.strip() or completed.stderr.strip()}')
        return
    for error in result.get('errors', []):
        errors.append(f'asset provenance: {error}')


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    args = ap.parse_args()
    config_path = Path(args.config).expanduser().resolve()
    errors: list[str] = []
    warnings: list[str] = []
    try:
        cfg = json.loads(config_path.read_text())
    except Exception as exc:
        print(json.dumps({'config': str(config_path), 'errors': [f'cannot parse config: {exc}'], 'status': 'FAIL'}, indent=2))
        return 1
    base = config_path.parent

    required_fields = [
        'project', 'external_skill_lock', 'external_skill_status', 'intake_status', 'campaign_brief', 'brief_references', 'intake_form', 'approved_script',
        'shot_plan', 'script_approved', 'voiceover_status', 'caption_status', 'selected_assets_confirmed',
        'delivery_destination', 'cta_text', 'campaign_date_or_none', 'duration_seconds', 'sample_rate',
        'visual_master', 'voice_file', 'caption_json', 'whisper_json', 'output_video', 'output_audio',
        'intro_source', 'outro_riser_source', 'events_file', 'visual_audio_event_map', 'asset_provenance',
        'asset_research_log', 'visual_asset_policy',
    ]
    for key in required_fields:
        if key not in cfg or cfg[key] is None or (isinstance(cfg[key], str) and cfg[key].strip() == ''):
            errors.append(f'missing config field: {key}')
        elif isinstance(cfg[key], str) and PLACEHOLDER.search(cfg[key]):
            errors.append(f'placeholder remains in config field: {key}')

    if cfg.get('external_skill_status') != 'verified':
        errors.append('external_skill_status must be verified before editing')
    if cfg.get('intake_status') != 'complete':
        errors.append('intake_status must be complete before editing')
    if cfg.get('script_approved') is not True:
        errors.append('script_approved must be true before editing')
    if cfg.get('voiceover_status') != 'approved':
        errors.append('voiceover_status must be approved before editing')
    if cfg.get('caption_status') != 'approved':
        errors.append('caption_status must be approved before editing')
    if cfg.get('selected_assets_confirmed') is not True:
        errors.append('selected_assets_confirmed must be true before editing')
    if cfg.get('intro_source_confirmed') is not True:
        errors.append('intro_source_confirmed must be true')
    if cfg.get('outro_source_confirmed') is not True:
        errors.append('outro_source_confirmed must be true')
    if cfg.get('visual_asset_policy') != 'real-picture-or-gif-overlays-no-emoji-substitutes':
        errors.append('visual_asset_policy must forbid emoji substitutions')

    text_inputs = {'campaign_brief', 'brief_references', 'intake_form', 'approved_script'}
    input_keys = [
        'external_skill_lock', 'campaign_brief', 'brief_references', 'intake_form', 'approved_script', 'shot_plan', 'visual_master',
        'voice_file', 'caption_json', 'whisper_json', 'intro_source', 'outro_riser_source', 'events_file',
        'visual_audio_event_map', 'asset_provenance', 'asset_research_log',
    ]
    checked: dict[str, Path | None] = {}
    for key in input_keys:
        if key in cfg and cfg[key]:
            checked[key] = check_input_file(cfg, key, base, errors, text_gate=key in text_inputs)

    try:
        if float(cfg.get('duration_seconds', 0)) <= 0:
            errors.append('duration_seconds must be positive')
    except Exception:
        errors.append('duration_seconds must be numeric')
    try:
        if int(cfg.get('sample_rate', 0)) != 48000:
            warnings.append('reference workflow expects 48000Hz audio')
    except Exception:
        errors.append('sample_rate must be numeric')

    check_external_lock(cfg, base, errors)
    if checked.get('shot_plan'):
        shot_text = checked['shot_plan'].read_text(errors='ignore')
        if PLACEHOLDER.search(shot_text):
            errors.append('shot-plan.csv still contains unresolved source/path placeholders')
    if checked.get('intake_form'):
        check_intake_form(checked['intake_form'], errors)

    check_event_plan(cfg, base, errors)
    check_event_map(cfg, base, errors)
    check_provenance(cfg, base, errors)

    result = {
        'project': cfg.get('project'),
        'config': str(config_path),
        'errors': errors,
        'warnings': warnings,
        'status': 'PASS' if not errors else 'FAIL',
    }
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())
