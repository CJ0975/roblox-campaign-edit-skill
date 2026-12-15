#!/usr/bin/env python3
"""Mix normalized VO and the SFX bus using deterministic ducking.

Usage:
  python mix_audio.py --voice VO.wav --sfx SFX.wav --duck duck.npy \
      --out Full-Mix.wav --duration 33.85 --headroom 0.90

Encode the resulting WAV to AAC with FFmpeg, then run final AAC QA.
"""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
import soundfile as sf


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--voice', required=True)
    ap.add_argument('--sfx', required=True)
    ap.add_argument('--duck', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--duration', type=float, required=True)
    ap.add_argument('--sample-rate', type=int, default=48000)
    ap.add_argument('--headroom', type=float, default=0.90)
    args = ap.parse_args()
    n = round(args.duration * args.sample_rate)
    voice, vsr = sf.read(args.voice, always_2d=True, dtype='float32')
    sfx, ssr = sf.read(args.sfx, always_2d=True, dtype='float32')
    if vsr != args.sample_rate or ssr != args.sample_rate:
        raise ValueError('Input WAVs must already be at the configured sample rate; resample before mixing')
    voice = voice[:, :2]; sfx = sfx[:, :2]
    if voice.shape[0] < n: voice = np.pad(voice, ((0, n-voice.shape[0]), (0,0)))
    if sfx.shape[0] < n: sfx = np.pad(sfx, ((0, n-sfx.shape[0]), (0,0)))
    voice = voice[:n]; sfx = sfx[:n]
    duck = np.load(args.duck).astype('float32')[:n]
    if len(duck) < n: duck = np.pad(duck, (0, n-len(duck)), constant_values=1.0)
    mixed = voice * duck[:, None] + sfx
    peak = float(np.max(np.abs(mixed)))
    factor = min(args.headroom, args.headroom / peak) if peak > 1e-9 else 1.0
    mixed *= factor
    out = Path(args.out); out.parent.mkdir(parents=True, exist_ok=True)
    sf.write(out, mixed, args.sample_rate, subtype='PCM_16')
    print({'output': str(out), 'duration_seconds': n/args.sample_rate, 'pre_trim_peak': peak, 'applied_factor': factor, 'final_peak': float(np.max(np.abs(mixed)))})


if __name__ == '__main__':
    main()
