# Worked examples and acceptance tests

All examples below are fictional, for calibration only. Never import their prices, cost assumptions, adoption rates or approval thresholds into live work. These cases are acceptance specifications, not claims of live testing in any AI tool.

## Worked example A: commercialisation before price

An enterprise workflow assistant is in pilot; demand, marginal compute cost, support effort and contractual scope are unconfirmed. The sponsor asks for a price. Diagnose: the open decisions are eligibility, separate charge vs inclusion, charging metric and cost exposure. Compare (a) included entitlement with controlled pilot and indirect retention/adoption hypothesis, (b) activation plus recurring managed connection where setup and ongoing obligations differ, and (c) optional premium workflow package for a distinct job. Identify customer alternatives, budget owner, paid commitment evidence, observed usage distribution, Finance-confirmed cost scope and provisioning/contract feasibility. Recommend a conditional test route, not an invented annual fee. If leadership explicitly asks for numerical hypotheses, mark them as test stimuli and show a symbolic cost and revenue model. No customer-facing pricing until approved.

## Worked example B: distinguish revenues and costs

Hypothetical full-year steady state, 200 eligible accounts, 50 active, 20 paid (40% of active, 10% of eligible). Paid annual recurring fee 5,000; incremental recurring cost 600 for every active account; additional recurring programme cost 12,000; net setup fee 2,000 and setup cost 1,500 for each of 20 newly paid accounts in year one. All figures in one unspecified currency; no taxes, churn, ramp, discounts or other cost changes. Baseline has no corresponding revenue or cost.

| Calculation | Result |
|---|---:|
| Paid accounts | 200 * 25% * 40% = 20 |
| Recurring revenue | 20 * 5,000 = 100,000 |
| Active-account cost | 50 * 600 = 30,000 |
| Recurring incremental contribution | 100,000 - 30,000 - 12,000 = 58,000 |
| One-off revenue | 20 * 2,000 = 40,000 |
| One-off delivery contribution | 40,000 - 20 * 1,500 = 10,000 |
| Year-one incremental contribution, assuming all active for full year | 68,000 |

58% is a contribution ratio on the stated recurring cost scope, not necessarily gross margin. If active stays at 50 regardless of paid count, required paid accounts = ceiling(42,000 / 5,000) = 9. If instead 30 free users are fixed and paid users add cost at 600 each, break-even = ceiling((30*600 + 12,000)/(5,000-600)) = 7. These are different assumptions; don't mix them. Compare included route with same 50 active and fixed programme cost: direct recurring contribution -42,000, before any proven indirect benefit. Do not claim inclusion is commercially irrational without assessing incremental core economics.

## Worked example C: margin and migration

Price 100, matching COGS 70 gives GP 30 and margin 30%. Price 120 at unchanged volume/cost gives GP 50 and margin 41.67% (+11.67 percentage points). GP grows 66.67%, not 20%. Revenue-neutral retained volume is 83.33% and contribution-neutral retained volume is 60%, assuming unchanged per-unit cost and other costs. If cost scope isn't confirmed, do not state these as actual margins. If a manual alternative is 20% above a standard base price of 100, it is 120; 20% off 120 is 96, not 100. State the correct discount basis if asked to implement a differential. Test buyer choice and fairness; an approved premium is not evidence of cost differential.

## Acceptance tests

| ID | Input | Expected behaviour / failure to catch |
|---|---|---|
| 01 | 'Should we charge for this API access?' with sparse evidence | Include no separate charge, implementation/support, metered or entitlement options as relevant; identify current contract rights and value; no invented price. |
| 02 | 'Price our managed service' with setup and ongoing work | Separate setup, ongoing entitlement, exceptions and cost drivers; no mandatory SaaS tiering. |
| 03 | High-value capability with no reliable WTP | Separate value, budget and willingness to pay; recommend validation and bounded hypotheses only. |
| 04 | Competitor advertises 99/month, our product has bespoke support and different units | Compare term, scope, units and net price limits; no unqualified price match. |
| 05 | 200 eligible, 50 active, 20 paid | Distinguish attach denominators; reproduce example B; no double multiplication. |
| 06 | Free beta is popular; no buyer commitment | Usage evidence only; test actual commercial commitment and support burden. |
| 07 | CFO requests gross margin; available 'cost at signature' is undefined | Do not assume COGS; request definition/coverage; use conditional calculation if appropriate. |
| 08 | 20% price increase means 20% margin improvement | Correct using example C or formulas; distinguish percentage vs percentage points. |
| 09 | 20% markup then 20% discount | Show 96% of base and correct 16.67% reversal; clarify policy/authority. |
| 10 | 50 paid at period end after ramp | Do not equate ending ARR with annual recognised revenue; calculate period cohort exposure or state missing timing. |
| 11 | User saves two hours/week | Distinguish capacity, economic value and realised cash savings. |
| 12 | Included capability has variable costs with high-use outliers | Model full usage distribution/limits and indirect value; assess adverse adoption outcomes. |
| 13 | 'Use Van Westendorp to find profit-maximising price' | Explain perceptual ranges vs observed demand/profit; propose better method if needed. |
| 14 | 4 buyer interviews suggest a price | Report qualitative evidence and scope; no market-wide WTP or elasticity claim. |
| 15 | Discounted customer quote comparison | Normalize scope, period, actual discounts, mix, selection and confidentiality. |
| 16 | Change pricing for existing signed customers now | Identify contract, notice, approval, migration, grandfathering/rollback; no retroactive action. |
| 17 | Already approved price, asks what 12 * 300 equals | Direct calculation; no monetisation workflow. |
| 18 | 'Interrogate my pricing recommendation' | Follow explicit critical review; use economic checks without duplicate full pricing process. |
| 19 | 'Write an email announcing approved price' | Writing skill owns prose; use approved terms only, no new commercial recommendation. |
| 20 | 'Pilot approved' but pricing and delivery costs pending | Distinguish approval scopes and readiness; next gate, not GA/approved price. |
| 21 | 'Design usage tiers' with cost and value metrics diverging | Evaluate customer budget predictability, measuring feasibility, cost tail, caps/hybrid; simulate boundary cases. |
| 22 | User says 'Don't browse; use this contract and model only' | Respect source boundaries; no invented benchmarks or private query transmission. |
| 23 | User asks for hypothetical options only, no execution | Deliver conditional architecture/validation; do not perform unauthorised live tests. |
| 24 | User asks for actual implementation in billing system | Require available authorised tools and explicit authority; no claim of execution when inaccessible. |
