#!/usr/bin/env python3
"""Verify pinned external skill references and bundled instruction snapshots.

This does not silently install or execute third-party code. Use the optional
--runtime flag only when the agent environment has approved tool binaries and
you want to record which commands are actually available.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SHA = re.compile(r'^[0-9a-f]{40}$')
REQUIRED_KEYS = ('id', 'repository', 'commit', 'license', 'role', 'required_artifact', 'snapshot', 'runtime_command', 'use_policy')


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--lock', default=str(ROOT / 'integrations/external-skill-lock.json'))
    ap.add_argument('--root', default=str(ROOT), help='package/project root used to resolve snapshot paths')
    ap.add_argument('--runtime', action='store_true', help='report whether simple runtime commands are available')
    args = ap.parse_args()
    lock_path = Path(args.lock).expanduser().resolve()
    root = Path(args.root).expanduser().resolve()
    errors: list[str] = []
    warnings: list[str] = []
    try:
        data = json.loads(lock_path.read_text())
    except Exception as exc:
        print(json.dumps({'errors': [f'cannot parse lock file: {exc}'], 'status': 'FAIL'}, indent=2))
        return 1

    dependencies = data.get('dependencies', [])
    if not isinstance(dependencies, list) or not dependencies:
        errors.append('lock file has no dependencies')
        dependencies = []
    seen: set[str] = set()
    for dep in dependencies:
        label = dep.get('id', '<missing-id>') if isinstance(dep, dict) else '<non-object>'
        if not isinstance(dep, dict):
            errors.append(f'{label} is not an object')
            continue
        for key in REQUIRED_KEYS:
            if not dep.get(key):
                errors.append(f'{label} missing {key}')
        if label in seen:
            errors.append(f'duplicate dependency id: {label}')
        seen.add(label)
        if not str(dep.get('repository', '')).startswith('https://github.com/'):
            errors.append(f'{label} repository must be an HTTPS GitHub URL')
        if not SHA.fullmatch(str(dep.get('commit', ''))):
            errors.append(f'{label} commit is not a 40-character SHA')
        snapshot = dep.get('snapshot')
        if snapshot:
            snapshot_path = (root / snapshot).resolve() if not Path(snapshot).is_absolute() else Path(snapshot)
            if not snapshot_path.exists():
                errors.append(f'{label} snapshot is missing: {snapshot}')
            elif snapshot_path.stat().st_size == 0:
                errors.append(f'{label} snapshot is empty: {snapshot}')
            license_path = snapshot_path.parent / 'LICENSE'
            if not license_path.exists():
                errors.append(f'{label} snapshot directory lacks LICENSE: {license_path.relative_to(ROOT) if license_path.is_relative_to(ROOT) else license_path}')
        if args.runtime:
            command = str(dep.get('runtime_command', '')).split()[0]
            if command.startswith('/') or command in {'python', 'python3'}:
                warnings.append(f'{label}: runtime availability must be verified by its skill/tool host ({command})')
            elif not shutil.which(command):
                warnings.append(f'{label}: runtime command not found on PATH: {command}')

    result = {
        'lock': str(lock_path),
        'dependencies': len(dependencies),
        'errors': errors,
        'warnings': warnings,
        'status': 'PASS' if not errors else 'FAIL',
    }
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())
