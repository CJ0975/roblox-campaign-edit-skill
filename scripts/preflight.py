#!/usr/bin/env python3
"""Fail-fast validation for a project before the AI agent renders."""
from __future__ import annotations
import argparse
import json
import re
import sys
from pathlib import Path

PLACEHOLDER = re.compile(r'(PROJECT_NAME|SOURCE_ID|SOURCE_ID_OR_URL|path/to/|FOOTAGE_ID|PLACEHOLDER)', re.I)

def resolve(ref, base):
    p = Path(str(ref)).expanduser()
    return p if p.is_absolute() else (base / p).resolve()

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    args = ap.parse_args()
    cfg_path = Path(args.config).resolve()
    cfg = json.loads(cfg_path.read_text())
    base = cfg_path.parent
    errors=[]; warnings=[]
    required=['project','duration_seconds','sample_rate','visual_master','voice_file','caption_json','whisper_json','output_video','output_audio','intro_source','outro_riser_source','events_file']
    for key in required:
        if key not in cfg or cfg[key] in ('', None): errors.append(f'missing config field: {key}')
        elif PLACEHOLDER.search(str(cfg[key])): errors.append(f'placeholder remains in config field: {key}')
    for key in ['visual_master','voice_file','caption_json','whisper_json','intro_source','outro_riser_source','events_file']:
        if key in cfg and cfg[key]:
            p=resolve(cfg[key],base)
            if not p.exists(): errors.append(f'missing input {key}: {p}')
    if 'duration_seconds' in cfg and float(cfg['duration_seconds']) <= 0: errors.append('duration_seconds must be positive')
    if int(cfg.get('sample_rate',0)) != 48000: warnings.append('reference workflow expects 48000Hz audio')
    events_path=resolve(cfg.get('events_file',''),base) if cfg.get('events_file') else None
    if events_path and events_path.exists():
        plan=json.loads(events_path.read_text()); events=plan.get('events',[])
        if not events: errors.append('event plan has no events')
        intro = str(cfg.get('intro_source','')).lower()
        if 'camera-flash' in intro:
            bad=[e for e in events if float(e.get('time',-1)) > 0.10 and float(e.get('time',-1)) < 0.30 and ('pop' in str(e.get('name','')).lower() or 'intro' in str(e.get('name','')).lower())]
            if bad: errors.append('camera-flash-only intro cannot contain a competing 0.10–0.30s intro pop/impact')
        if not any(abs(float(e.get('time',-1))-0.0) < 0.001 for e in events): errors.append('event plan has no 0.00s intro cue')
        risers=[e for e in events if e.get('end_at')=='video_end' or 'riser' in str(e.get('name','')).lower()]
        if not risers: warnings.append('no event explicitly marked to end at video_end')
    result={'project':cfg.get('project'),'config':str(cfg_path),'errors':errors,'warnings':warnings,'status':'PASS' if not errors else 'FAIL'}
    print(json.dumps(result,indent=2))
    return 0 if not errors else 1

if __name__ == '__main__': sys.exit(main())
