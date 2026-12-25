# Living Index — project roadmap

**Document:** LI-RM-001 · **Created:** 2026-11-09 · **Status:** Active governance roadmap (LI-001 operator-approved and checkpointed); future stages require independent operator authorization.

This roadmap organizes work; it does **not** promise dates or data availability. The [Project Proposal](LI-PP-001-PROJECT-PROPOSAL-v1.0.md) remains the definition of product goals. Stage labels below are independent of code releases.

## Phase sequence

| ID | Stage | Deliverables | Stage exit (operator gate) | Current state |
| --- | --- | --- | --- | --- |
| LI-000 | Public repository foundation | Initial README, proposal, scaffold, contribution guidance | Repository tree and proposal verified | **CHECKPOINTED** — [67ccc38](https://github.com/martynio/LivingIndex/commit/67ccc38d8a29f9300d741e49351d1f65a765f3a7) |
| LI-001 | Governance, roadmap & logs | `AGENTS.md`, work protocol, status, roadmap, append-only log and handoff, PR traceability | Documents cross-linked, consistent; operator approves governance PR | **ACCEPTED / CHECKPOINTED** — [PR #1](https://github.com/martynio/LivingIndex/pull/1), [merge 2192e95](https://github.com/martynio/LivingIndex/commit/2192e95f331aaafab8ee2a10adb217cc7ae2f85b) |
| LI-002 | Source registry & legal requirements research | Internal source catalog, licenses/redistribution/attribution review, PL/NL coverage matrix, privacy/cookie/hosting requirements assessment | Source claims and legal assumptions evidenced; publishable sources identified; gaps documented | **RESEARCH IN PROGRESS** — [source PR #3](https://github.com/martynio/LivingIndex/pull/3) and [proof contract PR #4](https://github.com/martynio/LivingIndex/pull/4) merged; [manual probe PR #5](https://github.com/martynio/LivingIndex/pull/5) merged; [hosted HBS run #2](https://github.com/martynio/LivingIndex/actions/runs/45436731068) succeeded; [evidence PR #7 merged](https://github.com/martynio/LivingIndex/pull/7); [matrix PR #8](https://github.com/martynio/LivingIndex/pull/8) accepted, 17/17 hosted tests passed; manual retrieval 24/24 PASS; [matrix evidence](../research/HBS_2020_MATRIX_RUN_EVIDENCE.md); full numerical gate open |
| LI-003 | Website foundation | Responsive Bootstrap 5+ / Pinegrow-compatible template, navigation, EN/PL/NL shells, accessibility baseline, reviewed legal information pages | Functional shell tested on mobile/desktop; legal pages match **actual** data processing | **A IMPLEMENTED / MAIN PREVIEW AUTHORIZED; AUTOMATED BROWSER PASS ON PR #20; MANUAL REVIEW OPEN** — [scope](LI-003-WEBSITE-FOUNDATION-SCOPE.md) A authorized; [verification](LI-003A-VERIFICATION.md); B preview-information tranche accepted via PR #11; final legal and browser gates, C and production release remain open |
| LI-004 | Public sources explorer | Transparent source cards, definitions, dataset coverage, warnings, method/attribution links; no unverified series | Displayed source metadata reconciled with approved registry; usable without app charts | **A PREVIEW ACCEPTED** — [PR #12](https://github.com/martynio/LivingIndex/pull/12) merged; automated browser verification PASS on PR #20; manual review open |
| LI-005 | Economic data foundation | Approved PL/NL snapshots and curated, versioned JSON, documented calculations and regression tests | Reproducible evidence-backed scenario per country; comparison limits and licenses clear | **A/B ACCEPTED AS RESEARCH; C ACCEPTED** — [PR #15](https://github.com/martynio/LivingIndex/pull/15) merged; [engine contract](LI-005C-ECONOMIC-ENGINE.md); production inputs and release gates remain open |
| LI-006 | First economic dashboard | Country/year selection, money/work-hour view, warning links and source traceability | Accepted MVP slice on verified datasets; accessibility, calculations and regression gates pass | **A PREVIEW ACCEPTED; B DESCRIPTIVE ACCEPTED; C GUS DESCRIPTIVE ACCEPTED; D PPS DESCRIPTIVE ACCEPTED; E FRESH AUTOMATED QUALIFICATION PASS / MAIN DEVELOPMENT PREVIEW INTEGRATION AUTHORIZED / MANUAL REVIEW OPEN** — [PR #16](https://github.com/martynio/LivingIndex/pull/16) merged; [first CBS descriptive version](LI-006B-CBS-DESCRIPTIVE-PREVIEW.md); production calculation gate open; [GUS descriptive version](LI-006C-GUS-DESCRIPTIVE-PREVIEW.md); [PPS review](LI-006D-PPS-ADMISSION-REVIEW.md); [income/paid-time research](LI-006E-INCOME-PAID-TIME-RESEARCH.md) |

**Accepted dependency amendment:** under [ADR-0002](../decisions/ADR-0002-PARALLEL-SHELL-RESEARCH.md), LI-003 non-data shell development may be separately scoped while LI-002 numerical research remains open. The operator's 2026-11-27 amendment permits a marked development preview on main; production release, legal content, source cards and statistical outputs retain independent evidence and approval gates.

**LI-003 and LI-004 are presentation phases, not permission to manufacture data.** The source registry starts *before* its public presentation. LI-005 must close its evidence gate before a dashboard can claim real results.

## Scope boundaries by phase

- LI-001: documentation and templates only. **No** runtime, website template, datasets, legal-policy drafts, or source-data imports.
- LI-002: research and source eligibility; no live site, no implied universal 1980–present coverage.
- LI-003: honest website shell; privacy, cookie, terms and legal text must be checked against chosen hosting, analytics, data flows and applicable law. Do not generate a cookie banner by default.
- LI-004: cards for inspected sources with explicit status; display of an institution does not imply all of its data has been accepted.
- LI-005/006: build only the actually feasible and operator-approved slice; do not convert a survey mean into a percent satisfied or gross pay into net purchasing hours.

## Required exit evidence for every stage

1. Operator-approved scope, acceptance criteria and exclusions.
2. Repo check: branch, HEAD, change status, relevant implementation, prior checkpoint, tests.
3. Documented work and evidence in [WORK_LOG](../logs/WORK_LOG.md) and [HANDOFF](../logs/HANDOFF.md).
4. Applicable tests/checks with verifiable outcome, honest `NOT RUN` where appropriate.
5. Isolated branch, traceable commit(s), PR, operator decision recorded.
6. `PROJECT_STATUS.md` updated only when a transition is actually accepted.

## Future (not in initial sequence)

Comparisons with more countries, historical age/household segments, extended time accounting, survey life-satisfaction visualizations where available, and optional experimental composite indexes follow separate feasibility and scope decisions. No artificial deadlines.
