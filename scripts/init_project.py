#!/usr/bin/env python3
"""Create the standard Roblox campaign project workspace.

Usage:
  python scripts/init_project.py --project-dir ../projects/my-campaign --name my-campaign
"""
from __future__ import annotations
import argparse
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--project-dir', required=True)
    ap.add_argument('--name', required=True)
    args = ap.parse_args()
    project = Path(args.project_dir).expanduser().resolve()
    if project.exists() and any(project.iterdir()):
        raise SystemExit(f'Refusing to overwrite non-empty project directory: {project}')
    project.mkdir(parents=True, exist_ok=True)
    for directory in ['brief', 'footage', 'voiceover', 'captions', 'assets', 'work', 'output']:
        (project / directory).mkdir()

    copies = {
        'templates/project-config.json': 'project-config.json',
        'templates/intake-form.md': 'intake-form.md',
        'templates/shot-plan.csv': 'shot-plan.csv',
        'templates/sfx-event-plan.json': 'sfx-event-plan.json',
        'templates/visual-audio-event-map.csv': 'visual-audio-event-map.csv',
        'templates/asset-provenance.json': 'asset-provenance.json',
        'templates/source-catalog.json': 'source-catalog.json',
        'templates/asset-research-log.csv': 'asset-research-log.csv',
        'templates/qa-report.md': 'qa-report.md',
        'templates/agent-runbook.md': 'agent-runbook.md',
    }
    for source, destination in copies.items():
        text = (ROOT / source).read_text().replace('PROJECT_NAME', args.name)
        (project / destination).write_text(text)
    shutil.copytree(ROOT / 'integrations', project / 'integrations')

    (project / 'brief/campaign-brief.md').write_text(
        f'# Campaign brief — {args.name}\n\n'
        'Replace this starter text with the user-approved brief, objective, audience, claims, CTA, date, and references.\n'
    )
    (project / 'brief/reference-links.md').write_text(
        '# Approved references\n\n'
        'Record approved reference URLs, Drive IDs, permissions, and rejected-version notes here.\n'
    )
    (project / 'brief/draft-script.md').write_text(
        '# Draft script\n\n'
        'If the agent drafts from the brief and footage, return this draft to the user for editing. Do not use it as final narration until the user returns and approves the edited version.\n'
    )
    (project / 'brief/approved-script.md').write_text(
        '# Approved script\n\n'
        'Replace this starter text with the exact script approved by the user.\n'
    )

    config = json.loads((project / 'project-config.json').read_text())
    config.update({
        'project': args.name,
        'external_skill_lock': 'integrations/external-skill-lock.json',
        'external_skill_status': 'pending',
        'intake_status': 'pending',
        'brief_inspected': False,
        'footage_inventory_status': 'pending',
        'campaign_requirements_extracted': False,
        'campaign_brief': 'brief/campaign-brief.md',
        'brief_references': 'brief/reference-links.md',
        'intake_form': 'intake-form.md',
        'approved_script': 'brief/approved-script.md',
        'script_origin': 'pending',
        'draft_script_path': 'brief/draft-script.md',
        'user_edited_script_received': False,
        'shot_plan': 'shot-plan.csv',
        'script_approved': False,
        'voiceover_status': 'pending-approval',
        'caption_status': 'pending-approval',
        'selected_assets_confirmed': False,
        'delivery_destination': '',
        'cta_text': '',
        'campaign_date_or_none': '',
        'visual_master': 'footage/approved-or-source-video.mp4',
        'voice_file': 'voiceover/voice-normalized.wav',
        'caption_json': 'captions/approved-captions.json',
        'whisper_json': 'captions/approved-whisper.json',
        'output_video': 'output/final.mp4',
        'output_audio': 'work/final-mix.wav',
        'intro_source': 'assets/camera-flash-sound-effect.mp3',
        'intro_source_confirmed': False,
        'outro_riser_source': 'assets/popular-riser-metallic-sound-effect.mp3',
        'outro_source_confirmed': False,
        'sources': {
            'intro_camera_flash': 'assets/camera-flash-sound-effect.mp3',
            'transition_whoosh': 'assets/woosh-sound-effect.mp3',
            'arrow_ding': 'assets/ding-sound-effect_2.mp3',
            'circle_pop': 'assets/pop_7e9Is8L.mp3',
            'harsh_reaction': 'assets/bruh.mp3',
            'outro_metallic_riser': 'assets/popular-riser-metallic-sound-effect.mp3',
        },
        'events_file': 'sfx-event-plan.json',
        'visual_audio_event_map': 'visual-audio-event-map.csv',
        'asset_provenance': 'asset-provenance.json',
        'asset_research_log': 'asset-research-log.csv',
        'source_catalog': 'source-catalog.json',
        'visual_asset_policy': 'real-picture-or-gif-overlays-no-emoji-substitutes',
    })
    (project / 'project-config.json').write_text(json.dumps(config, indent=2) + '\n')
    (project / 'PROJECT_README.md').write_text(
        f'''# {args.name}

This workspace was initialized by the Roblox Campaign Video Editor skill.

Do not edit before verifying the external skill stack, completing the intake, approving the script and final VO, approving captions, confirming selected real assets, and confirming delivery requirements.

The starter state is intentionally invalid. Complete the files and set the approval/status fields in `project-config.json`; verify the external runtime/agent capabilities and set `external_skill_status` to `verified`; then run all checks:

```bash
python /path/to/roblox-campaign-edit-skill/scripts/verify_external_skill_lock.py --lock integrations/external-skill-lock.json --root .
python /path/to/roblox-campaign-edit-skill/scripts/preflight.py --config project-config.json
python /path/to/roblox-campaign-edit-skill/scripts/check_asset_provenance.py --provenance asset-provenance.json --research-log asset-research-log.csv
```
'''
    )
    print(json.dumps({
        'project_dir': str(project),
        'status': 'initialized',
        'next': 'complete intake, approve script/VO/captions, source real assets, confirm delivery, then run preflight',
    }, indent=2))


if __name__ == '__main__':
    main()
