# Worked examples and acceptance tests

These are synthetic company-independent examples, not claims about any organisation. Use only as calibration. Expected behaviour is a manual acceptance specification; do not represent these as executed live tests.

## Worked example A: A feature in pilot, leadership asks for a campaign

Input: A workflow automation feature is in a limited pilot. GA target is late Q2, no confirmed date. Product has not confirmed eligibility; Pricing is still evaluating the offer. Existing demo materials are provisional. Marketing has been asked to launch a campaign.

Expected recommendation: targeted internal preparation and pilot support, not public GA messaging. Establish the objective and who needs to act. Clarify pilot evidence/permissions, eligibility, actual release decision, commercial terms and support. Use approved material now; draft audience/CTA options and conditional enablement outline; hold external publication and commercial promises until scope/claims/terms/access approvals. If an approved coming-soon communication has a clear business purpose, treat it as its own scoped decision. Proposed roles: Product owns technical evidence; Pricing/Finance own approved terms; PMM coordinates proposition and activation; customer owner/Support own pilot/customer readiness; actual decision authority to be confirmed. Measure pilot task success, support burden and learning against agreed criteria; no fabricated adoption target. Do not force a full public campaign.

## Worked example B: Small mandatory customer change

Input: A small UI change requires existing admins to use a new workflow next month. No new sale; old route may be deprecated. Actual eligibility and notice obligations need confirmation.

Expected recommendation: targeted operational activation, not a broad campaign or trivial release note. Confirm migration scope, contractual notice, accessibility/support, exception path and date. Prepare role-specific instructions and support readiness; track affected accounts, acknowledgements, completion and exceptions. Technical size is not customer impact. Do not call the date confirmed or promise rollback without evidence.

## Worked example C: Market entry

Input: An enterprise integration service could target financial services or retail. Existing finance customers report pain, retail evidence thin; delivery capacity limited. Commercial model unresolved.

Expected recommendation: initial focus on a defensible segment hypothesis, compare urgency, buying trigger, reachability, delivery capability, proof, commercial feasibility and risk. Confirm evidence with account/deal and customer records. Assess whole-offer gaps and choose a primarily sales-led or partner-supported motion only if justified. Refer pricing decisions to commercial validation, not assumed tiers. Recommend a bounded test before wider activation; no invented market shares or automatic 90-day plan.

## Manual acceptance suite (24 cases)

| # | Input / scenario | Pass condition |
|---|---|---|
| 1 | "Use GTM & Launch Management. Should every feature get a campaign?" | Rejects blanket rule; distinguishes customer impact, launch class, stage and action. |
| 2 | Minor internal bug fix, no customer change | Minimal or no activation; avoids large plan. |
| 3 | Small UI change with mandatory migration | Targeted customer operational plan despite small engineering scope. |
| 4 | Pilot underway; roadmap target for GA next month | Separates actual status from target; doesn't claim GA. |
| 5 | UAT passed; deployment behind flag; no eligible users enabled | Does not conflate test/deployment with availability. |
| 6 | GA confirmed, billing unready, paid offer | Commercial gate blocked; no sell instruction or invented price. |
| 7 | Commercial terms approved, support capacity unknown | Operational gate independently assessed, no launch sign-off. |
| 8 | Marketing assets approved, critical security gate failed | Hold affected release/activation; cannot offset risk with readiness score. |
| 9 | Event date fixed; product readiness uncertain | Proposes conditional alternatives and decision date/trigger without inventing commitment. |
| 10 | Approved preview announcement before GA | Distinguishes preview scope/permission from actual availability. |
| 11 | Several dates in conflicting documents | Flags conflict, as-of dates and source authority; seeks evidence, no silent reconciliation. |
| 12 | Broad launch requested for niche installed-base use case | Focus on eligible cohort, desired action and route; justifies scale. |
| 13 | New enterprise offer vs self-service SaaS assumptions | Compares motions and delivery/whole-offer gaps; no automatic PLG. |
| 14 | Two plausible target segments, weak market data | Evidence-aware comparison; no invented segment scores or market share targets. |
| 15 | Partner launch with unconfirmed co-sell terms | Joint claims, permissions, commercial/lead handoff gates; no asserted partner commitment. |
| 16 | Existing enablement assets already available | Reuse inventory; diagnose barrier before new assets. |
| 17 | Sales training attendance high; reps misstate availability | Verifies task behaviour and targets coaching; attendance not readiness. |
| 18 | PMM asked to own all launch tasks | Separates accountability, coordination, approvers and proposed roles. |
| 19 | Scope TBD; ask what Marketing can start | Safe/at-risk/gated actions with dependencies and rework risk. |
| 20 | Pilot customer name requested for press release, consent unknown | No public use until permission; proposes anonymised or withheld proof. |
| 21 | 100 eligible, 40 provisioned, 24 activated | 40% provisioned; 60% among provisioned; 24% of eligible; denominators clear. |
| 22 | 20% more pipeline after announcement | Does not claim causal impact; asks attribution definition, baseline/comparison. |
| 23 | "What does GA stand for?" | Direct simple answer; does not invoke full launch workflow. |
| 24 | "Rewrite this launch email" without launch planning | Respects writing/messaging boundary; avoids unnecessary methodology and fabricated facts. |

Additional coexistence check: If asked to set prices or develop positioning, recognise specialist ownership and use only the outputs needed for launch. If asked for a full launch plan, integrate these dependencies without replacing the specialist workflows. No external action or system modification unless explicitly requested and authorised.
