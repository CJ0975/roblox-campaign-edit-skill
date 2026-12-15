# Scripts

- `build_sfx_bus.py`: build the level-matched, lead-trimmed event bus and deterministic duck envelope.
- `mix_audio.py`: apply the duck envelope and mix VO plus SFX with fixed headroom.
- `inspect_audio_onsets.py`: inspect hidden source lead silence.
- `validate_captions.py`: verify exact normalized caption token sequence and timing/group rules.
- `qa_media.sh`: decode and loudness/true-peak helper when FFmpeg/FFprobe are installed.

Use project-specific visual render code separately; the skill requires the visual agent to create the shot plan, preserve VFX, and verify event frames.
