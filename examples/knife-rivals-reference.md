# Knife Rivals v15 reference implementation

This is a method reference. Reuse the workflow, not the campaign-specific claims, date, CTA, or asset IDs for unrelated projects.

## Locked creative decisions

- Hook begins with “In this Roblox game…”
- No tier discussion.
- Pre-launch date: December 19.
- CTA: `discord.gg/kniferivals`.
- Full-width 1080x1350 4:5 gameplay inside 1080x1920 at 60fps.
- Approved captions: 142/142 normalized Whisper tokens across 55 groups.
- Visual VFX: flash/zoom, four slide transitions, tracked arrow, tracked circle, reactions, green flicker/check, Pikachu reaction, Discord CTA.

## v15 audio decisions

- Intro source: `camera-flash-sound-effect.mp3`, user-selected from Drive folder `1PEUR55vC1ykFwTJBW2shylYxMskWnEWI`.
- Camera-flash audible onset: 0.00s with the white flash/zoom-out.
- Lead silence removed from every MP3 before placement.
- Effects level-matched before event gains.
- Manual deterministic narration ducking used around cues.
- Normal meme and essential effects retained.
- Only FAHHHH strongly attenuated.
- Metallic riser starts 30.75s and ends exactly at 33.85s.
- The camera-flash cue is the only intro cue; the competing 0.18s generic pop was removed after listening feedback.
- Latest checked metrics: approximately -16.9 LUFS and -2.3 dBFS true peak.
- Visual stream hash remained `b3770fd3e895384a901ecf842f4566e6`.

## Known fixes

1. Never use a small centered gameplay card; use full-width 4:5.
2. Never let reactions cover arrow/circle cues.
3. Never use decorative untracked coordinates.
4. Never schedule MP3s without trimming lead silence.
5. Never lower every SFX to solve FAHHHH discomfort.
6. Never apply a one-pass loudnorm step that re-gains or buries short effects.
7. Never let the riser end early or continue beyond the final frame.
8. Never claim SFX are audible without decoding and checking final AAC.
9. When a folder contains multiple plausible intro sources, ask the user instead of guessing.
