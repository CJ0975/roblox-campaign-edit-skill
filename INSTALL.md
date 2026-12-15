# Installation and standard method of use

This repository is the complete reusable Roblox Campaign Video Editor skill. It is designed to be used by an AI editing agent, not only read as a document.

## 1. Install once

```bash
git clone https://github.com/CJ0975/roblox-campaign-edit-skill.git
cd roblox-campaign-edit-skill
python scripts/verify_package.py
```

If the AI platform supports native skills, register `SKILL.md` as the skill entrypoint and expose the repository scripts as local tools. If it does not support native skills, tell the agent to read `AGENTS.md` and `SKILL.md` before starting and give it access to the cloned folder.

Do not put a GitHub token in prompts, files, URLs, or the repository.

## 2. Initialize every new campaign

```bash
python scripts/init_project.py \
  --project-dir ../projects/my-roblox-campaign \
  --name my-roblox-campaign
```

The initializer creates:

```text
my-roblox-campaign/
├── project-config.json
├── shot-plan.csv
├── sfx-event-plan.json
├── asset-provenance.json
├── qa-report.md
├── footage/
├── voiceover/
├── captions/
├── assets/
├── work/
└── output/
```

Copy only approved project media into those folders. Do not copy secrets.

## 3. Fill the input contract

Before editing, set these fields in `project-config.json`:

- campaign/project name;
- duration and sample rate;
- visual master or source video;
- supplied voice file;
- approved caption JSON;
- approved Whisper JSON;
- selected camera-flash intro source;
- selected metallic outro riser;
- event-plan path;
- final output path.

Replace every placeholder. Record Drive IDs or source URLs in `asset-provenance.json`.

## 4. Run preflight

```bash
python scripts/preflight.py --config ../projects/my-roblox-campaign/project-config.json
```

Preflight must pass before the AI starts rendering. A failed preflight is a stop condition, not a warning to ignore.

## 5. Give the AI agent the canonical instruction

> Work inside the supplied project workspace. Read `AGENTS.md` and `SKILL.md` from the Roblox Campaign Video Editor repository. Follow the project shot plan, event plan, and provenance files. Preserve the supplied final VO and approved caption wording/timing. Use the premium profile. Build the visual edit first, then build a lead-trimmed, level-matched SFX bus with deterministic narration ducking. When the camera-flash source is selected, make it the only intro cue unless a second impact is explicitly requested. Run every QA gate and write measured results before presenting or uploading the final MP4.

## 6. Definition of done

The agent must produce:

- final H.264 MP4;
- `edit-plan.json` or completed `shot-plan.csv`;
- completed `sfx-event-plan.json`;
- completed `asset-provenance.json`;
- `qa-report.md`;
- no unresolved placeholders;
- no missing required assets;
- final AAC cue checks;
- full decode pass;
- verified upload link if delivery was requested.

## 7. Updating the skill

Pull the latest repository before starting a new campaign:

```bash
git pull --ff-only
python scripts/verify_package.py
```

Read `CHANGELOG.md` for behavior changes. Do not silently mix rules from an older copied version with the latest repository.
