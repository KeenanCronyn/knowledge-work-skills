# Source and refresh notes

Upstream: https://github.com/backnotprop/pstack/tree/main/skills/bro. Bro source originally credited to https://github.com/backnotprop/bro.

Based on the accessible installed skill, not the older adapted package. See LICENSE.txt for the restored upstream notice.

- Replaced assets/icon.svg with original 24px vector icon.
- Removed unsupported upstream disable-model-invocation header and set policy.allow_implicit_invocation=false to preserve intended explicit-only invocation. SKILL.md body and description unchanged. Runtime interpretation not verified.
- 17 December 2026: stated the explicit-only rule in the SKILL.md description, so it no longer depends on OpenAI-specific metadata. SKILL.md body unchanged.
- Restored original upstream MIT license notice from prior package; installed copy had no license file.

## Public edition preparation

The public candidate preserves upstream attribution and existing notices. The icon is newly drawn using simple geometry; it is not the installed or upstream icon. Optional UI metadata has been normalised. These changes do not imply upstream endorsement or licence clearance for new contributions.
