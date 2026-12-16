#!/usr/bin/env python3
"""Fetch the exact locked external skill repositories without installing or executing them.

This script only clones and checks out pinned commits. It does not run third-party
setup scripts, install packages, open browsers, or handle credentials.
"""
from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def run(command: list[str], cwd: Path | None = None) -> str:
    completed = subprocess.run(command, cwd=cwd, text=True, capture_output=True, check=False)
    if completed.returncode:
        raise RuntimeError(f"command failed: {' '.join(command)}\n{completed.stderr.strip()}")
    return completed.stdout.strip()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--lock', default=str(ROOT / 'integrations/external-skill-lock.json'))
    ap.add_argument('--destination', default=str(ROOT / 'third_party/external-runtimes'))
    ap.add_argument('--id', action='append', dest='ids', help='bootstrap only this dependency id; repeatable')
    args = ap.parse_args()
    lock_path = Path(args.lock).expanduser().resolve()
    destination = Path(args.destination).expanduser().resolve()
    data = json.loads(lock_path.read_text())
    wanted = set(args.ids or [dep['id'] for dep in data['dependencies']])
    dependencies = [dep for dep in data['dependencies'] if dep['id'] in wanted]
    missing = wanted - {dep['id'] for dep in dependencies}
    if missing:
        raise SystemExit(f'unknown dependency id(s): {sorted(missing)}')
    if shutil.which('git') is None:
        raise SystemExit('git is required to bootstrap pinned external repositories')

    destination.mkdir(parents=True, exist_ok=True)
    results = []
    for dep in dependencies:
        target = destination / dep['id']
        commit = dep['commit']
        if target.exists() and (target / '.git').exists():
            current = run(['git', 'rev-parse', 'HEAD'], cwd=target)
            if current == commit:
                results.append({'id': dep['id'], 'path': str(target), 'commit': current, 'status': 'already-pinned'})
                continue
            raise SystemExit(f'refusing to overwrite existing repository at {target}; current HEAD is {current}')
        if target.exists() and any(target.iterdir()):
            raise SystemExit(f'refusing to overwrite non-empty directory: {target}')
        target.parent.mkdir(parents=True, exist_ok=True)
        run(['git', 'clone', '--filter=blob:none', '--no-checkout', '--no-tags', dep['repository'], str(target)])
        run(['git', 'fetch', '--depth', '1', 'origin', commit], cwd=target)
        run(['git', 'checkout', '--detach', commit], cwd=target)
        current = run(['git', 'rev-parse', 'HEAD'], cwd=target)
        if current != commit:
            raise SystemExit(f'commit verification failed for {dep["id"]}: {current} != {commit}')
        results.append({'id': dep['id'], 'path': str(target), 'commit': current, 'status': 'bootstrapped'})

    print(json.dumps({'destination': str(destination), 'results': results, 'status': 'PASS'}, indent=2))
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception as exc:
        print(json.dumps({'error': str(exc), 'status': 'FAIL'}, indent=2))
        sys.exit(1)
