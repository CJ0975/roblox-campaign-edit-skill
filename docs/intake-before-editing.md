# Mandatory intake before editing

An AI agent must not begin cutting footage, searching for reactions, generating captions, or building audio until this intake is complete.

## Required questions

1. What is the campaign brief, game, objective, audience, platform, and desired action?
2. What are the approved references and rejected versions?
3. What exact script and/or voiceover should be used? Is the VO final and approved?
4. What caption/Whisper file is approved?
5. What gameplay footage and source ranges are available?
6. What is the target duration before any pitch/speed adjustment?
7. What intro and outro sources are selected? For Knife Rivals, default to the camera-flash source and metallic riser.
8. What date, CTA, claims, and forbidden topics must be preserved?
9. Which visual reactions, overlays, logos, and SFX are approved or required?
10. Where should the final deliverable be uploaded?

## Stop conditions

Stop and ask the user if:

- the campaign brief is missing;
- the final VO or approved script is missing;
- two possible VO files are present and the order is unclear;
- captions are missing or not approved;
- intro/outro source is ambiguous;
- a reaction/SFX asset is required but no accurate source exists;
- target duration or CTA is unclear;
- delivery destination is not confirmed.

## Intake record

Write the answers into `project-config.json` and `templates/intake-form.md` before visual editing. The agent must be able to show exactly which brief, VO, caption file, source assets, and constraints it used.

A user may ask the agent to draft a script first. In that case, draft the script, get approval, then create or receive the final VO, then begin editing. Never silently turn an unapproved draft into the final narration.
