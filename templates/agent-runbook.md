# Standard agent runbook

Use this checklist in order. Do not skip a checked stage.

## Stage 1 — Understand

- [ ] Read `AGENTS.md`.
- [ ] Read `SKILL.md`.
- [ ] Read `profiles/premium-roblox-campaign.json`.
- [ ] Read the campaign brief and current user corrections.
- [ ] Identify rejected versions and do not reuse them.

## Stage 2 — Prepare

- [ ] Initialize or open the project workspace.
- [ ] Confirm VO parts and approved caption/Whisper JSON.
- [ ] Confirm gameplay source and usable ranges.
- [ ] Read `source-catalog.json`; confirm the overlay folder and owned SFX folder are the first search locations.
- [ ] Confirm intro and outro sources.
- [ ] For every MyInstants cue, record the exact original page URL and rights note; the homepage alone is insufficient.
- [ ] Record provenance.
- [ ] Complete shot plan and event plan.
- [ ] Run preflight.

## Stage 3 — Edit visuals

- [ ] Build true 1080x1920 9:16.
- [ ] Use full-width 1080x1350 4:5 gameplay.
- [ ] Match shots to narration.
- [ ] Add hard-pop captions only.
- [ ] Track arrow/circle in output coordinates.
- [ ] Sequence reactions after tracking cues.
- [ ] Preserve/add purposeful VFX.
- [ ] Check safe zones and text-bearing mirror rules.

## Stage 4 — Build audio

- [ ] Decode sources to 48kHz stereo.
- [ ] Measure and trim MP3 lead silence.
- [ ] Level-match each SFX clip.
- [ ] Schedule every cue to the first visible event frame.
- [ ] If camera-flash is selected, remove the generic intro pop by default.
- [ ] Duck narration deterministically around cues.
- [ ] Stretch/trim riser to video end.
- [ ] Mix with fixed headroom; do not re-gain effects away.

## Stage 5 — Verify

- [ ] Decode final AAC.
- [ ] Check every required cue at its timestamp.
- [ ] Check integrated loudness and true peak.
- [ ] Check full decode.
- [ ] Check captions against approved tokens.
- [ ] Check visual event frames and VFX.
- [ ] Complete QA report.

## Stage 6 — Deliver

- [ ] Name a new revision clearly.
- [ ] Upload only the checked revision.
- [ ] Verify uploaded metadata and not-trashed status.
- [ ] Present the final deliverable and QA report.
