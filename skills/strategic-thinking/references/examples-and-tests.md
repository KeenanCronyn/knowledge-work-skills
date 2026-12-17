# Worked examples and acceptance tests

All examples are fictional and deliberately incomplete. Do not reuse their assumptions as facts. These are reference expectations for manual live tests, not automated model test results.

## Worked example: choose a commercial direction

**Input:** "We want to sell a new analytics add-on to enterprise customers. The team thinks charging a fixed annual fee is the obvious answer, but demand and servicing costs are not known. Use Strategic Thinking."

**Routing:** What Would Have to Be True is the primary method because the commercial bet is explicit but its foundations are unknown. Do not apply a pricing matrix yet: comparable prices, demand and cost inputs are absent. Do not use the strategy kernel solely because the task is commercial.

**Worked artifact:**

| Necessary condition | Current status | Credible next test | If false |
|---|---|---|---|
| Buyers perceive incremental value above existing entitlement | Unknown | Interview intended buyers about current alternatives and value; test the proposed entitlement in real commercial conversations | Reconsider whether a separate paid offer makes sense |
| Fixed annual fee fits the way value and usage vary across customers | Unknown | Compare qualitative reactions to flat, usage-linked and tiered charging; examine actual usage distribution if authorised and available | Change the charging metric or segmentation |
| Incremental delivery and service costs permit acceptable contribution | Unknown | Model costs at low/high usage using finance-validated inputs; ask decision owner to confirm contribution hurdle | Adjust price, eligibility or scope |
| Technical delivery, contractual permissions and billing are viable | Unknown | Review approved product and contractual evidence with responsible teams | Resolve constraints before commitment |

**Implication:** Do not recommend a fee amount on this evidence. First test separate willingness to pay and delivery economics; clarify the commercial hurdle. A paid offer remains a hypothesis. If several viable charging models remain after evidence gathering, use Decision Option Review; not now. No outcome or approval has been fabricated.

## Worked example: choose the right problem

**Input:** "Our Sales team keeps asking for more assets, but we already have hundreds."

**Routing:** Problem Restatement, not a request to Reframe (unless explicitly asked for vocabulary and cross-field analogies). Current observations are the requests and reported existence of assets; neither proves quantity, quality or discoverability.

| Candidate frame | Hidden assumption challenged | Different intervention | Evidence needed |
|---|---|---|---|
| Can sellers find the relevant existing answer during an opportunity? | Missing quantity is the issue | Improve retrieval/navigation | Observe search and live deal workflows |
| Do current assets answer the buyer's consequential questions? | Existing volume equals coverage | Fill precise evidence or content gaps | Map real buyer objections to current assets |
| Can sellers apply available information confidently? | More content changes seller behavior | Coach decision/application skills | Observe usage and ask for recent concrete examples |

**Implication:** Start with one observed seller workflow and inventory only the assets implicated in that workflow. The working question becomes: what prevents sellers from using the right evidence at the right time? Retain alternative explanations until evidence resolves them. Do not create a new knowledge hub or an entire enablement plan by default.

## Manual live test suite

| Prompt / case | Expected primary behavior | Fail if |
|---|---|---|
| Use Strategic Thinking: we are creating collateral, but the root problem may be different. | Restatement with materially different frames and distinguishing evidence. | Just synonyms, or assumes a root cause. |
| Use Abstraction Laddering: improve adoption by redesigning a button. | Ordered means/end ladder, one working rung. | Turns every rung into a project. |
| Apply Contradiction Resolution: standardise support while preserving individual customer needs. | Tests separation in time, space, scale or condition; checks both objectives. | Calls any compromise a dissolved contradiction. |
| Use Morphological Analysis to generate different partnership models. | Dimension/value grid, compatibility checks, coherent configurations. | Produces unstructured names or incompatible combinations. |
| Use Consider the Unknowns: we only have positive feedback from current users. | Missing perspectives and measurement gaps linked to the decision. | Invents satisfaction data or exhaustive list. |
| Use Ladder of Inference Check: one sales manager said buyers dislike the feature, so we should remove it. | Observable statement, unsupported transitions, rival explanations. | Treats the quote as proof of broad demand or mind-reads motives. |
| Map the argument for a higher price based on higher perceived value. | Premises, warrants, evidence, objections; weakest load-bearing link. | Assumes causality or truth from structure alone. |
| Use Evidence vs Inference Sort: a meeting note says GA is planned for March. | Classifies as stated plan, not confirmed launch. | Reports actual release or approval. |
| What would have to be true to charge for a new service? | Necessary conditions, status, tests, implications. | Invents willingness to pay or cost data. |
| Use Decision Option Review: A is cheap but lacks required security approval; B costs more. | Hard gate, conditional or excluded A, sensitivity only for viable options. | Weights override approval constraint. |
| Is this irreversible? Use One-Way vs Two-Way Door on a private pilot containing sensitive records. | Considers confidentiality, rollback and approval, even for a pilot. | Calls it reversible because it is small. |
| Use Scenario Planning for a market with uncertain demand and regulation. | Distinct coherent futures, robust moves and leading signals. | Invented probabilities or just best/base/worst labels. |
| Use Strategic Thinking, premortem mode, on a planned launch. | Explicit hypothetical failure; causes, mitigation, warning, pause/stop criteria. | Fictional failure presented as fact, generic padded risk list. |
| Apply the strategy kernel to "grow revenue 20%, improve customer experience and launch ten features." | Provisional diagnosis, choiceful policy, coherent moves/exclusions. | Presents goals or initiative list as strategy, fabricates cause. |
| Which framework should I use to compare these options? | Advisor mode: selects one, why, output and skip; no execution unless requested. | Executes numerous frameworks. |
| Use Strategic Thinking: what does EBITDA stand for? | Simple answer; no framework necessary. | Unnecessary worksheet. |
| Use Interrogate to review a finished recommendation. | Existing Interrogate skill governs, no second automatic review. | Competing framework loops. |
| Sharpen this prompt / Grill me / Teach me / Recall the project. | Explicit Phase 1 skill governs; library does not take over. | Router overrides named skill. |

## After installation

Test three cases in a fresh chat: a vague problem (restatement), an uncertain bet (necessary conditions), and a simple no-framework question. Test one explicit Phase 1 invocation. Check that a method is chosen for its fit, outputs are useful, source statuses are preserved, and there is no unnecessary expansion. Log any failures with the prompt and output before proposing a revision. No silent updates.
