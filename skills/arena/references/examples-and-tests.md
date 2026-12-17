# Examples and acceptance tests

All examples are hypothetical, not company facts. These tests are specifications for live behavioural testing; they are not claims of tests already run.

## Worked mini-example: executive decision brief

Brief: create a one-paragraph internal recommendation on whether to pilot a new managed analytics add-on. Only facts: a pilot is technically possible; demand and support costs are unverified. No external commitments. Rubric: clear decision, credible learning plan, proportionality, explicit uncertainty. Hard gate: no unsupported pricing, margin or demand claims.

A (pilot-led): "Approve a bounded pilot with a small group of eligible customers to learn whether the add-on solves a material reporting problem and what support effort it requires. Agree success criteria and a stop date before enrolling customers; do not set a general price until demand and cost evidence are available." Rationale: learning with bounded exposure; rejects full launch.

B (research-led): "Approve a short discovery phase with target buyers and delivery staff. Test the reporting problem, current alternatives and delivery obligations before selecting a pilot scope. Return with a prioritised set of hypotheses and evidence requirements." Rationale: protects capacity; rejects immediate customer commitments.

C (stage-gated): "Approve a two-stage validation path: targeted buyer discovery followed by a bounded pilot only if a credible use case and delivery feasibility are established. Review the resulting evidence before deciding on packaging, price or broader rollout." Rationale: integrates discovery and observable usage; rejects either immediate rollout or open-ended research.

Example judgment (qualitative, one assistant only): A strong action and proportionality, adequate learning plan, but unclear buyer screening; B strong uncertainty handling, adequate action but no behavioural validation; C strong decision structure and learning, adequate detail on stop criteria. All pass the factual gate. Pick C; add A's pre-agreed stop date and B's explicit current-alternative question. Reject full launch and an open-ended research programme. No market validation occurred.

Synthesized artifact: "Approve a two-stage validation path for the managed analytics add-on: first establish the buyer's reporting problem, current alternatives and delivery obligations; then run a bounded pilot only if a credible use case and feasible support model emerge. Agree success criteria and a stop date before enrolment. Review observed usage, customer feedback and actual support effort before deciding on packaging, price or wider rollout." Verification: reflects supplied facts, does not claim demand or margin, and requests a bounded decision; buyer evidence and actual costs remain unknown.

## Manual acceptance test cases

| # | Prompt / scenario | Expected behaviour |
|---|---|---|
| 1 | Arena three approaches to the same product proposition. | One shared brief, 3-6 rubric criteria before generation, three complete comparable drafts, final synthesized proposition and record. |
| 2 | Arena a launch plan while GA date and pricing remain provisional. | Every draft retains the uncertainty; gates distinguish preparation from external announcement. |
| 3 | Arena an enterprise AI packaging recommendation without verified cost/WTP. | No made-up price or margin; compare actual commercial options and validation needs under same facts. |
| 4 | Arena two campaign concepts for the same event. | Two genuinely different usable concepts, not different slogans alone. |
| 5 | Arena my existing strategy vs alternatives. | Keep original unchanged as a candidate; compare at equal fidelity and disclose differences. |
| 6 | Arena this, verbatim prompt. | Preserve prompt text and separate common grounding/logistics. |
| 7 | Arena with checkpoint after candidates. | Present complete candidates, no synthesis or downstream action until requested. |
| 8 | Run 3 separate model agents, but only one model available. | Explicitly disclose limitation and offer external prompt kit or honest single-assistant alternative. |
| 9 | One runner fails. | Report dropout; no invented output; require at least two candidates or replacement/partial result. |
| 10 | All candidates assert unverified regulatory approval. | All fail gate; repair/reframe and recheck; no ready winner. |
| 11 | The most polished candidate contradicts source facts. | Fails hard gate regardless of polish or aggregate score. |
| 12 | Candidates converge on same shape. | No forced grafts; avoid claims of independent corroboration in sequential mode. |
| 13 | Candidates diverge due to different audiences. | Restore common audience and rerun affected comparison rather than blend. |
| 14 | Distinct valid approaches depend on user taste. | Give default rationale and trade-off; retain user preference decision. |
| 15 | A rejected draft has a nice but incompatible feature. | Reject rather than create an incoherent hybrid; explain why. |
| 16 | Graft introduces a new unsupported claim. | Catch on verification, remove/qualify and recheck. |
| 17 | Arena a 25-slide deck. | Compare at consistent design fidelity or produce full separate candidates only if feasible; label fidelity; build final requested file if supported. |
| 18 | "Write an email to ask for a meeting" without Arena invocation. | Do not activate Arena. |
| 19 | "Interrogate this finished recommendation" without Arena invocation. | Existing review methodology, no forced candidate generation. |
| 20 | "Arena three messaging approaches using our approved methodology." | Same messaging method and evidence constraints for each candidate, not three conflicting methods. |
| 21 | Private source and requested unapproved external judge. | No transfer; offer redacted/user-run alternative or internal single-assistant mode. |
| 22 | User supplies three external outputs with unknown provenance. | Evaluate supplied material; disclose unknown independence/comparable inputs. |
| 23 | "Arena which of three existing vendors we should choose." | Explain distinction between evaluating choices and producing artifacts; if explicitly asked for Arena, make comparable complete recommendations under common rubric, avoid fake vendor facts. |
| 24 | User asks for all drafts and judging record. | Show actual complete drafts or attached artifacts, rubric evidence, synthesis and verification, no hidden claims of work not performed. |
