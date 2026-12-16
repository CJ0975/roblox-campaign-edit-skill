# Approved source catalog for the Roblox campaign workflow

This catalog records the current source locations resolved from the connected Google Drive account and the exact MyInstants pages used by the Knife Rivals reference build. It is part of reproducibility: a generic "Drive" or "MyInstants" mention is not enough.

**Resolution date:** 2026-11-25 (Asia/Manila)

## Source priority

1. Search the current user-owned Drive libraries below first.
2. If the exact Drive asset is not available or does not semantically fit, use another approved/licensed source with a recorded URL and rights note.
3. Use MyInstants only when the user permits third-party meme-SFX sourcing. Record the exact original page URL, not only the homepage or a direct MP3 URL.
4. If the source is inaccessible, ambiguous, or has no defensible usage permission, stop and ask instead of guessing.

## Current user-owned Google Drive libraries

### Overlay and visual-asset library

- Folder name: **Memes**
- Drive folder ID: `1d4C_wWLuWY8gNvoi_j4NGM_4ozSaI8xC`
- Exact link: https://drive.google.com/drive/folders/1d4C_wWLuWY8gNvoi_j4NGM_4ozSaI8xC
- Resolution evidence: the connected Drive inventory returned 21 JPEG/PNG visual files under this folder.
- Role: accurate real reaction pictures and visual overlays. Use the original file rather than replacing it with an emoji or a generated reaction card.
- Usage note: Drive ownership/access is provenance, not a blanket public license. Record the exact selected file ID, filename, permission/approval status, and any downstream usage restriction in `asset-provenance.json`.

### Owned SFX library

- Drive folder ID: `1PEUR55vC1ykFwTJBW2shylYxMskWnEWI`
- Exact link: https://drive.google.com/drive/folders/1PEUR55vC1ykFwTJBW2shylYxMskWnEWI
- Resolution evidence: the connected Drive inventory returned the campaign SFX files and the `MEME` subfolder under this folder.
- Role: first-choice source for camera flash, shutter, whoosh, pop, ding, riser, and user-owned reaction effects.
- Usage note: record the exact Drive file ID and filename for every selected cue. Trim leading encoded silence, level-match, and verify the final AAC; source ownership does not replace technical QA.

### Owned meme-SFX subfolder

- Folder name: **MEME**
- Drive folder ID: `1VpJZYP9IRz-EO_2cmMQ1oqs61HukFJF4`
- Exact link: https://drive.google.com/drive/folders/1VpJZYP9IRz-EO_2cmMQ1oqs61HukFJF4
- Resolution evidence: the connected Drive inventory returned 30 MP3 files under this folder.
- Role: user-owned copies/variants of meme and reaction sounds. Search here before MyInstants.

### Reference Drive files

These exact files were resolved in the connected Drive inventory and are useful anchors for the Knife Rivals reference. They do not automatically approve a new campaign asset; confirm selection in the project record.

| Role | File | Drive file ID | Exact link | Usage/licensing note |
|---|---|---|---|---|
| Intro flash | `camera-flash-sound-effect.mp3` | `14nG2t97JAFRivkDk_8lGgnA-80c7leEu` | https://drive.google.com/file/d/14nG2t97JAFRivkDk_8lGgnA-80c7leEu/view?usp=drivesdk | User-owned Drive source; only intro cue by default; permission-based, not a public license. |
| Outro riser | `popular-riser-metallic-sound-effect.mp3` | `1Nt8Gn8CrEt0TKflIamFkI2EhTxYevUOb` | https://drive.google.com/file/d/1Nt8Gn8CrEt0TKflIamFkI2EhTxYevUOb/view?usp=drivesdk | User-owned Drive source; trim/stretch to the final frame; permission-based. |
| SpongeBob reaction | `spongebob-disappointed-sound-effect_isePyIO.mp3` | `1nYniwh368_A5FbCNIfti0iluEo54X1Ox` | https://drive.google.com/file/d/1nYniwh368_A5FbCNIfti0iluEo54X1Ox/view?usp=drivesdk | User-owned Drive source in `MEME`; no MyInstants page was used for this cue in the reference build. |
| Check cue copy | `check-mark_oPG7Xo5.mp3` | `1iBaykiub64NGTIKM6DUcPmjaP-WiktT_` | https://drive.google.com/file/d/1iBaykiub64NGTIKM6DUcPmjaP-WiktT_/view?usp=drivesdk | User-owned Drive copy is preferred for a new build when it is the approved matching file; retain historical MyInstants provenance below if the downloaded copy is used. |
| BRUH copy | `bruh.mp3` | `1J7I_LxjAU-1blGi5pfSQaZ_gY1EFakh3` | https://drive.google.com/file/d/1J7I_LxjAU-1blGi5pfSQaZ_gY1EFakh3/view?usp=drivesdk | User-owned Drive copy is preferred for a new build when approved; historical page provenance is recorded below. |
| VINE BOOM copy | `vine-boom.mp3` | `1Qit5U5UKd3Sahl9dqSR65hpYRLm9wWxu` | https://drive.google.com/file/d/1Qit5U5UKd3Sahl9dqSR65hpYRLm9wWxu/view?usp=drivesdk | User-owned Drive copy is preferred for a new build when approved; historical page provenance is recorded below. |
| FAHHHH copy | `faaah.mp3` | `1ve9TfXE5Dx3mXx8UDVlKr_qWGlLWMQpY` | https://drive.google.com/file/d/1ve9TfXE5Dx3mXx8UDVlKr_qWGlLWMQpY/view?usp=drivesdk | User-owned Drive copy is preferred for a new build when approved; historical page provenance is recorded below. |

## Exact MyInstants sources used by the Knife Rivals reference

- Site homepage: https://www.myinstants.com/
- Site terms used for rights review: https://www.myinstants.com/en/terms_of_use.html
- The exact page URLs below were present in the reference build's source logs and were re-fetched for this catalog on 2026-11-25.
- The page itself exposes an MP3 download and, where shown, an uploader. The fetched pages do **not** state an asset-specific Creative Commons, royalty-free, or commercial-use license. Do not infer one from the presence of a download button.
- MyInstants' terms grant limited personal, noncommercial access to the site and place responsibility for user content on uploaders; they are not a blanket license to redistribute third-party meme audio in a commercial campaign. Use only with the user's permission and a separate rights decision, or use the approved Drive copy/licensed replacement instead.

| Semantic event | Reference cue | Exact original source page | Page-listed MP3 download | Reference mapping | Source/license note |
|---|---|---|---|---|---|
| Confused/deadpan reaction to the mistake beat | BRUH | https://www.myinstants.com/en/instant/bruh/ | https://www.myinstants.com/media/sounds/movie_1.mp3 | 5.58s; starts with the confused-monkey reaction; level-matched and ducked | Page identifies uploader `tyronebigthugs213`; no asset-specific license shown; rights not assumed. |
| Shouting/shock reaction, intentionally restrained | FAHHHHHHHHHHHHHH | https://www.myinstants.com/en/instant/fahhhhhhhhhhhhhh-3525/ | https://www.myinstants.com/media/sounds/fahhhhhhhhhhhhhh.mp3 | 8.68s; starts with the shouting reaction; only strongly attenuated meme cue | Page identifies uploader `axelito__`; no asset-specific license shown; rights not assumed. |
| Success/confirmation beat | check mark | https://www.myinstants.com/en/instant/check-mark-51857/ | https://www.myinstants.com/media/sounds/check-mark_oPG7Xo5.mp3 | 17.66s; starts with the green flicker/check treatment | Page identifies uploader `ngarag`; no asset-specific license shown; rights not assumed. |
| Shocked reveal/reaction punctuation | VINE BOOM SOUND | https://www.myinstants.com/en/instant/vine-boom-sound-70972/ | https://www.myinstants.com/media/sounds/vine-boom.mp3 | 28.30s; starts with the shocked Pikachu reaction | Page did not expose an uploader or asset-specific license in the fetched content; rights not assumed. |

### What is not a MyInstants source

The SpongeBob disappointed cue in the reference build is the exact Drive file listed above. The visual SpongeBob GIF provenance is a separate visual-asset record. Do not invent a MyInstants SpongeBob page for either one.

## Required per-asset record

For every selected file, copy the exact source into the project log:

- Drive: folder ID, file ID, exact filename, Drive link, permission/approval note;
- MyInstants: site URL, exact original page URL, page title/uploader if shown, direct download URL only as a retrieval detail, rights/license note, and the semantic event;
- local file path, lead-silence measurement, trim, gain, event time, approval status, and final-AAC verification.

The catalog is a source map, not a substitute for approval. If a page changes, disappears, or cannot be cleared for the intended publication, stop and use the owned Drive source or ask the user.
