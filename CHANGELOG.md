# Changelog

## 1.1.0 — camera-flash and forward-SFX reliability update

- Defaulted the approved reference intro to `camera-flash-sound-effect.mp3`.
- Added exact-first-visible-frame VFX/SFX sync rules.
- Added per-clip SFX level matching before event gain.
- Added deterministic narration ducking instead of relying only on a detector.
- Added final AAC spot checks and explicit failure handling for buried effects.
- Added fixed-headroom guidance to avoid a one-pass loudnorm step re-gaining short effects.
- Added VFX preservation rules for flash/zoom, slides, tracking, reactions, green flicker/check, and CTA.
- Added repository/destination confirmation as a delivery gate.

## 1.2.0 — camera-flash-only intro correction

- Updated the reusable skill to make the selected camera-flash source the only intro cue by default.
- Added a regression rule prohibiting the old generic 0.18s pop unless explicitly requested.
- Added the v15 listening fix: stronger camera-flash presence and deeper intro narration ducking.
- Updated the Knife Rivals reference and final QA path.

## 1.0.0

- Initial reusable Roblox campaign production skill with format, design, caption, tracking, audio, QA, and delivery guidance.
