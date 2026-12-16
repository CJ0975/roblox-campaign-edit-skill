# Agent contract — Roblox Campaign Video Editor

Read this file and `SKILL.md` before editing any Roblox campaign video.

## The most important rule

Do not start editing until the intake is complete. The agent must have the campaign brief, approved script/voiceover, approved captions, gameplay, selected intro/outro sources, CTA/date rules, and delivery destination. If any of these are missing or ambiguous, ask the user and stop.

## Required order

1. Read `AGENTS.md`, `SKILL.md`, `INSTALL.md`, `docs/intake-before-editing.md`, and `integrations/README.md`.
2. Run `python scripts/verify_package.py` and `python scripts/verify_external_skill_lock.py`.
3. Check the stage-specific external runtimes against `integrations/external-skill-lock.json`; use `python scripts/bootstrap_external_skills.py` when exact repositories are needed; do not claim a tool was run when it is unavailable.
4. Initialize a project with `python scripts/init_project.py` or use an existing project workspace.
5. Ask the intake questions and record them in `project-config.json` and the intake form.
6. Receive or create an approved script. If a new script is drafted, get approval before making VO or editing.
7. Receive the final VO and approved caption/Whisper files before visual editing.
8. Inventory gameplay and references.
9. Search for and approve accurate real picture/GIF overlays and SFX; record every source.
10. Fill `shot-plan.csv`, `sfx-event-plan.json`, `visual-audio-event-map.csv`, `asset-provenance.json`, and `asset-research-log.csv`.
11. Set the recorded intake/status fields only after the user has approved the brief, script, final VO, captions, selected assets, CTA/date, and destination.
12. Run `python scripts/preflight.py --config project-config.json`.
13. Run `python scripts/check_asset_provenance.py --provenance asset-provenance.json --research-log asset-research-log.csv`.
14. Build the visual edit from the shot plan.
15. Build the SFX bus with lead-silence trimming and per-clip level matching.
16. Mix with deterministic narration ducking.
17. Run caption, visual, VFX, SFX, final-AAC, loudness, true-peak, safe-zone, and full-decode QA.
18. Write the QA report and upload only after every gate passes.

## Intake is mandatory

Ask for and record:

- campaign brief and references;
- exact game/campaign objective and audience/platform;
- approved script or final VO;
- voiceover parts and order;
- approved captions/Whisper timing;
- target duration before pitch/speed adjustment;
- CTA/date/claims and forbidden topics;
- gameplay footage/source ranges;
- selected intro and outro sources;
- desired reaction pictures, overlays, logos, and SFX;
- delivery destination.

Do not infer these from a vague request.

## Real picture and overlay rules

- Use real relevant PNGs, GIFs, photos, transparent reactions, and official brand assets.
- Emojis are forbidden as substitutes unless the user explicitly requests emojis.
- Start from `docs/approved-source-catalog.md` and the copied `source-catalog.json`: search the resolved overlay folder `1d4C_wWLuWY8gNvoi_j4NGM_4ozSaI8xC` and SFX folder `1PEUR55vC1ykFwTJBW2shylYxMskWnEWI` first; inspect the exact file and record its ID.
- Search for the exact emotion/reaction and format, inspect the original source page, and record the source URL/Drive ID. MyInstants is permitted only with the exact page URL and rights note listed in the catalog.
- Never use a generic reaction merely because it is easy to find.
- Never generate fake reaction cards when real picture overlays are required.
- Never let a picture cover tracked arrow/circle cues or important gameplay.

## Audio and intro/outro rules

- Match each SFX semantically to the visual event; a flash gets a camera-flash source, not a generic pop.
- Trim source lead silence, level-match each effect, and check the final AAC.
- When `camera-flash-sound-effect.mp3` is selected, it is the only intro cue by default. Do not re-add the old generic 0.18s pop unless explicitly requested.
- Use the user-selected metallic riser for the outro and make its audible end equal the final frame.
- Keep normal meme and essential SFX. Strongly attenuate only the explicitly harsh cue.

## Locked visual behavior

- Preserve the supplied final VO and approved caption wording/timing.
- Use full-width 4:5 gameplay inside 1080x1920 9:16.
- Sync each SFX to the first visible frame of its VFX/event after trimming source lead silence.
- Track arrows/circles in output coordinates.
- Preserve purposeful flash/zoom, slides, reactions, green flicker/check, and CTA VFX.
- Do not mirror text-bearing footage.
- Do not use decorative untracked coordinates.

## Forbidden shortcuts

- Do not rewrite or generate replacement narration without approval.
- Do not edit before the brief and VO are received.
- Do not invent captions or claims.
- Do not use generic gameplay that does not illustrate the narration.
- Do not use emoji-only overlays.
- Do not use generic SFX when an exact semantic source is required.
- Do not call a render final before QA.
- Do not store credentials in the repository.
