#!/usr/bin/env python3
"""Validate selected asset provenance, usage review, and semantic matching.

This is intentionally strict. A search thumbnail, an unresolved template row,
an emoji-only substitute, or an asset that was never downloaded into the
project cannot be treated as a selected production asset.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from pathlib import Path


PLACEHOLDER = re.compile(
    r'(PROJECT_NAME|SOURCE_ID|SOURCE_URL|URL_OR_ID|PLACEHOLDER|PATH_TO|'
    r'EXAMPLE|example\.png|verify usage terms|MEASURE|EVENT_GAIN|VIDEO_END_MINUS_OFFSET)',
    re.IGNORECASE,
)
EMOJI_TYPES = {'emoji', 'emojis', 'emoji-only', 'emoji_only'}
ASSET_KEYS = (
    'asset_id',
    'local_name',
    'local_path',
    'type',
    'source_url_or_drive_id',
    'usage',
    'semantic_match',
    'usage_rights_review',
    'approved',
)
RESEARCH_KEYS = (
    'asset_id',
    'search_query',
    'asset_filename',
    'asset_type',
    'source_page_url_or_drive_id',
    'license_or_usage_note',
    'visual_or_audio_event',
    'why_this_asset_matches',
    'downloaded_path',
)


def missing(value: object) -> bool:
    return value is None or str(value).strip() == ''


def placeholder(value: object) -> bool:
    return missing(value) or bool(PLACEHOLDER.search(str(value)))


def approved(value: object) -> bool:
    return value is True or str(value).strip().lower() in {'true', 'yes', 'approved', 'confirmed'}


def resolve_path(value: str, base: Path) -> Path:
    path = Path(value).expanduser()
    return path if path.is_absolute() else (base / path).resolve()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument('--provenance', required=True)
    ap.add_argument('--research-log', required=True)
    args = ap.parse_args()

    provenance_path = Path(args.provenance).expanduser().resolve()
    research_path = Path(args.research_log).expanduser().resolve()
    errors: list[str] = []
    warnings: list[str] = []

    try:
        data = json.loads(provenance_path.read_text())
    except Exception as exc:
        print(json.dumps({'errors': [f'cannot parse provenance JSON: {exc}'], 'status': 'FAIL'}, indent=2))
        return 1

    assets = data.get('assets', [])
    if not isinstance(assets, list) or not assets:
        errors.append('asset-provenance.json has no selected assets')
        assets = []

    provenance_names: set[str] = set()
    for index, asset in enumerate(assets):
        if not isinstance(asset, dict):
            errors.append(f'asset {index} is not an object')
            continue
        label = asset.get('local_name') or asset.get('asset_id') or str(index)
        provenance_names.add(str(asset.get('local_name', '')).strip())
        for key in ASSET_KEYS:
            if key not in asset or missing(asset.get(key)):
                errors.append(f'asset {label} missing {key}')
        kind = str(asset.get('type', '')).strip().lower()
        if kind in EMOJI_TYPES or 'emoji' in kind:
            errors.append(f'emoji-only substitute is forbidden: {label}')
        for key in ('asset_id', 'local_name', 'source_url_or_drive_id', 'usage', 'semantic_match', 'usage_rights_review'):
            if placeholder(asset.get(key)):
                errors.append(f'asset {label} has unresolved {key}')
        if not approved(asset.get('approved')):
            errors.append(f'asset {label} is not approved/selected')
        local_path = asset.get('local_path')
        if not placeholder(local_path):
            path = resolve_path(str(local_path), provenance_path.parent)
            if not path.exists():
                errors.append(f'asset {label} local file is missing: {path}')
            elif path.stat().st_size == 0:
                errors.append(f'asset {label} local file is empty: {path}')

    try:
        with research_path.open(newline='') as handle:
            rows = list(csv.DictReader(handle))
    except Exception as exc:
        print(json.dumps({'assets_checked': len(assets), 'errors': [f'cannot parse research CSV: {exc}'], 'status': 'FAIL'}, indent=2))
        return 1

    if not rows:
        errors.append('asset-research-log.csv has no rows')
    research_names: set[str] = set()
    for index, row in enumerate(rows):
        label = row.get('asset_id') or str(index)
        if all(missing(value) for value in row.values()):
            continue
        for key in RESEARCH_KEYS:
            if key not in row or missing(row.get(key)):
                errors.append(f'research row {label} missing {key}')
        filename = str(row.get('asset_filename', '')).strip()
        if filename:
            research_names.add(filename)
        for key in RESEARCH_KEYS:
            if placeholder(row.get(key)):
                errors.append(f'research row {label} has unresolved {key}')
        downloaded = row.get('downloaded_path')
        if not placeholder(downloaded):
            path = resolve_path(str(downloaded), research_path.parent)
            if not path.exists():
                errors.append(f'research row {label} downloaded file is missing: {path}')
            elif path.stat().st_size == 0:
                errors.append(f'research row {label} downloaded file is empty: {path}')

    if provenance_names and research_names:
        for name in sorted(provenance_names):
            if name and name not in research_names:
                errors.append(f'selected asset is absent from research log: {name}')

    result = {
        'assets_checked': len(assets),
        'research_rows': len(rows),
        'errors': errors,
        'warnings': warnings,
        'status': 'PASS' if not errors else 'FAIL',
    }
    print(json.dumps(result, indent=2))
    return 0 if not errors else 1


if __name__ == '__main__':
    sys.exit(main())
