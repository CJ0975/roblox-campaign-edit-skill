# Roblox Campaign Video Editor skill

A versioned, reusable production system for AI agents editing premium narration-led Roblox campaign videos.

## Repository

https://github.com/CJ0975/roblox-campaign-edit-skill

## Start here

1. Read `AGENTS.md` — the non-negotiable agent contract.
2. Read `SKILL.md` — the complete creative and technical skill.
3. Read `INSTALL.md` — the canonical installation and usage method.
4. Run `python scripts/verify_package.py`.
5. Initialize each campaign with `python scripts/init_project.py`.
6. Run `python scripts/preflight.py` before rendering.

## Package contents

- `AGENTS.md` — exact instructions for an AI coding/editing agent.
- `SKILL.md` — workflow, design taste, style, format, build rules, VFX/SFX sync, corrections, tools, regressions, and prompts.
- `INSTALL.md` — standard installation and project method.
- `skill-manifest.json` — machine-readable profile and quality gates.
- `profiles/premium-roblox-campaign.json` — canonical premium output profile.
- `prompts/` — focused production, VFX, tracking, audio, camera-flash, riser, recovery, and QA prompts.
- `templates/` — project config, shot plan, SFX event plan, provenance, QA report, and agent runbook.
- `scripts/init_project.py` — creates the standard campaign workspace.
- `scripts/preflight.py` — fails fast on missing inputs, placeholders, ambiguous intro pop, and incomplete event plans.
- `scripts/verify_package.py` — validates package completeness, JSON, and credential safety.
- `scripts/build_sfx_bus.py` — trims lead silence, level-matches sources, schedules SFX, stretches the riser, and emits deterministic ducking.
- `scripts/mix_audio.py` — combines normalized VO and SFX using the duck envelope with fixed headroom.
- `scripts/inspect_audio_onsets.py` — finds hidden source lead silence.
- `scripts/validate_captions.py` — exact normalized token/timing validator.
- `scripts/qa_media.sh` — FFmpeg metadata/decode/loudness helper.
- `examples/knife-rivals-reference.md` — v15 reference implementation and regression history.
- `CHANGELOG.md` — version history.
- `roblox-campaign-edit-skill.zip` — downloadable package archive.

## Canonical method

The same method should be used for every campaign:

```text
read AGENTS.md and SKILL.md
→ initialize project
→ inventory and record assets
→ complete shot plan and event plan
→ preflight
→ edit visuals
→ build lead-trimmed, level-matched SFX bus
→ deterministic narration ducking
→ encode and decode final AAC
→ visual/VFX/caption/SFX/decode QA
→ upload only after every gate passes
```

## Premium profile highlights

- 1080x1920 9:16, 60fps H.264/yuv420p.
- Full-width 1080x1350 4:5 gameplay over a subdued blurred duplicate.
- Supplied VO and approved captions remain locked.
- Captions are hard-pop only.
- Real relevant reactions and branding with provenance.
- Tracked arrow/circle in output coordinates.
- Camera-flash intro starts at 0.00s and is the only intro cue by default.
- No generic 0.18s intro pop unless explicitly requested.
- SFX sources are lead-trimmed and level-matched before gains.
- Narration is deterministically ducked around effects.
- Final AAC is checked for practical cue audibility.
- Only the explicitly harsh cue is strongly attenuated.
- Metallic riser ends exactly at the video end.

## Important limitation

No AI skill can guarantee identical results when source media is missing, corrupt, unsuitable, or when an agent ignores the contract. This system is designed to make the method reproducible and fail-safe: it asks instead of guessing, preflights inputs, records provenance, and blocks delivery until objective QA passes.

No access token is stored in this repository.
