#!/usr/bin/env python3
"""Validate approved caption wording/timing against a Whisper word JSON."""
from __future__ import annotations
import argparse
import json
import re
import sys


def tokens(text):
    return re.findall(r"[a-z0-9]+(?:'[a-z0-9]+)?", str(text).lower())


def caption_items(obj):
    if isinstance(obj, list): return obj
    for key in ('captions', 'groups', 'segments'):
        if isinstance(obj, dict) and isinstance(obj.get(key), list): return obj[key]
    raise ValueError('Caption JSON must be a list or contain captions/groups/segments')


def whisper_tokens(obj):
    segs = obj.get('segments', []) if isinstance(obj, dict) else obj
    out = []
    for seg in segs:
        words = seg.get('words', []) if isinstance(seg, dict) else []
        if words:
            for word in words:
                out.extend(tokens(word.get('word', '')))
        else:
            out.extend(tokens(seg.get('text', '') if isinstance(seg, dict) else ''))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--whisper', required=True)
    ap.add_argument('--captions', required=True)
    ap.add_argument('--duration', type=float, default=None)
    args = ap.parse_args()
    whisper = json.loads(open(args.whisper).read())
    captions = caption_items(json.loads(open(args.captions).read()))
    approved = whisper_tokens(whisper)
    actual = [tok for cap in captions for tok in tokens(cap.get('text', ''))]
    failures = []
    if approved != actual:
        failures.append(f'token mismatch: approved={len(approved)} actual={len(actual)}')
        for i, (a, b) in enumerate(zip(approved, actual)):
            if a != b:
                failures.append(f'first mismatch at {i}: {a} vs {b}')
                break
    for i, cap in enumerate(captions):
        start = float(cap.get('start', 0)); end = float(cap.get('end', 0))
        if end <= start: failures.append(f'non-positive caption at {i}')
        if not 1 <= len(str(cap.get('text', '')).split()) <= 3:
            failures.append(f'caption group outside one-to-three words at {i}')
        if i and start < float(captions[i-1].get('end', 0)):
            failures.append(f'caption overlap at {i}')
        if args.duration is not None and end > args.duration + 0.05:
            failures.append(f'caption beyond duration at {i}')
    result = {'approved_tokens': len(approved), 'caption_tokens': len(actual), 'exact_token_match': approved == actual, 'caption_groups': len(captions), 'failures': failures}
    print(json.dumps(result, indent=2))
    return 1 if failures else 0


if __name__ == '__main__': sys.exit(main())
