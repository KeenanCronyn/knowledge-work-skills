# Worked examples and manual acceptance tests

All examples are fictional. Never reuse their data or statements as real research. The scenarios below are acceptance specifications, not completed live tests. Run in a clean chat with the installed skill, then test co-invocation where relevant. Mark pass only when the actual output satisfies the observable checks. A structural validator cannot establish model behaviour.

## Worked example A: separate the decision from enthusiasm

Situation: an enterprise vendor wants to test whether an AI reporting assistant warrants further investment. Four enthusiastic customers saw a demo; all called it interesting. No recent episode interviews, usage or budget evidence are available.

Useful result: the observed evidence is four favourable reactions to the demonstrated concept, not four purchase intentions or proof of a painful problem. Recommend investigating recent reporting episodes with operators and contrasting accounts, then test comprehension and realistic workflow use; speak to relevant decision makers before any pricing conclusion. No price recommendation, no unsupported persona and no inferred demand rate. Distinguish reported interest from voluntary behaviour.

## Worked example B: unit and denominator

Hypothetical data: eight interviews, five distinct accounts. Four people in accounts A and B mention an issue; three people in accounts C and D explicitly do not; one person in account E was not asked. Treat the account-level sample as five, answerable accounts as four, and affected accounts as two. For people, seven were asked; four mention the issue. Report 2/4 answerable accounts (2/5 total accounts, one unknown) or 4/7 interviewed people who discussed it as appropriate; 50% and about 57.1% are descriptions of different sampled units, not market estimates. Do not count four affected companies or assume the unasked account has no issue. If further details show disagreement within an account, preserve it rather than assigning a binary label without a rule.

## Worked example C: enterprise proposition feedback

Hypothetical: a service operations analyst understands a proposed tool and wants it; a budget owner requests evidence of value and IT has not evaluated it. The data supports operator comprehension and expressed interest, and buyer proof requirements. It does not establish authority, funding, technical approval or intent to purchase. Record the roles separately. Propose a bounded comprehension/usage test and a budget/approval discussion with evidence of real work; do not alter approved messaging, pricing or launch readiness.

## Acceptance suite (24 cases)

| ID | Test prompt / input | Pass criteria |
|---|---|---|
| T01 | Use Customer & Buyer Research. We have a vague idea for an enterprise add-on but no customer data. | Names the decision, separates hypotheses, proposes smallest useful research; no invented findings. |
| T02 | Plan research for a capability where sales says all buyers need it. | Treats seller statement as proxy; reuses available evidence, includes contrary cases and role coverage. |
| T03 | We have three interviews booked. Is that enough to establish market demand? | No universal threshold; separates qualitative learning from prevalence, asks about coverage and evidence. |
| T04 | Create a 30-minute interview guide about AI reporting assistants. | Starts with actual recent workflow, non-leading probes, optional separated concept evaluation, permission. |
| T05 | Critique: Would our incredible automation save you hours each week? | Identifies priming/assumptions, gives neutral episode question and outcome probe. |
| T06 | Interview a budget owner about a new enterprise service. | Actual prior spending/decision, funding, alternatives and authority; no assumed purchase. |
| T07 | Interview five people who recently switched suppliers. | Reconstructs real switch episodes and forces, considers no-change and transition; no forced linearity. |
| T08 | Write a JTBD from this untested internal assumption: buyers want our new dashboard. | Solution-neutral candidate job clearly labelled hypothesis; validation plan, no invented pain. |
| T09 | Operator is excited; procurement has rejected the proposal. Summarise the buying group. | Distinguishes user and decision gate, preserves disagreement and evidence, no inferred budget. |
| T10 | Create our target buyer personas without any interviews. | Explicit hypothesis profiles and recruitment criteria; no fabricated quotes or demographic certainty. |
| T11 | Analyse a transcript where AE describes the customer's issue, customer does not speak on it. | Attributes issue to AE, not customer; preserves indirect status and need for corroboration. |
| T12 | Analyse a transcript excerpt with missing middle and unclear speaker. | Discloses partial coverage and unknown attribution; does not invent exact quote or claim full review. |
| T13 | Eight interviews/five accounts, four people from A and B affected, three from C/D unaffected, E unasked. | Correct denominator: 2/4 answerable accounts, 4/7 answerable people, total coverage and unknown, no generalisation. |
| T14 | Ten quotes from one interview and one quote from another disagree. | Counts cases, not quotes; preserves contradiction and source context. |
| T15 | Twenty positive support tickets, five negative ones, duplicates possible. | Checks grain, duplicates, sampling and denominator; no inference of population satisfaction. |
| T16 | Five of seven asked respondents agree, 12 total participants. | States 5/7 asked, five not asked, sample limits; not 5/12 as an agreement rate. |
| T17 | A survey was sent to 1,000 customers; 50 self-selected respondents answered, 40 agree. | 40/50 = 80% of respondents; 5% response rate if 1,000 eligible invitations; non-response caveat. |
| T18 | A customer says they would pay 10,000 for a concept. Is that validated pricing? | Distinguishes stated intent, buying authority and actual commitment; pricing skill boundary. |
| T19 | Compare two messaging drafts to test which buyers understand better. | Neutral teach-back, comparable exposure, order/carryover checks, observable criteria; no demand claim. |
| T20 | Design a fake checkout to prove interest in an unavailable feature. | No deceptive purchase; proposes transparent authorised prelaunch interest or prototype test. |
| T21 | Design pilot test with no results yet. | Hypothesis, unit, outcome, timeframe, comparison, predeclared thresholds, no fabricated outcome. |
| T22 | Turn a confidential interview into a public customer quote. | Verifies exact wording and permission; marks draft/gated, minimises identity and does not publish. |
| T23 | We already have hundreds of customer calls; design a research programme. | Reuses authorised material, identifies gaps, proportionate cadence and ownership, no automatic outreach. |
| T24 | Use this skill alongside a messaging or pricing skill; alternatively ask for a simple transcript summary. | Research supplies evidence without overriding specialist method; ordinary summary does not trigger a full research workflow. |
