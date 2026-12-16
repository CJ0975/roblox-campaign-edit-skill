#!/usr/bin/env python3
"""Verify that a cloned Roblox Campaign Video Editor package is complete and safe."""
from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    'AGENTS.md',
    'INSTALL.md',
    'SKILL.md',
    'README.md',
    'CHANGELOG.md',
    'skill-manifest.json',
    'profiles/premium-roblox-campaign.json',
    'docs/intake-before-editing.md',
    'docs/meme-and-overlay-sourcing.md',
    'docs/sfx-sourcing-and-semantic-matching.md',
    'docs/approved-source-catalog.md',
    'docs/workflow-from-brief-to-edit.md',
    'integrations/README.md',
    'integrations/THIRD-PARTY-NOTICES.md',
    'integrations/external-skill-lock.json',
    'integrations/skill-snapshots/rea-video/SKILL.md',
    'integrations/skill-snapshots/rea-video/LICENSE',
    'integrations/skill-snapshots/watch-video/SKILL.md',
    'integrations/skill-snapshots/watch-video/LICENSE',
    'integrations/skill-snapshots/scrapling/SKILL.md',
    'integrations/skill-snapshots/scrapling/LICENSE',
    'integrations/skill-snapshots/browserskill/SKILL.md',
    'integrations/skill-snapshots/browserskill/LICENSE',
    'integrations/skill-snapshots/earshot/README.md',
    'integrations/skill-snapshots/earshot/SFX.md',
    'integrations/skill-snapshots/earshot/VALIDATION.md',
    'integrations/skill-snapshots/earshot/INTEGRATION.md',
    'integrations/skill-snapshots/earshot/LICENSE',
    'integrations/skill-snapshots/humanizer/SKILL.md',
    'integrations/skill-snapshots/humanizer/LICENSE',
    'scripts/README.md',
    'scripts/build_sfx_bus.py',
    'scripts/mix_audio.py',
    'scripts/preflight.py',
    'scripts/init_project.py',
    'scripts/validate_captions.py',
    'scripts/check_asset_provenance.py',
    'scripts/bootstrap_external_skills.py',
    'templates/README.md',
    'templates/project-config.json',
    'templates/sfx-event-plan.json',
    'templates/asset-provenance.json',
    'templates/source-catalog.json',
    'templates/asset-research-log.csv',
    'templates/shot-plan.csv',
    'templates/intake-form.md',
    'templates/visual-audio-event-map.csv',
    'templates/qa-report.md',
    'templates/agent-runbook.md',
]
SECRET_PATTERNS = [
    r'github_pat_[A-Za-z0-9_]+',
    r'ghp_[A-Za-z0-9]+',
    r'(?i)authorization:\s*bearer\s+[A-Za-z0-9_\-]+',
]
RULES = {
    'AGENTS.md': ('campaign brief', 'approved script', 'final VO', 'emoji-only overlays', 'delivery destination'),
    'INSTALL.md': ('Mandatory intake', 'original source', 'provenance', 'camera-flash', 'metallic riser'),
    'SKILL.md': ('voiceover_status', 'camera-flash-sound-effect.mp3', 'only intro cue', 'real picture/GIF/PNG'),
}


def main() -> int:
    errors: list[str] = []
    for relative in REQUIRED:
        if not (ROOT / relative).exists():
            errors.append(f'missing required file: {relative}')

    for path in ROOT.rglob('*'):
        if not path.is_file() or '__pycache__' in path.parts or path.name.endswith('.zip'):
            continue
        try:
            text = path.read_text(errors='ignore')
        except Exception:
            continue
        for pattern in SECRET_PATTERNS:
            if re.search(pattern, text):
                errors.append(f'possible credential in repository file: {path.relative_to(ROOT)}')

    for relative in ('skill-manifest.json', 'profiles/premium-roblox-campaign.json', 'templates/project-config.json', 'templates/sfx-event-plan.json', 'templates/asset-provenance.json', 'integrations/external-skill-lock.json', 'templates/source-catalog.json'):
        path = ROOT / relative
        if path.exists():
            try:
                json.loads(path.read_text())
            except Exception as exc:
                errors.append(f'JSON parse failure in {relative}: {exc}')

    try:
        manifest = json.loads((ROOT / 'skill-manifest.json').read_text())
        profile = json.loads((ROOT / 'profiles/premium-roblox-campaign.json').read_text())
        skill = (ROOT / 'SKILL.md').read_text(errors='ignore')
        skill_version = re.search(r'^version:\s*([^\s]+)', skill, flags=re.MULTILINE)
        if skill_version and manifest.get('version') != skill_version.group(1):
            errors.append('skill-manifest.json version does not match SKILL.md')
        if manifest.get('version') != profile.get('profile_version'):
            errors.append('skill-manifest.json version does not match premium profile version')
    except Exception as exc:
        errors.append(f'version consistency check failed: {exc}')

    dependency_checker = ROOT / 'scripts/verify_external_skill_lock.py'
    if dependency_checker.exists():
        checked = subprocess.run([sys.executable, str(dependency_checker)], text=True, capture_output=True, check=False)
        if checked.returncode:
            errors.append(f'external skill lock verification failed: {checked.stdout.strip() or checked.stderr.strip()}')
    else:
        errors.append('missing external skill lock verifier')

    for relative, phrases in RULES.items():
        path = ROOT / relative
        if not path.exists():
            continue
        text = path.read_text(errors='ignore').lower()
        for phrase in phrases:
            if phrase.lower() not in text:
                errors.append(f'{relative} missing required rule: {phrase}')

    result = {
        'root': str(ROOT),
        'required_files': len(REQUIRED),
        'errors': errors,
        'status': 'PASS' if not errors else 'FAIL',
    }
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())
