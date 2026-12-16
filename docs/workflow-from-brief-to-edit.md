# Exact collaboration workflow: brief to approved edit

This is the practical sequence used for the Knife Rivals work. The skill is not only an export specification; it is a gated collaboration between the user and the editing agent.

## 1. Receive the source package

The user provides as much as is available:

- content/campaign brief;
- gameplay footage and any source ranges;
- campaign instructions, requirements, references, and rejected versions;
- claims, launch date, CTA, audience, platform, and forbidden topics;
- any supplied VO, captions, logos, reactions, overlays, and SFX.

The agent reads the brief, inspects the supplied references and footage, inventories the usable footage ranges, and extracts a structured campaign specification. It must not draft from the brief while ignoring footage or campaign constraints.

## 2. Extract the campaign specification

Before writing, record:

- the factual claims and features that may be said;
- the order in which the campaign must explain them;
- hook, tone, audience, platform, duration target, date, and CTA;
- forbidden claims/topics and words that must not be introduced;
- gameplay evidence available for each claim;
- visual taste, audio taste, format, design, and pacing requirements;
- prior corrections, rejected versions, and adjustment rules.

If the brief, footage, and instructions conflict, stop and ask. Do not silently choose a version.

## 3. Draft and return the script for user editing

If the user has not supplied a final script, the agent creates a **draft script** from the extracted specification and the available footage. The draft is returned to the user for review and editing.

The draft is not final VO and is not permission to begin editing. The agent must wait for the user's response.

## 4. Accept the user's edited script as authoritative

The user may rewrite, cut, reorder, or correct the draft. When the user sends the edited version back:

1. preserve the user's exact returned wording;
2. re-check factual claims, CTA/date, forbidden topics, and footage support;
3. ask about any ambiguity or contradiction instead of silently rewriting it;
4. mark the returned script as the approved script only after the user confirms it is final;
5. do not restore text from the agent's earlier draft or "improve" the user's edits without approval.

If the user supplies a final script at the beginning, skip the drafting loop but still confirm that it is approved.

## 5. Receive final speech and captions

After the script is approved, receive or create the final VO only under the approval rules. Receive the approved caption/Whisper timing files. The final VO and approved caption wording/timing become locked creative inputs.

The agent may remove dead air or perform the approved audio normalization, but it must not rewrite, regenerate, clone, or add spoken content. No visual edit or final render begins while the script, VO, or captions are still pending.

## 6. Plan against the exact speech

Concatenate VO parts in the approved order, inspect timing, and map every narration beat to actual gameplay. Create the shot plan, visual/audio event map, and SFX plan before rendering. Do not use generic footage that does not illustrate the returned script.

## 7. Source assets and build the edit

Search the current owned Drive libraries first. For every picture, overlay, logo, and SFX, record the exact file ID or original page URL, usage note, semantic reason, and approval status. Then:

- build the true 1080x1920 composition;
- use the required full-width 4:5 gameplay presentation;
- preserve the approved caption wording/timing;
- add purposeful tracked overlays, reactions, transitions, and VFX;
- trim SFX lead silence and sync audible onsets to first visible events;
- mix forward SFX with deterministic narration ducking;
- preserve the approved VO and campaign facts.

## 8. Handle user adjustments as controlled revisions

When the user reports that a cue is missing, too quiet, too harsh, late, visually covered, or stylistically wrong:

1. inspect the decoded final output around the reported event;
2. compare it with the approved script, footage, event map, and prior correction;
3. change only the affected source, timing, gain, ducking, crop, track, overlay, or transition unless the user requests a broader change;
4. preserve all approved speech, captions, claims, and unrelated visual decisions;
5. render a new revision and rerun the applicable full QA gates.

Never defend a waveform-only result, remove normal meme/essential SFX to solve one harsh cue, or silently revert a user correction.

## 9. QA and delivery

Run media, captions, safe-zone, VFX/tracking, SFX onset/audibility, loudness, true-peak, final-AAC decode, and delivery checks. Write measured results in `qa-report.md`. Upload or present only the checked revision.

This sequence is encoded in `AGENTS.md`, `SKILL.md`, `INSTALL.md`, `docs/intake-before-editing.md`, the intake template, and the production prompts.
