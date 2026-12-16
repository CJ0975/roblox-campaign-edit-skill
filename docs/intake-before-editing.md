# Mandatory intake before editing

An AI agent must not begin cutting footage, searching for reactions, generating captions, or building audio until this intake is complete. The exact collaboration sequence is documented in `docs/workflow-from-brief-to-edit.md`.

## Required questions

1. What is the campaign brief, game, objective, audience, platform, and desired action?
2. What are the approved references, campaign instructions, rejected versions, and prior correction notes?
3. What exact script and/or voiceover should be used? Is the VO final and approved?
4. What caption/Whisper file is approved?
5. What gameplay footage and source ranges are available, and which scenes support each claim?
6. What is the target duration before any pitch/speed adjustment?
7. What intro and outro sources are selected? For Knife Rivals, default to the camera-flash source and metallic riser.
8. What date, CTA, claims, and forbidden topics must be preserved?
9. Which visual reactions, overlays, logos, and SFX are approved or required?
10. Where should the final deliverable be uploaded?

## Required brief-to-script sequence

When the user supplies a content brief and footage but not a final script:

1. Read the brief, footage, campaign instructions, references, and prior corrections.
2. Extract the factual claims, feature order, audience/platform, tone, CTA/date, forbidden topics, target duration, visual/audio taste, and footage support.
3. Draft a script using only that extracted specification and return it to the user for editing.
4. Wait for the user to edit and return the script.
5. Preserve the exact returned wording and ask about contradictions instead of silently rewriting it.
6. Mark the script approved only after the user confirms it; then receive/create the final VO and approved captions.
7. Start visual editing only after the final VO, captions, selected assets, and destination are confirmed.

If the user supplies a final script at the start, skip the drafting loop but still confirm that it is approved. An agent-generated draft is never final merely because it was written.

## Stop conditions

Stop and ask the user if:

- the campaign brief is missing;
- the supplied footage or references cannot be inspected;
- the final VO or approved script is missing;
- the user has not reviewed/approved a newly drafted script;
- two possible VO files are present and the order is unclear;
- captions are missing or not approved;
- intro/outro source is ambiguous;
- a reaction/SFX asset is required but no accurate source exists;
- target duration or CTA is unclear;
- delivery destination is not confirmed.

## Intake record

Write the answers and state transitions into `project-config.json` and `intake-form.md` before visual editing. The record must show exactly which brief, footage, script version, VO, caption file, source assets, and constraints the agent used.

A user may ask the agent to draft a script first. In that case, draft the script, return it for user editing, wait for the edited version, get approval, then create or receive the final VO, then begin editing. Never silently turn an unapproved draft into the final narration.
