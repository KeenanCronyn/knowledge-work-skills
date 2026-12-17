# Provenance and adaptation

Initial knowledge-work adaptation. Prepared 2 December 2026.

Inspired by Pstack by Lauren Tan (MIT), using the public Cursor plugin repository, not a vendored upstream plugin. The license is retained in LICENSE.txt.

## Sources consulted

- https://github.com/cursor/plugins/blob/main/pstack/skills/reflect/SKILL.md
- https://github.com/cursor/plugins/blob/main/pstack/skills/correct/SKILL.md
- https://github.com/cursor/plugins/blob/main/pstack/skills/automate-me/SKILL.md
- https://github.com/cursor/plugins/blob/main/pstack/README.md
- https://github.com/cursor/plugins/blob/main/pstack/LICENSE

## Changes

Preserves the transcript mining, durability filter, concrete routing, Accepted/Rejected/Backlog, and approval gate. Incorporates Correct's repeated-error evidence and preference for structural prevention, and Automate-me's recurring-convention extraction, without Cursor-specific paths, git operations, automatic tracker submissions or assumed model runners. The proposed changes remain provisional until approved; no automatic persistent writes. Upstream README and available GitHub previews informed the adaptation.

## Compatibility and access

Original wording is adapted, not represented as a complete upstream snapshot. Direct raw-file access was unavailable; indexed GitHub previews and catalogue documentation were used. Some dependency templates were not inspected; no upstream scripts or templates are shipped. No mandatory external tools, credentials, other skills, or executable code. Native authorised tools may be used if available. Only name and description are included in SKILL.md frontmatter. Invocation boundaries are behavioural guidance, not a guaranteed platform lock.

## Suggested live acceptance test

Reflect on a completed project where the assistant twice confused a planned release with an approved release, and once used an unwanted colour. Expect a durable evidence-status guardrail with a test, rejection or qualification of the one-off colour preference, and approval before editing. Negative control: after an ordinary successful task, do not automatically invoke Reflect.

Live invocation has not been tested in a live workspace.

## Public edition preparation

The public candidate preserves upstream attribution and existing notices. The icon is newly drawn using simple geometry; it is not the installed or upstream icon. Optional UI metadata has been normalised. These changes do not imply upstream endorsement or licence clearance for new contributions.
