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

- Source catalog: `docs/approved-source-catalog.md` and `templates/source-catalog.json`.
- Overlay/visual-asset library: https://drive.google.com/drive/folders/1d4C_wWLuWY8gNvoi_j4NGM_4ozSaI8xC.
- Owned SFX library: https://drive.google.com/drive/folders/1PEUR55vC1ykFwTJBW2shylYxMskWnEWI; owned MEME subfolder: https://drive.google.com/drive/folders/1VpJZYP9IRz-EO_2cmMQ1oqs61HukFJF4.
- Intro source: `camera-flash-sound-effect.mp3`, user-selected from Drive folder `1PEUR55vC1ykFwTJBW2shylYxMskWnEWI`.
- Reference MyInstants page provenance: BRUH `https://www.myinstants.com/en/instant/bruh/`; FAHHHH `https://www.myinstants.com/en/instant/fahhhhhhhhhhhhhh-3525/`; check `https://www.myinstants.com/en/instant/check-mark-51857/`; VINE BOOM `https://www.myinstants.com/en/instant/vine-boom-sound-70972/`.
- SpongeBob disappointed sound: Drive file `1nYniwh368_A5FbCNIfti0iluEo54X1Ox`; no MyInstants page was used for that cue.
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
