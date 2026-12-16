# SFX sourcing and semantic matching

The right effect is chosen by the event meaning, not by a generic sound that happens to be available.

## Source hierarchy

Before web discovery, use the user-designated source catalog in `docs/approved-source-catalog.md`:

- Owned overlay/meme-picture folder: https://drive.google.com/drive/folders/1d4C_wWLuWY8gNvoi_j4NGM_4ozSaI8xC
- Owned SFX library: https://drive.google.com/drive/folders/1PEUR55vC1ykFwTJBW2shylYxMskWnEWI
- Owned MEME SFX subfolder: https://drive.google.com/drive/folders/1VpJZYP9IRz-EO_2cmMQ1oqs61HukFJF4
- Current approved camera flash: https://drive.google.com/file/d/14nG2t97JAFRivkDk_8lGgnA-80c7leEu/view?usp=drivesdk
- Permitted web discovery fallback: https://www.myinstants.com/ (exact page and usage review required)
- Exact MyInstants pages used by the Knife Rivals reference: BRUH `https://www.myinstants.com/en/instant/bruh/`; FAHHHH `https://www.myinstants.com/en/instant/fahhhhhhhhhhhhhh-3525/`; check `https://www.myinstants.com/en/instant/check-mark-51857/`; VINE BOOM `https://www.myinstants.com/en/instant/vine-boom-sound-70972/`.
- MyInstants terms reviewed at https://www.myinstants.com/en/terms_of_use.html. These pages exposed downloads but no asset-specific license; do not assume royalty-free or commercial rights. The exact source-page table, uploader notes, direct retrieval URLs, reference times, and Drive alternatives are in `approved-source-catalog.md` and `templates/source-catalog.json`.

1. Exact user-provided Drive file.
2. Approved local asset with provenance.
3. Licensed/permissioned source such as a properly attributed sound library.
4. Discovery sources such as MyInstants only when the user permits their use and the exact source page is recorded.
5. Stop and ask when no accurate source exists.

For the Knife Rivals reference:

- Intro: `camera-flash-sound-effect.mp3` from the user’s Drive folder. It is the only intro cue by default.
- Outro: `popular-riser-metallic-sound-effect.mp3` from the user’s Drive folder, stretched/trimmed to the exact final frame.
- Meme examples: BRUH, SpongeBob disappointed, VINE BOOM, check mark, and FAHHHH from approved/provenance-recorded sources.
- Transition: approved whoosh source, lead-trimmed at each slide.

## Search queries

Use exact semantic queries, then inspect and record the original page:

- `camera flash sound effect mp3`
- `transition whoosh sound effect mp3`
- `BRUH reaction sound effect mp3`
- `SpongeBob disappointed sound effect mp3`
- `VINE BOOM sound effect mp3`
- `check mark success sound effect mp3`
- `metallic riser sound effect mp3`

Search results are discovery only. Do not treat the first result, filename, or thumbnail as proof that it is the right sound.

## Event mapping

Before mixing, every event must have:

- visual event name;
- first visible frame/time;
- exact SFX source and source page/Drive ID;
- why the sound matches the event;
- source lead-silence measurement;
- trimmed onset;
- event gain and duck amount;
- final-AAC verification timestamp.

Examples:

- white flash/zoom → camera-flash sound, not a generic pop;
- slide movement → whoosh;
- tracked arrow → ding;
- tracked circle → pop;
- confused monkey → BRUH;
- SpongeBob picture → disappointed SpongeBob sound;
- green flicker/check → check cue;
- shocked Pikachu → VINE BOOM;
- CTA popup → short CTA pop;
- final CTA/closing line → user-selected metallic riser ending at video end.

Trim lead silence, level-match each clip, duck narration briefly, and check the decoded AAC. A waveform-only check is not sufficient.
