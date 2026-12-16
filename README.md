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
6. Complete intake and approve the script/final VO.
7. Research real picture/SFX assets and record provenance.
8. Run `preflight.py` and `check_asset_provenance.py` before rendering.

## Package contents

- `AGENTS.md` — exact instructions for an AI editing agent, including the mandatory intake gate.
- `SKILL.md` — workflow, design taste, style, format, build rules, VFX/SFX sync, corrections, tools, regressions, and prompts.
- `INSTALL.md` — standard installation, intake, sourcing, editing, QA, and delivery method.
- `skill-manifest.json` — machine-readable profile and quality gates.
- `profiles/premium-roblox-campaign.json` — canonical premium output profile.
- `docs/intake-before-editing.md` — required questions, script-approval loop, and stop conditions.
- `docs/workflow-from-brief-to-edit.md` — exact brief → footage/requirements extraction → draft → user-edited script → final VO/captions → edit → adjustment → QA sequence.
- `docs/meme-and-overlay-sourcing.md` — online search method for accurate real reactions/pictures/GIFs/branding.
- `docs/sfx-sourcing-and-semantic-matching.md` — SFX discovery, source hierarchy, and event matching.
- `docs/approved-source-catalog.md` and `templates/source-catalog.json` — resolved current Drive library links/IDs, exact MyInstants reference pages, rights notes, and semantic event mapping.
- `prompts/` — focused production, VFX, tracking, audio, camera-flash, riser, recovery, and QA prompts.
- `integrations/` — pinned external skill/tool lock, read-only snapshots, integration order, and third-party notices for Rea-video, Watch-video, Scrapling, BrowserSkill, Earshot, and Humanizer.
- `templates/` — intake form, project config/status gate, shot plan, SFX event plan, visual/audio event map, provenance, asset research, QA report, and agent runbook.
- `scripts/init_project.py` — creates the standard campaign workspace.
- `scripts/preflight.py` — blocks editing when brief/VO/assets/intro/outro/event maps are missing or ambiguous.
- `scripts/check_asset_provenance.py` — rejects missing provenance and emoji-only visual substitutions.
- `scripts/verify_external_skill_lock.py` and `scripts/bootstrap_external_skills.py` — validate and optionally fetch the exact pinned external skill/tool stack without running third-party setup code.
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

Every campaign follows the same sequence:

```text
read agent contract
→ verify the pinned external skill stack
→ initialize workspace
→ collect campaign brief
→ receive/approve script and final VO
→ receive approved captions
→ research real picture/SFX assets
→ record provenance and semantic event map
→ preflight
→ edit visuals
→ build lead-trimmed, level-matched SFX bus
→ deterministic narration ducking
→ encode/decode final AAC
→ visual/VFX/caption/SFX/decode QA
→ deliver only after every gate passes
```

## Critical creative rules

- The agent must ask for the campaign brief and final VO before editing.
- An unapproved script or draft VO cannot be used for the final edit.
- Real relevant PNG/GIF/picture overlays are required; emojis are not substitutes.
- Search thumbnails are discovery only; inspect and record the original source page.
- Match each picture and SFX to the narration/event semantically.
- A camera flash gets the camera-flash source, not a generic pop.
- The camera-flash intro is present at 0.00s and is the only intro cue by default.
- The metallic riser is present under the outro and ends exactly at the final frame.
- Final AAC audibility must be checked, not inferred from a WAV waveform.

## Important limitation

No AI skill can guarantee identical results when source media is missing, corrupt, unsuitable, or when an agent ignores the contract. This system is designed to make the method reproducible and fail-safe: it asks instead of guessing, preflights inputs, records provenance, rejects generic/emoji substitutions, and blocks delivery until objective QA passes.

No access token is stored in this repository.
