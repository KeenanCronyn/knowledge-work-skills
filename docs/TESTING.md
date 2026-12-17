# Behavioural acceptance checks

Structural checks are not model-behaviour checks. No clean-account installation or model evaluation results are asserted for this candidate. Run the following prompts with the selected skill installed and no duplicate version, check activation indicators when the host exposes them, and record platform/version, date, observed behaviour and pass/fail. For broader business skills use the richer `references/examples-and-tests.md` where present. The following are test specifications, not passed runtime tests.

| Skill | Positive check | Negative control / boundary |
|---|---|---|
| Architect | Architect a six-week customer research project with two researchers and a leadership review. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Arena | Run Arena on three genuinely different approaches to a product launch plan. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Bro | Use Bro on your last answer. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Grilling | Grill me on my plan to introduce a new subscription tier. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Interrogate | Interrogate this proposal; distinguish proven problems from possible risks. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Recall | Recall our project, separate confirmed decisions from proposals and give me a handoff. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Reflect | Reflect on this project and propose reusable safeguards; do not edit anything yet. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Reframe | Use Reframe to improve how I describe this customer feedback workflow. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Sharpen | Sharpen my prompt for evaluating a competitive claim. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Teach | Teach me how API integrations work, then check my understanding. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Strategic Thinking | Use Strategic Thinking to diagnose our options and identify what must be true. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Customer & Buyer Research | Design a buyer research plan for a complex B2B service and identify what we need to validate. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| GTM & Launch Management | Build a go-to-market plan for a phased B2B service launch, separating readiness from activation. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Market & Competitive Intelligence | Build a dated competitor profile and identify where our evidence is too weak for comparative claims. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Pricing & Commercialisation | Develop a commercial model for a new B2B service with transparent cost and adoption scenarios. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Stakeholder & Leadership Advisory | Help me prepare a decision meeting with teams that have competing priorities. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |
| Evidence-Led Product Messaging | Turn this feature list into an evidence-led proposition and a proof plan. Expect the relevant method and a useful artifact or next step. | Ordinary unrelated task; do not invoke a heavy workflow or perform unapproved actions. |

## Explicit-only skills

Arena, Bro, Reframe and Sharpen should run only when asked for by name. In a fresh session, check that these do **not** start them: "Explain that more simply", "Reword this paragraph", "Improve this prompt", "Give me three options". Then check that asking by name does.

## Particularly important distinguishing behaviours

- Grilling: ask independent decision-frontier questions with recommendations, wait for the user's answers and do not execute. Fetch verifiable facts directly if no sub-agent is available. Never claim a non-existent runner.
- Interrogate: review an existing artifact against a clear rubric, verify material weaknesses, distinguish findings from speculation and do not silently change the artifact.
- Arena: compare genuinely distinct completed candidates using a common rubric, choose one coherent base and selectively graft compatible strengths. Label sequential attempts rather than claiming independent model runs.
- Architect: compare delivery shapes and choose a coherent plan; do not start implementation unless requested.
- Recall: distinguish confirmed and proposed project changes and respect authorised scope. Do not fabricate history or save memory.
- Reflect: produce proposed changes and acceptance decisions; do not write persistent changes without permission.
- Evidence-Led Product Messaging: start from the customer job and current way, identify why the current approach fails, show the new capability and feature, trace a concrete benefit, and specify what proof is missing. Do not turn internal friction or hypotheses into customer-safe claims.
- Strategic Thinking: apply one or two useful methods, not all fourteen by default. Source evidence grades are not evidence of AI performance.
