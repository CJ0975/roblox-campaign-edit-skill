#!/usr/bin/env python3
"""Print the first meaningful onset of audio files.

Usage:
  python inspect_audio_onsets.py --sr 48000 source1.mp3 source2.mp3
"""
from __future__ import annotations
import argparse
from pathlib import Path
import numpy as np
import soundfile as sf


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--sr', type=int, default=48000)
    ap.add_argument('files', nargs='+')
    args = ap.parse_args()
    for name in args.files:
        data, sr = sf.read(name, always_2d=True, dtype='float32')
        mono = np.max(np.abs(data), axis=1)
        win = max(1, round(sr * 0.005))
        env = np.sqrt(np.convolve(mono*mono, np.ones(win)/win, mode='same'))
        threshold = max(float(env.max()) * 0.035, 1e-4)
        hits = np.where(env >= threshold)[0]
        onset = float(hits[0] / sr) if len(hits) else None
        print(f'{Path(name).name}: sample_rate={sr} onset_seconds={onset}')


if __name__ == '__main__':
    main()
