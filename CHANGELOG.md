# Changelog

## 2026-12-17 — Works in any AI tool

- Bro, Reframe and Sharpen now state in their descriptions that they run only when asked for. That rule previously lived only in OpenAI-specific metadata.
- Made `agents/openai.yaml` optional. It adds a display name and icon in OpenAI tools; other tools can ignore it.
- Removed wording in three reference files that assumed ChatGPT.
- Added build checks for tool-neutral instructions and consistent activation rules.
- Rewrote the installation guide for any tool, including those without a skills feature.

## Public preview

- Added individual downloads and per-skill attribution. Original contributions are available under MIT.
- Live installation tests across hosts remain outstanding.

## 0.1.0-review — 2026-12-09

- Initial private-review candidate: 16 independent knowledge-work skills plus Evidence-Led Product Messaging.
- Preserve existing methodology and provenance records; add a central skill catalogue, acknowledgement and behavioural comparison.
- Normalise host metadata and replace prior icons with distinct newly drawn geometric SVGs.
- Generalise messaging examples and collaboration instructions; remove personalised and company-specific dependencies.
- Add capability-aware fact retrieval to Grilling without changing the decision-tree workflow.
- Add local validation and packaging, release asset checksums, CI and an explicit publication gate.
- Pending: ownership and licence sign-off, full source/NOTICE review as appropriate, runtime installation and activation tests.
