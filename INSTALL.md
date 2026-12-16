# Installation and standard method of use

This repository is the complete reusable Roblox Campaign Video Editor skill. It is designed to be used by an AI editing agent, not only read as a document.

## 1. Install once

```bash
git clone https://github.com/CJ0975/roblox-campaign-edit-skill.git
cd roblox-campaign-edit-skill
python scripts/verify_package.py
```

If the AI platform supports native skills, register `SKILL.md` as the skill entrypoint and expose the repository scripts as local tools. The agent must also read `AGENTS.md`. If the platform does not support native skills, give the agent access to this cloned folder and explicitly tell it to read both files before starting.

Do not put a GitHub token in prompts, files, URLs, or the repository.

## 2. Verify the external skill stack

The repository includes commit-pinned instruction snapshots and third-party notices for the external capabilities used during the workflow: Rea-video, Watch-video, Scrapling, BrowserSkill, Earshot, and Humanizer.

```bash
python scripts/verify_external_skill_lock.py
```

This validates the lock and snapshots without installing or executing third-party code. To fetch the exact pinned repositories into a local runtime area, use:

```bash
python scripts/bootstrap_external_skills.py
```

Inspect and install each runtime only as needed. If a campaign stage needs a runtime command, install or expose the exact pinned dependency in the agent environment and record whether it was actually available. Never claim a reference was analyzed, a page was inspected, or an SFX was fit by a tool that was not run. Read `integrations/README.md` for the stage order and fallbacks.

## 3. Initialize every new campaign

```bash
python scripts/init_project.py \
  --project-dir ../projects/my-roblox-campaign \
  --name my-roblox-campaign
```

The initializer creates:

```text
my-roblox-campaign/
├── project-config.json
├── intake-form.md
├── agent-runbook.md
├── shot-plan.csv
├── sfx-event-plan.json
├── visual-audio-event-map.csv
├── asset-provenance.json
├── asset-research-log.csv
├── qa-report.md
├── brief/
│   ├── campaign-brief.md
│   ├── reference-links.md
│   ├── draft-script.md
│   └── approved-script.md
├── footage/
├── voiceover/
├── captions/
├── assets/
├── work/
└── output/
```

## 4. Mandatory intake before editing

The AI agent must ask for and record the campaign brief before touching the timeline:

- campaign objective, game, audience, platform, and references;
- approved script and final VO files/order;
- approved caption/Whisper files;
- target duration before pitch/speed adjustment;
- CTA, date, claims, and forbidden topics;
- gameplay footage/source ranges;
- selected intro and outro files;
- desired reaction pictures, overlays, logos, and SFX;
- final delivery destination.

If the user has not supplied a final script/VO, the agent must inspect the brief, footage, campaign instructions, and references, extract the requirements, draft a script, return it to the user for editing, wait for the edited version, and get approval before creating final VO or editing. The video is not allowed to proceed on an unapproved narration draft. The exact sequence is documented in `docs/workflow-from-brief-to-edit.md`.

## 5. Search and source real assets

Start with the user-designated sources in `docs/approved-source-catalog.md` and the copied `source-catalog.json`: the owned overlay/meme-picture folder, owned SFX folder, MEME SFX subfolder, and approved camera-flash file are recorded there. MyInstants is a permitted discovery site only when the user allows it and the exact original page is recorded.

For picture overlays, search the exact emotion and format, for example:

- `confused monkey puppet reaction transparent PNG`
- `SpongeBob disappointed reaction transparent GIF`
- `shouting man reaction transparent PNG`
- `shocked Pikachu transparent PNG`
- `Discord official brand assets`

Use image search for discovery, open the original source page, inspect the full asset, and record its URL/license in `asset-research-log.csv` and `asset-provenance.json`. Do not use emojis as a substitute for a requested picture/GIF.

For SFX, search semantically, for example:

- `camera flash sound effect mp3`
- `transition whoosh sound effect mp3`
- `BRUH reaction sound effect mp3`
- `SpongeBob disappointed sound effect mp3`
- `VINE BOOM sound effect mp3`
- `check mark success sound effect mp3`
- `metallic riser sound effect mp3`

Prefer the two resolved Drive libraries and their exact IDs in `docs/approved-source-catalog.md`, then licensed/permissioned sources. The Knife Rivals reference's exact MyInstants pages are recorded there for BRUH, FAHHHH, check mark, and VINE BOOM; the SpongeBob cue is a Drive file, not a MyInstants page. MyInstants pages did not show an asset-specific license, so do not infer royalty-free or commercial rights. A generic pop is not a camera flash.

## 6. Fill the input contract

Before editing, complete `project-config.json`, verify `integrations/external-skill-lock.json` and the stage-specific runtime/agent capabilities, then complete `intake-form.md`, `asset-provenance.json`, `asset-research-log.csv`, `shot-plan.csv`, and `visual-audio-event-map.csv`. Replace every placeholder and set the status gates only after the user has actually approved the inputs and the external capabilities have been verified. Confirm:

- `external_skill_status` is `verified`;
- `intake_status` is `complete`;
- `script_approved` is `true`;
- `voiceover_status` and `caption_status` are `approved`;
- final VO, approved caption JSON, and approved Whisper/timing JSON exist and are non-empty;
- `selected_assets_confirmed` is `true` and every selected asset has a downloaded local file;
- camera-flash intro source and metallic riser are selected and confirmed;
- every visual/audio asset has an original source, usage review, and semantic reason;
- CTA, campaign date or explicit `none`, and destination are confirmed.

The initializer deliberately writes `pending`/false values and starter files. Do not change those values just to make a check pass; complete the intake first.

## 7. Run preflight and provenance checks

```bash
python scripts/preflight.py --config ../projects/my-roblox-campaign/project-config.json
python scripts/check_asset_provenance.py \
  --provenance ../projects/my-roblox-campaign/asset-provenance.json \
  --research-log ../projects/my-roblox-campaign/asset-research-log.csv
```

Both checks must pass before the AI starts rendering. A failed check is a stop condition, not a warning to ignore.

## 8. Give the AI agent the canonical instruction

> Work inside the supplied project workspace. Read `AGENTS.md`, `SKILL.md`, and the premium profile from the Roblox Campaign Video Editor repository. Start with intake: require the campaign brief, approved script/final VO, approved captions, gameplay, selected intro/outro, and delivery destination before editing. Search for accurate real picture/GIF overlays and semantic SFX, inspect original source pages, and record provenance. Emojis are not substitutes for picture overlays. When the camera-flash source is selected, make it the only intro cue unless a second impact is explicitly requested. Build the visual edit first, then build a lead-trimmed, level-matched SFX bus with deterministic narration ducking. Run every QA gate and write measured results before presenting or uploading the final MP4.

## 9. Definition of done

The agent must produce:

- final H.264 MP4;
- approved campaign brief/intake record;
- approved script and final VO record;
- completed shot plan;
- completed visual/audio event map;
- completed SFX event plan;
- completed asset provenance and research log;
- `qa-report.md`;
- no unresolved placeholders;
- real picture/overlay assets rather than emoji substitutions;
- camera-flash intro and exact-end metallic riser;
- final AAC cue checks and full decode pass;
- verified upload link if delivery was requested.

## 10. Updating the skill

Pull the latest repository before starting a new campaign:

```bash
git pull --ff-only
python scripts/verify_package.py
```

Read `CHANGELOG.md` for behavior changes. Do not silently mix rules from an older copied version with the latest repository.
