---
name: roblox-campaign-edit
display_name: Roblox Campaign Video Editor
version: 1.5.0
purpose: Produce narration-led Roblox campaign videos with a consistent social-ad design language, preserved approved speech/captions, tracked overlays, synchronized VFX/SFX, and delivery-grade QA.
activation: Use when an AI agent is asked to edit, revise, or QA a Roblox campaign, launch, pre-launch, gameplay advertisement, or short-form social video.
primary_output: H.264 MP4, 1080x1920 9:16, 60fps, AAC 48kHz stereo.
---

# Roblox Campaign Video Editor

This is a reusable production skill for an AI video-editing agent. It is not a single project backup. It encodes the workflow, taste, technical format, build rules, correction rules, audio/VFX synchronization, and QA gates established in the Knife Rivals campaign.

A skill cannot honestly guarantee identical output when source footage, speech, captions, assets, or editing tools are missing or unsuitable. It is designed to make the process deterministic and fail-safe: inspect inputs, preserve approved material, record decisions, validate the result, and stop instead of inventing missing assets.

## Agent operating contract

- Treat the supplied final VO and approved caption file as locked creative assets.
- Treat the narration as the spine of the edit; gameplay must illustrate the words.
- Treat the actual visual event as the timing source for every VFX/SFX cue.
- Never call an SFX “synced” because it exists in a waveform. Verify the audible onset in the final AAC output.
- Never remove normal meme or essential SFX to solve one harsh cue. Only the explicitly identified harsh cue may be heavily attenuated.
- Never perform a final loudness pass that re-gains short effects until they become buried. Build and measure the forward SFX mix first, then apply fixed headroom and safe limiting.
- Preserve approved VFX instead of replacing them with a silent or stripped visual stream.
- Stop and ask for a missing source, an ambiguous asset, or a missing destination repository. Do not guess.

## 1. End-to-end workflow

### Phase A — brief and inputs

1. Read the campaign brief, references, current user constraints, and prior rejected versions.
2. Confirm the game name, campaign objective, launch/pre-launch status, claims, date, CTA, and forbidden topics.
3. Inventory all inputs: gameplay, VO parts, script/transcript, approved Whisper/caption JSON, logos, reactions, SFX, destination folder, and any approved visual master.
4. Record asset provenance in `asset-provenance.json`. For Drive assets, record the file ID and exact filename. For web assets, record the source page URL.
5. If a source is missing or two assets are plausible, ask the user before building.

### Script collaboration gate

When the user has supplied a brief and footage but not a final script, inspect both before writing. Extract factual claims, feature order, CTA/date, forbidden topics, tone, duration, and which footage supports each claim. Draft the script and return it to the user for editing. Wait for the user's edited version. Preserve the exact user-returned wording and treat it as locked only after the user confirms approval. Do not create final VO, captions, or an edit from the agent's unapproved draft. If the user supplied a final script at the start, confirm approval and skip only this draft-review loop.

### Phase B — speech and plan

6. Preserve the supplied final script and VO. If the user edited the agent's draft, the returned user version is authoritative; do not silently restore earlier wording. Concatenate VO parts in the approved order.
7. Remove dead air only. Do not rewrite, clone, regenerate, or add spoken content.
8. Load the approved caption JSON. Validate normalized token equality against the approved Whisper word JSON before rendering.
9. Create `edit-plan.json` with output time, source clip/time range, narration purpose, crop/scale, overlay, VFX, SFX, transition, mirroring decision, and safe-zone notes.
10. Reject generic shots that contradict the narration, hide the action, or require forbidden text-bearing mirroring.

### Phase C — visual edit

11. Build a true 1080x1920 vertical canvas.
12. Use full-width 1080x1350 4:5 gameplay at approximately y=285 over a subdued blurred duplicate background. Do not use a small centered gameplay card.
13. Add hard-pop captions from the approved file. Captions do not slide, fade, bounce, or transition.
14. Use real relevant reaction images/GIFs and real platform branding. Never create fake reaction cards when real assets are required.
15. Track arrows and circles to the actual object in output coordinates, including non-linear x/y movement.
16. Add VFX deliberately: flash, zoom, slide, green flicker, reaction pop, or CTA motion must explain or emphasize the narration. Do not decorate every beat.
17. Inspect text before mirroring. Never mirror frames containing HUD, timer, usernames, logos, world signs, mode labels, or other readable writing.

### Phase D — audio edit

18. Decode every MP3 to 48kHz stereo and detect/trim encoded leading silence before scheduling it.
19. Build a separate SFX bus with a JSON event plan. Level-match each source clip before applying event gain so quiet ding/pop files cannot disappear.
20. Use the actual first visible frame as the SFX onset. The visual timeline wins over a filename or planned timestamp when they differ.
21. Use deterministic narration ducking around each cue. Do not rely only on an unpredictable one-pass sidechain detector.
22. The current approved intro default is the user-selected `camera-flash-sound-effect.mp3`, synced to the white flash/zoom-out at 0.00s. When this flash source is selected, it is the only intro cue: do not layer the old generic 0.18s pop over it unless the user explicitly requests a second impact. If a user selects a different intro source, confirm the exact filename and record it.
23. Use the user-selected metallic riser for the outro and trim/time-stretch the audible cue to the exact video end.
24. Mix voice and forward SFX, apply modest fixed headroom, encode AAC, then inspect the decoded AAC—not only WAV intermediates.

### Phase E — QA and delivery

25. Run media, caption, visual, VFX, SFX, loudness, safe-zone, and decode QA.
26. Render a full-duration contact sheet plus targeted event frames.
27. Write `qa-report.md` with failures and fixes, not only pass/fail claims.
28. Upload only the new checked deliverable. Verify the uploaded file is not trashed and its metadata/link/size are correct.
29. Present the final deliverable, not scratch files or an obsolete revision.

## 2. Creative taste and design language

### Overall taste

- Energetic, readable, direct, and campaign-focused.
- The result should feel like a Roblox launch ad/social campaign, not a raw gameplay reupload.
- Use visual change when the narration changes thought, action, or emphasis.
- Prefer restraint over clutter. Every reaction, arrow, circle, VFX, SFX, and zoom needs a reason.
- Preserve gameplay readability; do not cover the rival, projectile, kill, timer, mode label, CTA, or important HUD.
- Use real assets and record their provenance.

### Gameplay presentation

- Foreground gameplay is full width and true 4:5.
- Background is a blurred duplicate, lower brightness and saturation.
- Use restrained contrast, saturation, brightness, and quality-preserving enhancement.
- Use short punch-in zooms that return smoothly to 1.0x.
- Use a few purposeful slide transitions instead of constant presets.

### Caption taste

- Hard-pop captions only; no caption animations.
- Bold, high-contrast text with a black outline/stroke.
- One to three words/groups per pop according to the approved file.
- White neutral text; yellow approved emphasis.
- Keep captions around the central/lower-middle band, approximately y=1160, above the conservative bottom safe boundary.

### Reaction taste

- Small, short, semantically relevant reactions.
- Keep reactions central/lower-middle and away from the right action rail.
- Reactions wait until explanatory arrow/circle cues exit.
- Never let a reaction cover a tracked cue or the action it explains.

## 3. Technical format and safe zones

### Required export

- 1080x1920, 9:16.
- 60fps.
- H.264, yuv420p, quality-preserving CRF around 16 when re-encoding.
- AAC, 48kHz, stereo. 192–256kb/s is acceptable; use 256kb/s for the forward-SFX reference build.
- Keep duration equal to the approved VO timeline.
- Final true peak target: at or below approximately -1.5 dBTP; -2.3 dBFS was the checked v14 result.
- Final loudness is normally around -17 to -14.5 LUFS depending on the brief and speech density. Do not sacrifice SFX audibility to hit a single integrated number.

### Composition

- Foreground gameplay: 1080x1350 4:5 at approximately y=285.
- Blurred duplicate fills the remaining canvas.
- Conservative added-graphic margins:
  - top approximately 288px;
  - lower safe boundary approximately y=1248;
  - left approximately 48px;
  - right approximately 192px.
- Keep added text, CTA, logo, arrow, circle, and reactions inside the central safe band and away from the lower-right action rail.

## 4. Speech and captions

### Locked assets

- Supplied VO is authoritative.
- Approved caption JSON is authoritative.
- If a fresh transcript is unavailable, use the stored approved JSON; never invent a transcript.

### Rules

- Preserve every spoken word and approved timing.
- Remove dead air only.
- Validate normalized token equality before and after rendering.
- Never rewrite the hook, date, CTA, or feature claims without explicit approval.
- Keep pre-launch wording and date until the campaign is launched.

## 5. Shot planning

Every edit must have a shot table containing:

- output start/end;
- source clip and source time;
- crop/scale;
- narration phrase illustrated;
- intended object/event;
- VFX/SFX cue;
- transition boundary;
- safe-zone note;
- mirroring allowed yes/no and why.

The shot plan is not optional. It prevents generic gameplay, contradictory footage, and effects detached from the speech.

## 6. VFX, tracking, and motion

### Intro

- Flash white briefly at the opening.
- Start the foreground zoomed in and smoothly return to 1.0x.
- The selected camera-flash SFX’s trimmed audible onset must begin at the flash’s first frame, 0.00s in the reference build, and it is the only intro cue by default.
- Never leave the flash visual silent or let the sound arrive late.

### Slide transitions

Use a few meaningful slides. A reference pattern is:

- slide left into the long-throw explanation;
- slide right into movement/FPS explanation;
- slide up from one-on-one to team mode;
- slide left into the final payoff.

For each slide:

- preserve the approved caption timeline;
- calculate the actual window;
- put the trimmed whoosh at the window’s first visible frame;
- spot-check frames before and after the boundary.

### Arrow

- Use a real red arrow asset.
- Track the arrow tip to the throw target/projectile.
- Calculate coordinates after crop/scale.
- Keyframe both x and y if the target moves.
- The ding starts when the arrow first becomes visible.

### Circle

- Circle the actual rival/object.
- Track non-linear movement and jumps.
- Keep the circle from covering the subject.
- The pop starts when the circle first becomes visible.

### Green success treatment

- Use a visible but restrained green flicker/tint.
- Start the check cue at the flicker onset.
- Do not turn the entire frame into an unreadable neon wash.

### Reactions and CTA

- BRUH, SpongeBob, shouting, Pikachu, and other reactions must be real relevant assets.
- A reaction must not overlap the tracked arrow/circle cue.
- Keep Discord branding and CTA text readable.
- Preserve factual date and invite URL.

## 7. Audio design and build rules

### SFX source hierarchy

1. User-selected Drive asset for explicitly requested cues.
2. User-supplied/local asset with recorded provenance.
3. Approved external source with recorded URL.
4. Stop and ask if none exists. Do not synthesize a replacement without approval.

### Lead-silence rule

For every MP3:

1. decode to 48kHz stereo;
2. measure the first meaningful onset using a short-time envelope;
3. trim encoded leading silence;
4. schedule the trimmed cue at the visual event time;
5. measure onset again after AAC encoding.

This is mandatory. The failed earlier mix had shutter and riser delays from hidden MP3 lead silence.

### Per-clip level matching

Downloaded effects have inconsistent mastering. Before event gain:

- level-match clips to a controlled peak, approximately -4dBFS in the reference builder;
- keep short natural fades/decays;
- trim long meme tails so they do not collide with later narration;
- apply event-specific gain afterward.

### Forward-SFX mixing

The goal is practical audibility on normal phone/headphone playback, not waveform presence.

1. Normalize VO around -16 LUFS.
2. Build a separate level-matched SFX bus.
3. Manually duck the narration around cues, typically 3–6dB for 100–300ms around short effects.
4. Mix ducked VO plus SFX without normalizing away the effects.
5. Apply modest fixed headroom, e.g. a 0.90 linear trim after the pre-master is measured.
6. Encode AAC at 48kHz.
7. Decode the final AAC and check each cue’s RMS/peak/onset.

Do not apply a careless one-pass loudnorm after the forward mix if it re-gains peaks, clips, or changes the cue-to-voice relationship. Measure first; use fixed headroom or a transparent limiter.

### Current v15 reference event map

These times are the Knife Rivals reference, not universal constants. For a new project derive equivalent times from its actual visuals.

| Cue | Time | Reference behavior |
|---|---:|---|
| camera-flash intro | 0.00s | user-selected flash source, lead-trimmed, starts with flash/zoom |
| slide whoosh 1 | 2.43s | starts at slide |
| arrow ding | 3.18s | starts with visible arrow |
| circle pop | 4.72s | starts with visible circle |
| BRUH | 5.58s | starts with reaction |
| SpongeBob | 6.20s | short trim, starts with reaction |
| movement whoosh | 7.00s | matches movement beat |
| FAHHHH | 8.68s | only heavily attenuated cue |
| slide whoosh 2 | 9.75s | starts at slide |
| green flicker/check | 17.66s | check starts with flicker |
| slide whoosh 3 | 21.23s | starts at slide |
| slide whoosh 4 | 27.67s | starts at slide |
| VINE BOOM | 28.30s | starts with Pikachu/reaction |
| CTA pop | 30.62s | starts with CTA popup |
| metallic riser | 30.75–33.85s | user-selected source, audible end equals video end |

### Harsh-cue rule

Only the identified harsh cue may be strongly reduced. In the reference project that is FAHHHH. Do not turn down every meme cue because one sound hurts.

## 8. Build records and output files

Every successful run writes:

- final MP4;
- `edit-plan.json`;
- `asset-provenance.json`;
- `sfx-event-plan.json`;
- `qa-report.md`;
- optional contact sheet and event-frame audit;
- intermediate audio only in a work directory, never presented as final.

Use configurable project roots. Do not hardcode `/home/user` in reusable deployments.

## 9. QA gates

### Media

- [ ] 1080x1920.
- [ ] 60fps.
- [ ] yuv420p.
- [ ] AAC 48kHz stereo.
- [ ] Duration equals approved timeline.
- [ ] Full decode passes with no errors.
- [ ] If revising only audio, video stream hash remains unchanged.

### Captions and speech

- [ ] Approved wording unchanged.
- [ ] Approved timing unchanged.
- [ ] Exact normalized token match.
- [ ] No invented speech/caption.
- [ ] No caption animation.

### VFX and visual

- [ ] Full-width 4:5 gameplay.
- [ ] Safe zones checked.
- [ ] Intro flash/zoom present.
- [ ] Slide windows present and preserve timing.
- [ ] Arrow tip lands on target in sampled frames.
- [ ] Circle follows rival in sampled frames.
- [ ] Reactions do not cover tracked cues or gameplay.
- [ ] Green flicker/check is visible but restrained.
- [ ] CTA/date/logo are factual and readable.
- [ ] No forbidden text-bearing mirror.

### SFX and mix

- [ ] Intro selected source is the exact user-approved file.
- [ ] Camera-flash SFX onset matches flash/zoom first frame.
- [ ] Every slide has a whoosh at its visible start.
- [ ] Ding/pop match arrow/circle onsets.
- [ ] BRUH, SpongeBob, VINE BOOM, check, CTA pop, and all required cues remain.
- [ ] Only FAHHHH receives strong attenuation.
- [ ] Riser starts at the intended beat and ends exactly at video end.
- [ ] Each cue is audible in the decoded final AAC.
- [ ] Final loudness/true peak are safe.

### Delivery

- [ ] New revision has an unambiguous name.
- [ ] Rejected versions are not presented as final.
- [ ] Destination folder/repository is confirmed.
- [ ] Upload verified and not trashed.
- [ ] Final file presented.

## 10. Adjustments and feedback rules

When the user says an effect is missing:

1. Do not defend integrated LUFS or waveform existence.
2. Check the decoded final AAC at the requested timestamp.
3. Compare effect RMS/peak to the narration during the event.
4. Trim source lead silence again if onset is late.
5. Raise only the affected cue or duck narration briefly.
6. Recheck neighboring cues and true peak.
7. Render a new revision; do not overwrite the old revision.

When the user says sync is wrong:

1. Inspect actual visual frames around the event.
2. Find the first visible frame of the VFX.
3. Set SFX onset to that frame after source-silence trimming.
4. Re-encode and spot-check final AAC.

When the user asks for a different source:

1. Identify the exact filename/file ID.
2. If a folder contains multiple plausible files, ask before guessing.
3. Record the chosen asset and provenance.
4. Rebuild only the affected cue when possible.

## 11. Tools and skills used

- FFmpeg/imageio-ffmpeg: decode, trim, resample, mux, AAC encode, full decode, loudness, true peak.
- Python: build orchestration, event plans, deterministic ducking, onset measurement, reports.
- NumPy/SciPy/SoundFile: signal analysis, resampling, level matching, WAV generation.
- Pillow: transparent asset preparation, CTA/logo composition, contact sheets and frame audits.
- Whisper JSON references: approved wording/timing validation.
- Humanizer, pinned in `integrations/external-skill-lock.json`: script drafting/refinement only when a script is not already locked.
- Rea-video and Watch-video, pinned in `integrations/external-skill-lock.json`: reference-video decomposition, timestamped frames, transcripts, and shot/event analysis. Follow each snapshot's trigger policy; never claim to have run a tool that was unavailable.
- Scrapling and BrowserSkill, pinned in `integrations/external-skill-lock.json`: public source extraction and authorized original-page inspection. Use them as research tools, not as permission to bypass access controls.
- Earshot, pinned in `integrations/external-skill-lock.json`: semantic SFX search/description/fit support. It cannot override a user-selected source or provenance record.
- Drive/Git tools: source recovery, provenance, delivery upload, post-upload verification.

The exact external repository commits, licenses, snapshots, and stage order are in `integrations/`. Run `python scripts/verify_external_skill_lock.py` before relying on the stack. If a stage-specific runtime is absent, use the documented fallback, record it, and stop if the missing tool prevents an accurate claim.

## 12. Regression warnings

- Do not reuse rejected v10/v11/v12 audio mixes as final audio.
- Do not schedule MP3s by filename duration; trim lead silence.
- Do not lower every effect because FAHHHH is harsh.
- Do not trust an isolated WAV bus without checking final AAC.
- Do not use integrated LUFS alone as proof of SFX audibility.
- Do not re-gain a forward SFX mix with an unexamined one-pass loudnorm filter.
- Do not let reactions cover tracked arrow/circle cues.
- Do not use decorative untracked coordinates.
- Do not mirror readable UI/world text.
- Do not change approved VO/caption wording or timing.
- Do not let the outro riser end early or continue past the final frame.
- Do not reintroduce a generic intro pop when the user selected a camera-flash-only intro.
- Do not upload before every QA gate passes.

## 13. Reusable correction prompts

### Master production

> Edit this as a narration-led Roblox campaign video, not a literal reupload. Preserve the supplied final VO and approved caption wording/timing. Match every gameplay change to the narration. Export true 1080x1920 9:16 with a full-width 1080x1350 4:5 gameplay hero area over a blurred duplicate. Use hard-pop captions only, conservative safe zones, real relevant PNG/GIF reactions, real platform branding, restrained grading, quality-preserving enhancement, and short zoom cuts that return to 1.0x. Do not add unrelated hooks, tier discussion, invented features, or engagement bait. Do not mirror text-bearing frames. Create the edit plan, asset provenance, SFX event plan, and QA report before delivery.

### VFX-preservation and sync

> Preserve and verify the actual visual effects: intro flash/zoom, slide transitions, tracked arrow, tracked circle, reaction popups, green flicker/check treatment, and CTA. Find the first visible frame of every VFX event and place its corresponding SFX onset on that frame after trimming source lead silence. Do not strip, silence, or replace the approved visual stream.

### Forward-audible SFX fix

> Rebuild the SFX bus from the exact user-selected sources. Trim every MP3’s leading silence, level-match each clip, and apply event gains after matching. Manually duck narration 3–6dB around each cue. Keep all normal meme and transition SFX; strongly attenuate only FAHHHH. Do not apply a one-pass loudnorm step that re-gains or buries short effects. Decode the final AAC and report timestamped cue RMS/peak/onset checks.

### Camera-flash intro fix

> Use the exact user-approved `camera-flash-sound-effect.mp3` for the intro. Trim its encoded lead silence and align its audible onset to the first frame of the white flash and zoom-out at 0.00s. Remove the generic intro pop at 0.18s unless the user explicitly asks for a second impact; the selected camera-flash cue must be the only intro effect by default. Keep the rest of the mix and visual stream unchanged unless the brief says otherwise.

### Tracking fix

> Inspect actual frames after crop/scale. Keyframe arrow and circle to the visible object with both x and y movement. The arrow tip must land on the target/projectile and the circle must follow the moving rival. Delay reaction images until the tracking cue exits. Never mirror text-bearing footage.

### Riser end fix

> Use the user-selected metallic riser. Trim or time-stretch after removing lead silence so the audible riser starts at the intended final-section beat and ends exactly on the final video frame. Verify by decoding the final AAC.

### Final QA/upload

> Run media, caption, safe-zone, VFX, tracking, SFX onset, SFX audibility, integrated loudness, true peak, riser-end, and full-decode QA. Write a report with measured values. Upload only the new checked revision to the confirmed destination and verify it afterward.

## 14. Reference implementation: Knife Rivals v15

- Output: 1080x1920, 60fps, 33.850s.
- Video stream preserved byte-for-byte from the checked v10 visual master.
- Intro source: user-selected `camera-flash-sound-effect.mp3` from Drive folder `1PEUR55vC1ykFwTJBW2shylYxMskWnEWI`.
- The camera-flash cue is the only intro cue; the competing generic 0.18s intro pop was removed after listening feedback.
- Intro camera-flash onset: 0.00s with white flash/zoom-out.
- Camera-flash presence was brought forward and narration ducking was deepened during the intro.
- Forward-SFX mix: per-clip level matching, deterministic narration ducking, fixed headroom, final AAC spot checks.
- Latest checked metrics: approximately -16.9 LUFS integrated and -2.3 dBFS true peak.
- Latest Drive revision: `Knife-Rivals-prelaunch-revision-v15-camera-flash-only-intro.mp4`.
- Reference QA: `/home/user/roblox-refs/edit-v15-camera-flash-only-intro/QA-report-v15.md`.

## 15. Mandatory intake and approval gate

Before any timeline edit, the agent must receive and record:

- campaign brief, game, objective, audience, platform, and references;
- rejected versions and reasons;
- approved script or final VO files and order;
- approved caption and Whisper timing files;
- target duration before pitch/speed adjustment;
- CTA, date, claims, forbidden topics, and delivery destination;
- gameplay footage/source ranges;
- selected intro/outro sources;
- reaction pictures, overlays, logos, and SFX requirements.

If a new script is requested, draft it and get approval before creating final VO or editing. If the final VO is missing, editing is blocked. Do not let an agent silently use an old VO because it is available.

The intake answers belong in `project-config.json`, `intake-form.md`, and the provenance records. `voiceover_status` must be `approved` before preflight can pass.

## 16. Real meme and overlay sourcing

The visual result must use accurate real picture/GIF/PNG overlays, not emoji-only substitutes. Use the image-search tool to discover candidates, then open the original source page and record provenance. Search exact emotion + format, for example:

- `confused monkey puppet reaction transparent PNG`;
- `SpongeBob disappointed reaction transparent GIF`;
- `shouting man reaction transparent PNG`;
- `shocked Pikachu transparent PNG`;
- `Discord official brand assets`.

Preferred discovery sources include user-provided assets, Know Your Meme for exact meme identification, Tenor/GIPHY for GIF discovery, transparent-PNG sources after checking usage terms, and official brand pages/Brandfetch for platform branding. Search thumbnails are not provenance. Do not screenshot a result and do not use a generic reaction because it is convenient.

Every asset must have:

- exact filename;
- source page URL or Drive ID;
- usage/license note;
- semantic event and narration reason;
- intended output position/duration;
- approval status.

`check_asset_provenance.py` must pass. Emoji types are rejected unless the user explicitly requested emojis.

## 17. SFX sourcing and semantic matching

Choose effects by meaning, not by availability. Search exact event + sound, then inspect the original page and record it. Useful discovery queries include `camera flash sound effect mp3`, `transition whoosh sound effect mp3`, `BRUH reaction sound effect mp3`, `SpongeBob disappointed sound effect mp3`, `VINE BOOM sound effect mp3`, `check mark success sound effect mp3`, and `metallic riser sound effect mp3`.

Use the current source catalog first: overlay/visual-asset folder `https://drive.google.com/drive/folders/1d4C_wWLuWY8gNvoi_j4NGM_4ozSaI8xC`, owned SFX folder `https://drive.google.com/drive/folders/1PEUR55vC1ykFwTJBW2shylYxMskWnEWI`, and owned MEME SFX subfolder `https://drive.google.com/drive/folders/1VpJZYP9IRz-EO_2cmMQ1oqs61HukFJF4`. MyInstants is only a permitted fallback/discovery source, not a generic license. For the reference build, the exact pages were BRUH `https://www.myinstants.com/en/instant/bruh/`, FAHHHH `https://www.myinstants.com/en/instant/fahhhhhhhhhhhhhh-3525/`, check `https://www.myinstants.com/en/instant/check-mark-51857/`, and VINE BOOM `https://www.myinstants.com/en/instant/vine-boom-sound-70972/`. The fetched pages did not state an asset-specific license; record the rights decision and do not infer commercial permission. The full source table is in `docs/approved-source-catalog.md` and `templates/source-catalog.json`.

The event map must explicitly connect picture/VFX and SFX:

- white flash/zoom → camera-flash source, not generic pop;
- slide → whoosh;
- arrow → ding;
- circle → pop;
- accurate reaction picture → matching meme SFX;
- green flicker/check → check cue;
- Pikachu/shock → VINE BOOM;
- final CTA → metallic riser ending at video end.

Lead-trim, level-match, duck narration, and verify in decoded final AAC. Do not claim accuracy from a waveform-only check.

## 18. Non-optional intro/outro

When the campaign profile calls for the Knife Rivals treatment:

- camera-flash intro begins at 0.00s with the visual flash/zoom;
- the camera-flash cue is the only intro effect by default;
- the metallic riser is present under the CTA/closing line;
- the riser ends exactly on the last video frame;
- preflight fails when either source is unconfirmed or absent.

## 19. External skill stack and reproducibility contract

The workflow must not silently depend on an unnamed or moving external skill. The exact stack used to design and research this workflow is locked in `integrations/external-skill-lock.json`, with read-only instruction snapshots and licenses under `integrations/skill-snapshots/`.

Use the stack in this order when the campaign requires the stage:

1. Rea-video for reference-video decomposition and shot/event analysis.
2. Watch-video only under its explicit `/watch-video` trigger or an explicit user request for its frame/transcript pipeline.
3. Platform search/fetch first, then Scrapling for public-page extraction when normal retrieval is insufficient.
4. BrowserSkill only for an authorized browser session and original-page inspection; never use it to extract secrets or bypass access controls.
5. Humanizer only for an unapproved script draft; never apply it to approved VO, captions, claims, or timing.
6. Earshot for semantic SFX search, description, and fit critique; user-selected sources and provenance remain authoritative.
7. The Roblox visual/audio build, preflight, final-AAC verification, and delivery gates.

Run `python scripts/verify_external_skill_lock.py` before using the stack. A missing runtime must be recorded. If a missing dependency prevents a factual, visual, source, or audio conclusion, stop instead of guessing. These dependencies improve reproducibility; they do not create a guarantee of identical output when the input media, model, permissions, or runtime behavior differs.
