# Agent contract — Roblox Campaign Video Editor

Read this file and `SKILL.md` before editing any Roblox campaign video.

## Required order

1. Read `SKILL.md` completely enough to understand the locked rules.
2. Read `INSTALL.md` and the project runbook.
3. Run `python scripts/verify_package.py`.
4. Initialize a project with `python scripts/init_project.py` or use an existing project workspace.
5. Put the approved VO, captions, gameplay, and selected assets in the project workspace.
6. Fill `project-config.json`, `shot-plan.csv`, `sfx-event-plan.json`, and `asset-provenance.json`.
7. Run `python scripts/preflight.py --config project-config.json`.
8. Build the visual edit from the shot plan.
9. Build the SFX bus with lead-silence trimming and per-clip level matching.
10. Mix with deterministic narration ducking.
11. Run caption, visual, VFX, SFX, final-AAC, loudness, true-peak, and full-decode QA.
12. Write the QA report and upload only after every gate passes.

## Locked behavior

- Preserve the supplied final VO and approved caption wording/timing.
- Use full-width 4:5 gameplay inside 1080x1920 9:16.
- Use real relevant visual assets and record provenance.
- Sync each SFX to the first visible frame of its VFX/event after trimming source lead silence.
- When `camera-flash-sound-effect.mp3` is selected, it is the only intro cue by default. Do not re-add the old generic 0.18s pop unless the user explicitly asks for a second impact.
- Keep normal meme and essential SFX. Strongly attenuate only the explicitly harsh cue.
- Verify the decoded final AAC; an intermediate waveform is not proof of audibility.
- Keep the metallic riser inside the exact video duration.
- Stop and ask when a required input, source, or destination is missing or ambiguous.

## Forbidden shortcuts

- Do not rewrite or generate replacement narration.
- Do not invent captions or claims.
- Do not use generic gameplay that does not illustrate the narration.
- Do not mirror text-bearing footage.
- Do not use decorative untracked arrow/circle coordinates.
- Do not let reactions cover tracked cues or important gameplay.
- Do not call a render final before QA.
- Do not store credentials in the repository.
