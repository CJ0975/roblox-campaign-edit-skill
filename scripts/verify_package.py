#!/usr/bin/env python3
"""Verify that a cloned Roblox Campaign Video Editor package is complete and safe."""
from __future__ import annotations
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = [
    'AGENTS.md', 'INSTALL.md', 'SKILL.md', 'README.md', 'CHANGELOG.md',
    'skill-manifest.json', 'profiles/premium-roblox-campaign.json',
    'scripts/build_sfx_bus.py', 'scripts/mix_audio.py', 'scripts/preflight.py',
    'scripts/init_project.py', 'scripts/validate_captions.py',
    'templates/project-config.json', 'templates/sfx-event-plan.json',
    'templates/qa-report.md', 'templates/agent-runbook.md'
]
SECRET_PATTERNS = [r'github_pat_[A-Za-z0-9_]+', r'ghp_[A-Za-z0-9]+', r'(?i)authorization:\s*bearer\s+[A-Za-z0-9_\-]+']

def main():
    errors = []
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            errors.append(f'missing required file: {rel}')
    for path in ROOT.rglob('*'):
        if not path.is_file() or '__pycache__' in path.parts or path.name.endswith('.zip'):
            continue
        try: text = path.read_text(errors='ignore')
        except Exception: continue
        for pat in SECRET_PATTERNS:
            if re.search(pat, text):
                errors.append(f'possible credential in repository file: {path.relative_to(ROOT)}')
    try:
        json.loads((ROOT / 'skill-manifest.json').read_text())
        json.loads((ROOT / 'profiles/premium-roblox-campaign.json').read_text())
        json.loads((ROOT / 'templates/project-config.json').read_text())
        json.loads((ROOT / 'templates/sfx-event-plan.json').read_text())
    except Exception as exc:
        errors.append(f'JSON parse failure: {exc}')
    skill = (ROOT / 'SKILL.md').read_text(errors='ignore') if (ROOT / 'SKILL.md').exists() else ''
    if 'camera-flash-sound-effect.mp3' not in skill:
        errors.append('SKILL.md does not mention the approved camera-flash intro source')
    if 'only intro cue' not in skill:
        errors.append('SKILL.md does not enforce the camera-flash-only intro rule')
    result = {'root': str(ROOT), 'required_files': len(REQUIRED), 'errors': errors, 'status': 'PASS' if not errors else 'FAIL'}
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1

if __name__ == '__main__': sys.exit(main())
