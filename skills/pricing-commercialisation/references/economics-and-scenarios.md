# Economics, unit modelling and scenarios

## Model the decision, not a spreadsheet for its own sake

Set currency, time horizon, tax treatment, account/contract/usage grain, starting cohort, baseline and metric definitions. Confirm with Finance where accounting or cost allocation matters. Use consistent annual/monthly conversions. Keep source/assumption/definition beside each input. Model current and incremental cases separately; avoid summing overlapping revenue lines or counting the same customer multiple times. Do not conflate invoicing, recognised revenue, annualised run rate, bookings or cash.

## Core calculations (simplify where appropriate)

Symbols below are per period and currency unless explicitly annual. Use time-varying cohorts for ramps, churn or timing; do not treat year-end customers as full-year customers. Eligible = count of accounts meeting defined eligibility. Adoption/take-up = adopting / eligible. Paid attach can be paid / adopted OR paid / eligible; specify denominator. If p is paid among adopters: paid = eligible * adoption * p; if p is paid among eligible, paid = eligible * p (do not multiply adoption again). Keep active usage separate from entitlement where charges and costs differ.

| Measure | Definition / formula (illustrative structure) |
|---|---|
| Recurring charge per account | Sum recurring flat fees + billable units * applicable net unit rate + valid overages, by period; apply discounts to eligible components only |
| Recurring revenue | Sum net recurring charges over active billable accounts/time; exclude tax/pass-through where required by definition |
| One-off revenue | Sum net activation, setup or project fees triggered in period; separate from recurring |
| Annual recurring run rate | Period-end recurring contracted/running charge annualised under stated ARR convention; not necessarily recognised annual revenue |
| Direct COGS | Finance-approved costs of delivering offering: relevant labour, vendors/cloud, support, third parties etc.; actual scope matters |
| Gross profit | Revenue - approved COGS on matching scope/time |
| Gross margin % | Gross profit / revenue * 100, only where revenue positive; report percentage-point differences for margins |
| Incremental operating contribution | Change in revenue vs baseline - change in relevant variable/step/fixed operating costs vs baseline (scope defined explicitly); not automatically gross profit |
| One-off delivery contribution | One-off net revenue - attributable one-off incremental delivery cost; exclude from recurring measures |
| Cash | Collections minus payments by actual timing, separately if needed; annual billing does not make all revenue recognised on day one |

Map costs by component, driver and recurrence: fixed development, enablement/launch, setup labour, vendor licence and minimum commitments, per-use compute/inference/requests, storage/egress, support, exception work, partner/revenue share, capacity step changes, service credits, billing/payment cost. Distinguish already committed costs, incremental and avoidable costs, allocated overhead, and capacity release. Reconcile totals with Finance. Internal time savings only become cash savings when demonstrably avoidable; show capacity separately. An included offer with incremental cost has negative direct contribution in isolation, not necessarily negative total commercial value. Quantify indirect value only if evidence supports the mechanism. Do not assume a field labelled 'cost' includes all COGS.

## Break-even and target margin

For recurring fee P per paid account and incremental cost C per paid account, contribution per paid account = P - C. If all other recurring incremental costs are F (including cost of free users, where relevant), break-even paid accounts = F/(P-C), round up if whole accounts, provided P>C. If P<=C, adding paid accounts cannot cover F through that fee alone. Costs may vary by usage; if so, model cohorts/distribution and step costs instead of assuming a fixed C. If revenue needed for target gross margin g (fraction) at known matching COGS C, revenue = C/(1-g), for 0<=g<1; only a cost-based viability threshold, not willingness to pay. When costs depend on price/revenue solve explicitly. Avoid universal target margins. Break-even adoption = required paid accounts / eligible (if paid attach measured on eligible); check feasibility and time horizon.

For price changes compare total revenue, retention/volume, concessions, variable costs, fixed cost and transition effects. Under identical units and no mix changes, revenue-neutral retained volume after price increase from P0 to P1 is Q1=Q0*P0/P1; contribution-neutral Q1=Q0*(P0-C0)/(P1-C1), if positive unit contribution and unchanged other costs. These are algebraic thresholds, not forecasts. For discount reversal note a 20% markup then a 20% discount produces 0.96x original price; to reverse 20% markup discount 1-1/1.2 (16.67%).

## Scenario discipline

Use baseline, conservative, central and upside only as warranted. Derive bounds from evidence or explicitly user-approved assumptions. Vary eligible count, adoption/paid conversion, net fee, usage/cost distribution, delivery labour, fixed/step cost, churn, mix and ramp where relevant; link correlated drivers (e.g. higher use changes cost AND potential value, higher price may reduce conversion). Include high-use outlier and existing contract migration if material. Show sensitivity or switching thresholds for decision-driving variables, not arbitrary +/-10% everywhere. Do not call central case 'expected' without a basis. Compare to no-change and other models on like-for-like timing. Add downside and detect negative unit margins. If WTP or cost unavailable, present variable formulas/thresholds rather than a fake estimate.

## Audit checks

- Tie counts, units, time and net prices to input sources. Verify one-off and recurring totals separately. Check a sample account, zero adoption, zero billable usage, min/overage boundaries, discounts and extreme usage. Margin on zero revenue is undefined. Verify calculations with a calculator/spreadsheet/code if available for nontrivial arithmetic, and state what was checked.
- Show revenue minus costs equals GP/contribution for the defined scope. Never report a price rise as an equal margin rise. State what costs are missing and avoid quoting an unsupported gross margin. Compare scenario inputs to plausible eligibility and capacity; label all assumptions and rounding.
- Provide a compact model table, assumptions register and key sensitivities; if the user requests a spreadsheet, use the spreadsheet capability, with auditable formulas. Do not produce a companion file by default.
