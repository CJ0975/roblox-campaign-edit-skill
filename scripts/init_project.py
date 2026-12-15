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
    for d in ['footage', 'voiceover', 'captions', 'assets', 'work', 'output']:
        (project / d).mkdir()
    copies = {
        'templates/project-config.json': 'project-config.json',
        'templates/shot-plan.csv': 'shot-plan.csv',
        'templates/sfx-event-plan.json': 'sfx-event-plan.json',
        'templates/asset-provenance.json': 'asset-provenance.json',
        'templates/qa-report.md': 'qa-report.md',
        'templates/agent-runbook.md': 'agent-runbook.md'
    }
    for src, dst in copies.items():
        text = (ROOT / src).read_text()
        text = text.replace('PROJECT_NAME', args.name).replace('PROJECT_NAME', args.name)
        (project / dst).write_text(text)
    config = json.loads((project / 'project-config.json').read_text())
    config['project'] = args.name
    config['visual_master'] = 'footage/approved-visual-master.mp4'
    config['voice_file'] = 'voiceover/voice-normalized.wav'
    config['caption_json'] = 'captions/approved-captions.json'
    config['whisper_json'] = 'captions/approved-whisper.json'
    config['output_video'] = 'output/final.mp4'
    config['output_audio'] = 'work/full-mix.wav'
    config['events_file'] = 'sfx-event-plan.json'
    config['intro_source'] = 'assets/camera-flash-sound-effect.mp3'
    config['outro_riser_source'] = 'assets/popular-riser-metallic-sound-effect.mp3'
    (project / 'project-config.json').write_text(json.dumps(config, indent=2) + '\n')
    (project / 'PROJECT_README.md').write_text(f'''# {args.name}\n\nThis workspace was initialized by the Roblox Campaign Video Editor skill.\n\nRead `agent-runbook.md`, then run:\n\n```bash\npython /path/to/roblox-campaign-edit-skill/scripts/preflight.py --config project-config.json\n```\n''')
    print(json.dumps({'project_dir': str(project), 'status': 'initialized', 'next': 'fill media paths and run preflight'}, indent=2))

if __name__ == '__main__': main()
