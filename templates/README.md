# Templates

Copy these files into a new project and replace every starter value before rendering:

- `project-config.json` — intake/status gate, paths, selected source map, mix targets, CTA/date, and delivery destination.
- `intake-form.md` — campaign, script/VO, captions, assets, audio, and approval record.
- `shot-plan.csv` — narration-matched visual plan.
- `sfx-event-plan.json` — timestamped VFX/SFX event plan with semantic source keys.
- `visual-audio-event-map.csv` — first-visible-frame, overlay, SFX onset, semantic match, provenance, and final-AAC fields.
- `asset-provenance.json` — local paths, original source IDs/URLs, usage review, selected approval, and semantic reason.
- `asset-research-log.csv` — exact search query, original source, licensing note, downloaded file, and match rationale.
- `qa-report.md` — required final QA record.
- `agent-runbook.md` — stage-by-stage execution checklist.
- `../integrations/external-skill-lock.json` — copied into initialized projects with the pinned external skill/tool stack.

The AI agent must not leave placeholder paths, source IDs, candidate assets, unchecked approval gates, unverified external capabilities, or emoji-only substitutions in a final project. The initializer deliberately creates a failing pending state so an agent cannot mistake the templates for completed intake.
