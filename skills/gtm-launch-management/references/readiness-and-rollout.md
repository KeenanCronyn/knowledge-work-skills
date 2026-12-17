# Readiness and rollout

## Four independent readiness dimensions

Treat actual readiness as a set of gates, not a single percentage. Use organisation-specific approval policies and names. The following is a suggested structure, not a substitute for them.

| Dimension | Evidence to request, where relevant | Typical accountable function (confirm) |
|---|---|---|
| Technical/product | Validated capability/scope, production release decision, test outcomes, defects, environments, feature flags, monitoring, recovery | Product/Engineering/release authority |
| Commercial | Approved entitlement, eligibility, orderability, price/contract terms, quoting/billing, incentives and partner terms | Commercial/Pricing/Finance/Legal/RevOps |
| Operational/customer delivery | Implementation/runbook, capacity, training, support, escalation, migration, data and integration prerequisites, service/incident readiness | Service Delivery/CS/Support/Operations |
| Market/communication | Validated proposition, authorised claims, approved disclosure, audience list, channel plan, asset/readiness checks, customer/partner consent | PMM/Marketing/Comms and required approvers |

Security, privacy, compliance and legal requirements can gate several dimensions. Ask the actual authorised owners for evidence; do not infer approval. Review safety/critical service risk as an overriding constraint, not a score offset by marketing readiness.

## Release status versus launch timing

Record each milestone separately: internal acceptance, technical deployment, UAT or validation, pilot start/exit, limited availability, commercial availability, GA decision, first eligible cohort live, communications approval, actual announcement. Use the company's terminology. For each record date (actual or target), status, evidence, decision authority, cohort/scope, dependencies. Technical deployment behind a flag is not customer availability; a passed UAT does not prove go-live; commercial approval is not technical sign-off. An event deadline is not evidence of readiness.

### Gate log (one row per decision, not per task)

| Gate | Required evidence / acceptance criterion | Owner/approver | Current evidence/status (as of) | Blocking? | Decision / next trigger |
|---|---|---|---|---|---|
| Pilot exit | Agreed cohort tests completed; issues assessed; risk accepted by authority | Confirm | Pending / target only | Yes for expansion if required | Review on evidence |

Use statuses: not assessed, evidence missing, in progress, passed (with evidence), failed/blocked, not applicable (reason), waived (authorised, scope recorded). Do not call a gate passed simply because work is planned. For a readiness recommendation use:
- **Prepare:** perform safe, reversible work; no external commitments.
- **Conditional:** define narrow eligible scope and what must be true before next step; proposed only.
- **Hold/no-go:** must-pass evidence absent or failed; identify unblocker and owner.
- **Approved:** only report when the authorised decision is evidenced, with scope and conditions; otherwise say recommended go subject to formal approval.

## Pilot, cohort and progressive rollout design

Define learning goals and eligibility: why these users/accounts, representation, constraints, risks, consent, access and support. Establish success/exit criteria, instrumented metrics, feedback cadence, issue triage, service capacity and decision authority. Do not expose real sensitive/customer data without approval. Identify stop/rollback/containment triggers appropriate to the change; Product/Operations own technical implementation. Decide who gets access next and under what evidence threshold. Use targeted invitation and explicit scope limits. Separate pilot success from proven generalisability; early enthusiasts may not represent the broader base. A pilot is not automatically a marketing opportunity, a reference customer or permission to name them.

For changes affecting existing customers, identify mandatory vs optional migration, business continuity, notice period/contract commitments, alternatives and exemptions, customer segmentation, accessibility/localisation, training, account-level confirmation, support capacity and exception path. Plan a contingency for delayed or unsuccessful rollout; never promise rollback if not feasible/approved.

## Working ahead responsibly

Distinguish tasks safe now (e.g. factual discovery, draft templates, provisional training plan) from at-risk work (e.g. final screenshots while UI may change, collateral based on unapproved scope) and gated actions (e.g. public messaging, live enablement of access, commercial offers). Label dependencies, rework cost and stop point. Use relative milestones and scenarios rather than fictional dates. If date moves, check which audiences, assets, approvals, sessions, systems and customer obligations require update; don't automatically restart completed work.

Quality check: Can each must-pass gate be independently verified? Are dates/scope precise and status truthful? Is there a support and exception path? Can the launch plan move forward without representing unknown readiness as approval?
