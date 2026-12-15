# Scripts

Run these from the repository root:

```bash
python scripts/verify_package.py
python scripts/init_project.py --project-dir ../projects/my-campaign --name my-campaign
python scripts/preflight.py --config ../projects/my-campaign/project-config.json
```

- `verify_package.py`: package completeness, JSON, required rules, and credential-safety check.
- `init_project.py`: creates the standard campaign workspace and starter files.
- `preflight.py`: fails fast on missing media, placeholders, missing intro/riser, invalid event plans, and a competing intro pop.
- `build_sfx_bus.py`: lead-trims, level-matches, schedules SFX, stretches a video-end riser, and writes a duck envelope.
- `mix_audio.py`: applies the duck envelope and mixes VO plus SFX with fixed headroom.
- `inspect_audio_onsets.py`: inspects hidden source lead silence.
- `validate_captions.py`: verifies exact normalized caption token sequence and timing/group rules.
- `qa_media.sh`: decode and loudness/true-peak helper when FFmpeg/FFprobe are installed.

Use project-specific visual render code separately; the skill requires the visual agent to create the shot plan, preserve VFX, and verify event frames.
