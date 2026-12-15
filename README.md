# Roblox Campaign Video Editor skill

A GitHub-ready reusable production skill for an AI agent editing narration-led Roblox campaign videos.

## Entry point

- `SKILL.md` — load this file as the agent skill/instruction entrypoint.

## Package contents

- `skill-manifest.json` — machine-readable metadata, format, inputs, outputs, and quality gates.
- `SKILL.md` — complete workflow, design taste, format, build rules, VFX/SFX sync, adjustments, tools, regressions, and reusable prompts.
- `prompts/` — focused prompt modules for production, VFX, tracking, audio, camera-flash intro, riser, and QA.
- `templates/` — project config, shot plan, SFX event plan, provenance, and QA report templates.
- `scripts/validate_captions.py` — exact normalized token/timing validator.
- `scripts/build_sfx_bus.py` — lead-trims, level-matches, schedules SFX, stretches the riser, and emits deterministic VO ducking data.
- `scripts/mix_audio.py` — combines normalized VO and SFX using the duck envelope with fixed headroom.
- `scripts/qa_media.sh` — FFmpeg metadata/decode/loudness helper.
- `examples/knife-rivals-reference.md` — project-specific reference and regression history.
- `CHANGELOG.md` — version history, including the camera-flash-only and forward-audible-SFX fixes.

## Recommended use

1. Load `SKILL.md`.
2. Supply the campaign brief, references, VO, approved caption JSON, gameplay, selected assets, and destination.
3. Require the agent to create an edit plan and provenance before rendering.
4. Build visuals first, then build the event-timed SFX bus.
5. Run the final AAC, caption, VFX, safe-zone, and decode gates.
6. Upload only after every gate passes.

No skill can guarantee success when source media is missing, corrupt, unsuitable, or when a required destination is not specified. This package is intentionally fail-safe: it asks instead of guessing and measures the final output instead of trusting intermediate files.

## GitHub repository

The complete skill is uploaded here:

https://github.com/CJ0975/roblox-campaign-edit-skill

Entrypoint: `SKILL.md` on the `main` branch. The repository contains the full skill directory, scripts, prompts, templates, examples, and changelog. No access token is stored in the repository.
