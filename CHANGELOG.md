# Changelog

## 1.5.0 — pinned external skill stack and reproducibility contract

- Added a commit-pinned lock for Rea-video, Watch-video, Scrapling, BrowserSkill, Earshot, and Humanizer.
- Added read-only skill/instruction snapshots and third-party license notices.
- Added stage order, trigger policies, runtime fallbacks, and no-credential/no-claim rules for the external stack.
- Added `scripts/verify_external_skill_lock.py` and made package verification validate the external lock.
- Expanded the tools/skills section and correction prompts so the external workflow is explicit rather than implied.
- Bumped the machine-readable manifest, skill frontmatter, and premium profile to 1.5.0.
- Added the resolved source catalog with both current Google Drive library links/IDs, Drive-first priority, exact reference MyInstants page URLs, rights notes, and semantic event mapping.
- Added the explicit brief-to-footage-to-script-draft-to-user-edit-to-final-VO/captions-to-edit collaboration loop, state fields, draft-script starter, and controlled adjustment procedure.

## 1.4.0 — mandatory intake, sourcing, provenance, and semantic event gates

- Added a hard campaign-intake gate for the brief, references, approved script, final VO, captions/Whisper timing, CTA/date, selected assets, and delivery destination.
- Added exact online search guidance for real memes, reactions, transparent PNG/GIF overlays, logos, and semantic SFX.
- Added original-source inspection, usage/licensing review, and provenance requirements.
- Rejected emoji-only substitutions and unresolved template provenance in the package checks.
- Added visual/audio event-map validation and semantic visual/SFX pairing requirements.
- Enforced the camera-flash intro at 0.00s and metallic-riser outro ending at `video_end`.
- Made `preflight.py` invoke strict asset provenance checks and fail on incomplete starter files, missing sources, unchecked intake, or unresolved event plans.
- Bumped the machine-readable manifest and premium profile to 1.4.0.

## 1.3.0 — deterministic distribution and agent runbook

- Added `AGENTS.md` with a strict agent contract and required execution order.
- Added `INSTALL.md` with the canonical clone, initialize, preflight, edit, QA, and delivery method.
- Added `profiles/premium-roblox-campaign.json` as the canonical premium production profile.
- Added `templates/agent-runbook.md` with stage-by-stage checkboxes.
- Added `scripts/init_project.py` for standard project workspace creation.
- Added `scripts/preflight.py` for fail-fast input and intro-event validation.
- Added `scripts/verify_package.py` for package completeness and credential scanning.
- Updated README with the reproducible method and distribution model.

## 1.2.0 — camera-flash-only intro correction

- Updated the reusable skill to make the selected camera-flash source the only intro cue by default.
- Added a regression rule prohibiting the old generic 0.18s pop unless explicitly requested.
- Added the v15 listening fix: stronger camera-flash presence and deeper intro narration ducking.
- Updated the Knife Rivals reference and final QA path.

## 1.1.0 — camera-flash and forward-SFX reliability update

- Defaulted the approved reference intro to `camera-flash-sound-effect.mp3`.
- Added exact-first-visible-frame VFX/SFX sync rules.
- Added per-clip SFX level matching before event gain.
- Added deterministic narration ducking instead of relying only on a detector.
- Added final AAC spot checks and explicit failure handling for buried effects.
- Added fixed-headroom guidance to avoid a one-pass loudnorm step re-gaining short effects.
- Added VFX preservation rules for flash/zoom, slides, tracking, reactions, green flicker/check, and CTA.
- Added repository/destination confirmation as a delivery gate.

## 1.0.0

- Initial reusable Roblox campaign production skill with format, design, caption, tracking, audio, QA, and delivery guidance.
