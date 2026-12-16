# Scripts

Run these from the repository root:

```bash
python scripts/verify_package.py
python scripts/init_project.py --project-dir ../projects/my-campaign --name my-campaign
python scripts/preflight.py --config ../projects/my-campaign/project-config.json
python scripts/check_asset_provenance.py --provenance ../projects/my-campaign/asset-provenance.json --research-log ../projects/my-campaign/asset-research-log.csv
```

- `verify_package.py`: package completeness, JSON, version consistency, external-skill lock, required rules, and credential-safety check.
- `verify_external_skill_lock.py`: validates exact external skill/tool commit pins, read-only snapshots, and license notices without installing or executing third-party code.
- `bootstrap_external_skills.py`: optionally clones only the exact locked external repositories into `third_party/external-runtimes`; it never runs third-party setup scripts or handles credentials.
- `init_project.py`: creates the standard campaign workspace in an intentionally invalid pending state.
- `preflight.py`: fails fast on incomplete intake, unapproved script/VO/captions, missing media, placeholders, missing selected sources, unresolved event plans, unchecked intake gates, missing semantic mapping, emoji-only records, and a competing intro pop. It also invokes the strict provenance checker.
- `check_asset_provenance.py`: requires original-source/usage review, local downloaded files, selected approval, semantic reason, research-log coverage, and rejects emoji-only substitutions.
- `build_sfx_bus.py`: lead-trims, level-matches, schedules SFX, stretches a video-end riser, and writes a duck envelope.
- `mix_audio.py`: applies the duck envelope and mixes VO plus SFX with fixed headroom.
- `inspect_audio_onsets.py`: inspects hidden source lead silence.
- `validate_captions.py`: verifies exact normalized caption token sequence and timing/group rules.
- `qa_media.sh`: decode and loudness/true-peak helper when FFmpeg/FFprobe are installed.

Use project-specific visual render code separately; the skill requires the visual agent to create the shot plan, preserve VFX, and verify event frames. A preflight pass is an input gate, not a substitute for final decoded-AAC, visual, caption, loudness, and delivery QA.
