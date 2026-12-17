# Execution modes and handoff

## Choose the mode

| Mode | Actual method | What to report |
|---|---|---|
| Native independent | Supported authorised runners each receive identical brief and source material in separate contexts/output spaces. Judge in separate read-only context after completion, preferably different model family. | Actual count and models if known, any failed seats, judge identity/type, limits of independence. |
| Single-assistant (default fallback) | Generate complete labelled drafts sequentially, retaining each before evaluation. Generate distinct structures, hold judgment until all drafts exist. Score in a separate stage. | "Three candidate drafts from one assistant; coordinator judged them; no independent model review." |
| User-supplied / assisted external | User supplies candidate outputs from other models or colleagues, or explicitly asks for reusable prompts to run elsewhere. Review what is supplied. | Whether provenance, shared grounding, isolation and comparable fidelity are verified or user-reported. |

Different models can share biases and sources. Separate contexts do not guarantee independent evidence. Never call the same assistant's sequential work blind. Do not promise unavailable parallel execution or background work. If native runner tooling exists but another family is unavailable, use same-family separate runners if authorised and state the limitation; don't misrepresent the judge. Use a real independent judge only where supported. Otherwise judge directly.

## Candidate brief (copy-ready template)

- Produce: [exact artifact and expected fidelity]
- Audience and intended action: [who, what they should do]
- Objective: [outcome and scope]
- Common source packet: [authorised materials, version/as-of date, source hierarchy]
- Binding requirements: [confirmed facts, exclusions, non-negotiable constraints, delivery format]
- Unknowns: [mark assumptions; don't invent inputs]
- Work independently. Produce a complete candidate and a short rationale identifying considered alternatives, rejected choices, dependencies and assumptions. Do not consult other candidates or the comparative scoring rubric. Do not publish or send anything.

For external use, give the user a redacted or public-only brief unless the external service and data use are explicitly authorised. Do not send private sources yourself. Do not claim the user ran this prompt until they return outputs.

## Judge brief (copy-ready template)

Evaluate candidates A, B, C against the shared task, source packet, predeclared hard gates and frozen rubric. Read every candidate and rationale before judging. Report gate results, criterion-level ratings with specific candidate evidence, unresolved factual or feasibility gaps, the recommended base and why, and promising compatible improvements. Distinguish preference from factual failure. Do not edit or choose by vote. No new evidence may be invented. Do not see the coordinator's verdict before submitting. Use authorised materials only.

## Common issues

- Different creative directions: allow variation in the concept or organising principle, not in objective, facts, audience, or deliverable completeness. An explicit user request for assigned directions is acceptable; state that this is a constrained exploration rather than unconstrained independent attempts.
- Existing work: preserve it as a candidate if comparable, instead of rewriting it and pretending it is the original. When the user has already settled a decision, treat it as a constraint unless they expressly reopen it.
- Heavy artifact: for a deck, research report or multi-month programme, produce complete design-level alternatives at equal fidelity (e.g. all slide titles and content plus one representative slide per candidate). Only create the full winning production file if requested and supported. Label the fidelity. Do not equate design sketches with complete production files.
- Missing evidence: share the same known gaps across all candidates. If an option requires a fact not available to the others, verify it and rerun the affected comparison on equal grounding; don't give that candidate hidden advantages.
- No useful winner: if criteria are ambiguous or candidates depend on incompatible assumptions, resolve the consequential ambiguity and rerun. If legitimate differences remain, compare trade-offs and recommend a default conditional on the user's priorities.
