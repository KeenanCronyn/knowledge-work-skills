# Adoption and measurement

## Start with a behaviour and business outcome

Define a measurable outcome chain suited to the motion: eligible audience -> reached/aware -> qualified interest -> access/provisioning or purchase -> first meaningful use -> repeated/retained usage -> realised customer value -> commercial outcome (if relevant). Not every step applies, and sales-led, customer adoption and migration may have different paths. Specify the actual conversion event and denominator. Don't equate announcement reach, registration, provisioned access, active use, repeat use, customer value and revenue.

| Objective | Possible primary outcome | Diagnostic signals / guardrails |
|---|---|---|
| New-logo pipeline | Qualified opportunities in target segment | Discovery/demo progression, sourced vs influenced definitions; pipeline quality |
| Installed-base expansion | Approved paid add-ons or expansion revenue | Eligible accounts, attach rate, procurement blockers; discount/margin guardrails |
| Adoption | Eligible accounts/users completing meaningful workflow | Provisioning and activation, time to value, repeat use; errors/support burden |
| Migration | Successful transitioned cohort by deadline | Customer acknowledgements, training, completion, exceptions, service continuity |
| Pilot learning | Evidence on predeclared hypotheses/exit criteria | Task success, feedback, incidents, coverage of key cases; no overgeneralisation |
| Enablement | Verified correct field behaviour | Scenario assessment, appropriate use, handoff quality; not just attendance |
| Partner launch | Qualified joint opportunities or eligible activated accounts | Partner readiness, routed leads, opportunity progression; data-sharing/terms |

## Metric specification

For each material metric give: business question; name and definition (event, population, unit, time window, numerator/denominator, exclusions); data source and owner; baseline period and value; target and basis (or TBD); segment/cohort breakdown; review cadence; guardrail; action if outside threshold. Avoid universal benchmarks. Confirm data is available and lawful/authorised; define fallback if missing. Do not invent actual adoption or revenue, assume telemetry exists, or claim a target is approved. If no reliable baseline, establish it or pilot measurement first, then propose a conditional target or decision rule with assumptions.

Examples:
- Eligible-account reach = unique eligible accounts contacted / eligible accounts in defined cohort. Do not count repeated emails as additional accounts reached.
- Provisioning rate = accounts successfully provisioned / eligible accounts (or / accounts requesting access if explicitly labelled).
- Activation rate = provisioned accounts completing the defined first meaningful action in the specified window / provisioned accounts in that cohort with adequate observation time. Distinguish this from eligible-base activation.
- Paid attach = paying eligible customers / specified eligible or active customer base; state which. Keep units/accounts/users separate. Revenue impact requires agreed pricing and attribution, not implied from feature activity.
- Repeat use = previously activated accounts completing defined repeat-use event in window / previously activated accounts with adequate observation time. Account for maturity and seasonality.

### Worked illustration (invented data)

100 eligible accounts, 80 contacted, 40 provisioned, 24 complete a meaningful workflow within their first 30 days, 12 return in the next 30-day window; assume every account has adequate observation time and that all 40 provisioned accounts are among the 80 contacted accounts. Reach 80/100=80%; provisioning 40/100=40%; activation among provisioned 24/40=60%; activation across eligible base 24/100=24%; repeat use among activated 12/24=50%. The largest numerical loss is not automatically the most important barrier: investigate why 40 of 80 contacted did not provision and why 16 of 40 provisioned did not activate, accounting for overlap/sequence. In real data, only calculate contact-to-provision if the provisioned are known to be among contacted. These figures are not benchmarks.

## Post-launch review and actions

Set a proportionate review cadence anchored to observation windows, sales cycle, rollout risk and data availability. Early review: gate breaches, access problems, service quality, support and awareness/activation friction. Later review: meaningful use, value, repeat adoption, pipeline/expansion and segment performance. Define actions by diagnosis: low reach -> correct audience/channel; low provisioning -> access/eligibility/process; low activation -> onboarding, enablement or product usability; low repeat -> usefulness/workflow fit, support or missing capabilities; high support/errors -> investigate and contain rather than scale promotion. Use qualitative evidence and quantitative breakdowns together. Separate observations, interpretation, competing hypotheses and proposed action. Do not overclaim cause from temporal changes or cherry-picked examples. Use baselines, appropriate comparison cohorts or experiments where feasible, and state attribution limits (e.g. influenced vs sourced pipeline, concurrent campaigns, selection bias).

For pilot/rollout decisions, compare against predeclared gate criteria and safety/quality guardrails; recommend continue, correct, expand conditionally, hold or stop, with authority and evidence. Record learnings and next review. Don't retrospectively change targets to declare success. Feed real signals to Product, Operations, Sales, CS and Marketing owners; don't execute customer outreach or system changes unasked.

Quality check: Does the metric connect to behaviour and objective, with exact denominator and time window? Is data collection and ownership feasible? Does the review lead to a decision rather than another report? Are numbers labelled and causal claims qualified?
