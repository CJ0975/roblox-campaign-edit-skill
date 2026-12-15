#!/usr/bin/env python3
"""Build a reusable, forward-audible SFX bus with deterministic VO ducking.

Usage:
  python build_sfx_bus.py --config project-config.json \
      --events templates/sfx-event-plan.json \
      --out-sfx SFX-bus.wav --out-duck duck.npy --out-report sfx-report.json

The event plan's source values may be paths or keys in config['sources'].
MP3 lead silence is trimmed before an event is scheduled. The riser may use
end_at='video_end' to be resampled to the exact remaining video duration.
"""
from __future__ import annotations
import argparse
import json
import math
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf
from scipy.signal import resample_poly


def ffmpeg_exe():
    env = os.environ.get('FFMPEG')
    if env and Path(env).exists():
        return env
    found = shutil.which('ffmpeg')
    if found:
        return found
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception as exc:
        raise RuntimeError('FFmpeg is required to decode sources that SoundFile cannot read') from exc


def read_audio(path: Path, sr: int):
    try:
        data, in_sr = sf.read(path, always_2d=True, dtype='float32')
    except Exception:
        with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as tmp:
            tmp_path = Path(tmp.name)
        try:
            subprocess.run([ffmpeg_exe(), '-y', '-i', str(path), '-ar', str(sr), '-ac', '2', '-c:a', 'pcm_s16le', str(tmp_path)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
            data, in_sr = sf.read(tmp_path, always_2d=True, dtype='float32')
        finally:
            tmp_path.unlink(missing_ok=True)
    if data.shape[1] == 1:
        data = np.repeat(data, 2, axis=1)
    data = data[:, :2]
    if int(in_sr) != sr:
        g = math.gcd(int(in_sr), sr)
        data = resample_poly(data, sr // g, int(in_sr) // g, axis=0).astype('float32')
    return data.astype('float32')


def trim_leading(data, sr, fraction=0.035):
    mono = np.max(np.abs(data), axis=1)
    win = max(1, round(sr * 0.005))
    env = np.sqrt(np.convolve(mono * mono, np.ones(win) / win, mode='same'))
    threshold = max(float(env.max()) * fraction, 1e-4)
    hits = np.where(env >= threshold)[0]
    return data[max(0, int(hits[0]) - round(sr * 0.004)):] if len(hits) else data


def trim_trailing(data, sr, tail_seconds=0.08, fraction=0.008):
    mono = np.max(np.abs(data), axis=1)
    win = max(1, round(sr * 0.005))
    env = np.sqrt(np.convolve(mono * mono, np.ones(win) / win, mode='same'))
    threshold = max(float(env.max()) * fraction, 1e-5)
    hits = np.where(env >= threshold)[0]
    if not len(hits):
        return data
    end = min(len(data), int(hits[-1]) + round(tail_seconds * sr))
    return data[:end]


def peak_match(data, peak_db):
    peak = float(np.max(np.abs(data)))
    if peak <= 1e-8:
        return data
    return (data * ((10.0 ** (peak_db / 20.0)) / peak)).astype('float32')


def resolve_source(ref, config, events_path):
    if ref in config.get('sources', {}):
        ref = config['sources'][ref]
    p = Path(ref)
    if not p.is_absolute():
        p = (events_path.parent / p).resolve()
        if not p.exists():
            p = (Path.cwd() / ref).resolve()
    if not p.exists():
        raise FileNotFoundError(f'SFX source not found: {ref}')
    return p


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--config', required=True)
    ap.add_argument('--events', required=True)
    ap.add_argument('--out-sfx', required=True)
    ap.add_argument('--out-duck', required=True)
    ap.add_argument('--out-report', required=True)
    args = ap.parse_args()

    config_path = Path(args.config).resolve()
    events_path = Path(args.events).resolve()
    config = json.loads(config_path.read_text())
    plan = json.loads(events_path.read_text())
    sr = int(config.get('sample_rate', plan.get('sample_rate', 48000)))
    duration = float(config.get('duration_seconds', plan['duration_seconds']))
    n = round(duration * sr)
    default_peak = float(plan.get('default_peak_match_db', -4.0))
    mix = np.zeros((n, 2), dtype='float32')
    duck = np.ones(n, dtype='float32')
    report_events = []
    loaded = {}

    def get_clip(ev):
        ref = ev['source']
        key = (str(ref), ev.get('max_seconds'), ev.get('peak_match_db', default_peak))
        if key in loaded:
            return loaded[key]
        source = resolve_source(ref, config, events_path)
        data = trim_leading(read_audio(source, sr), sr)
        if ev.get('max_seconds') is not None:
            data = data[:round(float(ev['max_seconds']) * sr)]
        data = trim_trailing(data, sr)
        data = peak_match(data, float(ev.get('peak_match_db', default_peak)))
        loaded[key] = data
        return data

    for ev in plan['events']:
        data = get_clip(ev)
        t = float(ev['time'])
        if ev.get('end_at') == 'video_end':
            target = n - round(t * sr)
            if target <= 0:
                raise ValueError(f'Event starts after video end: {ev}')
            data = resample_poly(data, target, len(data), axis=0).astype('float32')[:target]
        gain_db = float(ev.get('gain_db', 0.0))
        start = round(t * sr)
        if start >= n:
            continue
        end = min(n, start + len(data))
        scaled = data[:end-start] * (10.0 ** (gain_db / 20.0))
        mix[start:end] += scaled

        duck_db = float(ev.get('duck_db', 0.0))
        atten = 10.0 ** (-duck_db / 20.0)
        pre = round(0.015 * sr)
        attack = round(0.012 * sr)
        release = round(0.16 * sr)
        a, b = max(0, start-pre), min(n, end+release)
        env = np.ones(max(0, b-a), dtype='float32')
        if len(env):
            ai = min(len(env), pre + attack)
            if ai > pre:
                env[pre:ai] = np.linspace(1.0, atten, ai-pre, endpoint=False)
            hold_end = max(pre, len(env)-release)
            env[pre:hold_end] = atten
            if hold_end < len(env):
                env[hold_end:] = np.linspace(atten, 1.0, len(env)-hold_end)
            duck[a:b] = np.minimum(duck[a:b], env)

        report_events.append({
            'name': ev.get('name', ev['source']),
            'source': str(resolve_source(ev['source'], config, events_path)),
            'time': t,
            'duration_seconds': round(len(data)/sr, 4),
            'gain_db': gain_db,
            'duck_db': duck_db,
            'sfx_peak_dbfs': round(20*np.log10(float(np.max(np.abs(scaled)))+1e-12), 2),
            'sfx_rms_dbfs': round(20*np.log10(float(np.sqrt(np.mean(scaled*scaled)))+1e-12), 2),
            'visual_event': ev.get('visual_event', '')
        })

    peak = float(np.max(np.abs(mix)))
    if peak > 0.92:
        mix *= 0.92 / peak
    out_sfx = Path(args.out_sfx); out_sfx.parent.mkdir(parents=True, exist_ok=True)
    out_duck = Path(args.out_duck); out_duck.parent.mkdir(parents=True, exist_ok=True)
    out_report = Path(args.out_report); out_report.parent.mkdir(parents=True, exist_ok=True)
    sf.write(out_sfx, mix, sr, subtype='PCM_16')
    np.save(out_duck, duck)
    out_report.write_text(json.dumps({
        'duration_seconds': duration,
        'sample_rate': sr,
        'lead_silence_trimmed': True,
        'per_clip_level_matched': True,
        'events': report_events,
        'sfx_bus_peak_dbfs': round(20*np.log10(float(np.max(np.abs(mix)))+1e-12), 2),
        'rules': plan.get('rules', {})
    }, indent=2))
    print(json.dumps({'sfx': str(out_sfx), 'duck': str(out_duck), 'report': str(out_report)}, indent=2))


if __name__ == '__main__':
    main()
