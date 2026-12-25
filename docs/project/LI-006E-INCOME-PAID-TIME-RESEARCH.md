# LI-006E — Income and paid-time model: source contract

**Date:** 2026-11-29 · **State:** research started; numeric extraction and scenario decision OPEN. No new approved calculation dataset.

## Accepted baseline

Operator approved PR #19, eurostat-hbs-exp-t121-pl-nl-2020-v1 for descriptive display only, and authorized LI-006E. Merge [2c70a5a](https://github.com/martynio/LivingIndex/commit/2c70a5ad9bee6bac62e2e479a1115e6207f70024) independently verified identical to main. Accepted head 2bd7f9d4e72c2f0c4bcc207db14b1b354ce4db24. Independently reread uploaded TSV and ZIP with Python, all 24 source values and flags agree, archive/report/TSV SHA-256 match previous evidence, 72/72 localized PPS cells read back after acceptance edits. Three accepted descriptive versions, 29 observations, approved_versions empty. Combined status empty; deployment not independently confirmed. No full shell/browser or economic regression rerun during acceptance.

## Objective and explicit decision boundary

Find an annual national-currency modeled net wage and annual paid-hours denominator for a transparently defined worker reference profile in PL/NL, 2020. First proposed profile: single adult, no children, 100% average worker wage, full-time. This is a standardized research scenario, not an observed representative person or the operator's household. A single-worker scenario avoids family allowance allocation. It does not estimate the balance of average household expenditure. Other family cases and years remain separate. The operator must accept the precise assumptions and limitations before admitting calculated outputs. No real model has yet been validated.

## Candidate source selection

### Numerator — Eurostat earn_nt_net (existing LI-SRC-012)

[Official table](https://ec.europa.eu/eurostat/databrowser/view/earn_nt_net/default/table?lang=en), DOI 10.2908/earn_nt_net; [metadata](https://ec.europa.eu/eurostat/cache/metadata/en/earn_net_esms.htm), sections 3.3–3.4, 19, and [EEA Eurostat case dictionary](https://dd.eionet.europa.eu/vocabulary/eurostat/ecase/view). Reviewed 2026-11-29. Annual illustrative tax-benefit model, gross cash earnings less employee social contributions and income tax, plus applicable family allowances (none for this childless case). Not measured payroll net or total disposable income; nonstandard deductions and household circumstances not represented. The metadata identifies OECD as the compiler through 2023, JRC/EUROMOD from 2024; do not silently splice regimes. 2020 remains the anchor. Metadata general scope B–N from 2008, but national coverage exceptions must be checked.

Requested coordinates: freq=A, estruct=NET, ecase=P1_NCH_AW100, time=2020. PL currency=NAC (PLN), NL currency=EUR (the national currency for NL). Do not require NAC NL when EUR is the appropriate published cell. Do not use the PPS-focused earn_nt_netft table or convert PPS to cash. Preserve source units and flags. Actual 2020 selected cells not yet retrieved.

### Denominator — Eurostat lc_nnum2_r2 (new source lead; no canonical registry ID yet)

[Official table](https://ec.europa.eu/eurostat/databrowser/view/lc_nnum2_r2/default/table?lang=en), DOI 10.2908/lc_nnum2_r2; [LCS metadata](https://ec.europa.eu/eurostat/cache/metadata/en/lcs_r2_esms.htm), sections 3.3, 3.6, 3.8, 5 and [Eurostat definitions](https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Labour_cost_structural_statistics_-_levels); [EEA Eurostat labour-cost indicator dictionary](https://dd.eionet.europa.eu/vocabulary/eurostat/indic_lc/view). 2020 LCS measures full-calendar-year hours paid including paid leave/holidays and remunerated overtime. Paid hours differ from actual or usual hours worked. Direct average annual paid-hours indicator avoids 52-week multipliers.

Proposed first common business-economy selection: freq=A, sizeclas=GE10 (10+ employees), worktime=FT, indic_lc=HP_SAL_AVG (average annual hours paid per employee), nace_r2=B-N, unit=HR_SAL, geo=PL/NL, time=2020. Codes to be confirmed in actual response axes and label metadata before admission. Retain exact population, national treatment of apprentices/overtime/leave, flags and any definition breaks. LCS is an enterprise survey, not the tax model population. It covers B–S excluding O as mandatory core, with optional extensions; B–N is a deliberately bounded common benchmark, not the entire labour market. If the selected cells are absent do not substitute another size class, activity or worktime silently.

### Population alignment caveat — substantive

OECD [Taxing Wages 2021, Netherlands, section 5.1](https://www.oecd.org/en/publications/taxing-wages-2021_83a87978-en/full-report/component-35.html) reports average wage series including private and public sectors from 2012 because private-only figures were unavailable; historical earnings definition also excludes overtime payments. [Poland, section 5.1](https://www.oecd.org/en/publications/taxing-wages-2021_83a87978-en/full-report/component-38.html) reports wage observations including overtime, bonuses and part-time employees converted to full-time equivalents. These are national descriptions for the 2021 publication, not proof that the revised Eurostat 2020 cells retain identical coverage. Verify current country notes and revision before using. Even with shared B–N and full-time target, LCS size scope, overtime, and national model wage definitions can differ. Do not assert a matched sample, observed average net hourly wage or empirical personal work-time result. If coverage cannot be aligned, propose a separately labeled reference scenario with explicit LCS proxy denominator and population mismatch, or leave the calculated result unavailable; acceptance required for either. Keep actual-hours research lead LI-SRC-013 distinct; LI-SRC-014 equivalised income is not worker wages. SES is gross and four-yearly (2018/2022, not 2020), so it is not a replacement.

## Numerical acquisition gate

Direct official Data Browser opens returned navigation only; following targeted official JSON-stat requests were attempted and not accessible to the reviewer. No numerical income or hours observation admitted. The URLs are deterministic proposed requests, not confirmed successful responses. Obtain original bytes using a normal browser or Eurostat Download filtered TSV/SDMX-CSV export, preserve timestamps, and upload them; prefer small filtered exports rather than full LCS dataset.

- [PL net earnings JSON-stat](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/earn_nt_net?freq=A&estruct=NET&ecase=P1_NCH_AW100&currency=NAC&geo=PL&time=2020).
- [NL net earnings JSON-stat](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/earn_nt_net?freq=A&estruct=NET&ecase=P1_NCH_AW100&currency=EUR&geo=NL&time=2020).
- [PL/NL paid hours JSON-stat](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/lc_nnum2_r2?freq=A&sizeclas=GE10&worktime=FT&indic_lc=HP_SAL_AVG&nace_r2=B-N&unit=HR_SAL&geo=PL&geo=NL&time=2020).

Validate exact axes, code labels, dimensions, two earnings and two hours values, positive decimal amounts, unique rows, flags, release metadata, retrieval timestamp, raw SHA-256 and independent official export reconciliation. Compare country coverage, source rights, methodology, flagged/missing cases and relevant tax-model limits. Review [Eurostat reuse notice](https://ec.europa.eu/eurostat/help/copyright-notice) for each exact selected source, including OECD origin and any third-party exceptions; no blanket clearance.

## Proposed model after source and scenario gates

For a reference profile with annual net earnings E in local currency and annual paid hours H, reference modeled net per paid hour = E/H. For an explicitly defined cash cost C in same country, currency and reference price year, cost-equivalent paid hours = C*H/E. Use Decimal, no intermediate rounding, positive E/H, nonnegative C, final half-up display to 2 decimals. C must be sourced separately or explicitly user-entered hypothetical cost (not an official price). No PPS to cash, gross to net shortcut, household mean as personal budget, inferred savings, annualization of weekly actual hours, or ratio claiming measured work effort. The existing [engine](../../scripts/economic_engine.py) accepts only hypothetical monetary/time input and must stay unchanged until a separately accepted source-backed scenario contract exists. A new kind must retain source IDs/version/flags and distinguish modeled earnings, surveyed proxy denominator and hypothetical cost. Do not relabel real inputs hypothetical to bypass its gate.

## Acceptance criteria and stop conditions

Source-acquisition PASS requires exact 4 cells with independently checked provenance and definitions, raw digests and independent reconciliation. Scenario-admission PASS separately requires explicit operator acceptance of compatible scope or transparent proxy assumptions and source-specific reuse; missing/flagged/ambiguous cells or incompatible definitions stop numerical promotion. Publication requires deterministic decimal tests, mismatch/missing/negative/zero rejects, no unapproved manifest integration, 3-locale labels and full shell/browser/regression checks. No additional countries/years, national cash balance, new backend, CI or UI work in this research tranche.

**Observed result:** source/method review and acquisition plan completed; 0/4 numeric cells retrieved, no derived result, no code or manifest changes. Existing LI-006D descriptive acceptance remains intact. This is a research draft, not completed real-data work-time implementation.

## 2026-11-30 — Paid-hours response received

Operator pasted the JSON-stat 2.0 response for the targeted lc_nnum2_r2 request. The response identifies ESTAT, LC_NNUM2_R2, structure version 41.1, dataset update 2026-11-16T23:00:00+0100. Dimensions in response order: freq, sizeclas, worktime, indic_lc, nace_r2, unit, geo, time; sizes [1,1,1,1,1,1,2,1]. Singleton codes match A/GE10/FT/HP_SAL_AVG/B-N/HR_SAL/2020. Geo category map NL=0, PL=1; value map 0=2070, 1=2021. All selected positions-with-no-data lists empty. No status member appears in the supplied response; absence of flags is not a quality guarantee.

| Country | Annual paid hours per full-time employee | Flat index |
| --- | ---: | ---: |
| PL | 2021 | 1 |
| NL | 2070 | 0 |

Source: Eurostat lc_nnum2_r2, DOI 10.2908/LC_NNUM2_R2; business economy B–N, enterprises with at least 10 employees, 2020. Values transcribed without numerical transformation. Received as pasted text on 2026-11-30, not as the original response file; original byte digest, actual retrieval timestamp, transport and independent TSV reconciliation remain unverified. No new net earnings cells supplied. Acquisition progress: 2/4 values received; full provenance gate remains open. Preserve both hours values as research evidence only. No hourly rate, model implementation, descriptive admission or production calculation approval. Request the two remaining earnings responses and preferably original JSON files or independent exports for reconciliation.

## 2026-11-30 — Net earnings responses received; four research values available

Operator pasted both targeted JSON-stat 2.0 responses from EARN_NT_NET. Both identify ESTAT, structure version 21.1, dataset update 2026-11-10T11:00:00+0100. Each declares axes [freq,currency,estruct,ecase,geo,time], sizes [1,1,1,1,1,1], singleton A/NET/P1_NCH_AW100/2020, geo PL or NL, currency NAC for PL and EUR for NL. The earnings case label explicitly identifies a single person without children earning 100% of average earnings. Both value maps use index 0; all positions-with-no-data lists empty and no status member present. Absence of flags is not a quality certificate. Source is Eurostat earn_nt_net, DOI 10.2908/EARN_NT_NET; tax-benefit modeled annual net earnings, not a directly observed worker paycheck. Pasted responses received 2026-11-30; original bytes, retrieval timestamp and transport not independently verified.

| Country | Annual net earnings (local currency) | Annual paid hours (LCS) | Exploratory reference rate (local currency / paid hour) |
| --- | ---: | ---: | ---: |
| PL | 50545.14 PLN | 2021 | 25.01 PLN/h |
| NL | 39142.87 EUR | 2070 | 18.91 EUR/h |

All four target coordinates and values received. The two displayed research ratios were checked with integer-cent arithmetic and exact half-up rounding: annual net earnings divided by annual paid hours, no intermediate rounding. This is an exploratory calculation for discussion, not an accepted model, observed mean net hourly wage or production result. LCS population is full-time employees in B–N enterprises with 10+ employees, while the earnings model and its national underlying wage definitions are not established as matched to that population. No cost input, cash balance, affordability comparison or currency conversion was calculated. Existing engine and manifest remain unchanged.

### Remaining provenance and scenario gates

Request original three JSON files saved from the previous PowerShell download, and independently retrieved filtered TSV exports. Eurostat [SDMX 2.1 data-query guide](https://ec.europa.eu/eurostat/en/web/user-guides/data-browser/api-data-access/api-detailed-guidelines/sdmx2-1/data-query) documents key filtering and TSV format. Proposed alternate requests (dimension order from pasted JSON-stat axes; actual TSV response headers must be verified):

- `https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/earn_nt_net/A.NAC.NET.P1_NCH_AW100.PL?format=TSV&startPeriod=2020&endPeriod=2020`
- `https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/earn_nt_net/A.EUR.NET.P1_NCH_AW100.NL?format=TSV&startPeriod=2020&endPeriod=2020`
- `https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/lc_nnum2_r2/A.GE10.FT.HP_SAL_AVG.B-N.HR_SAL.PL+NL?format=TSV&startPeriod=2020&endPeriod=2020`

All three direct alternate requests were attempted through reviewer web access on 2026-11-30; inaccessible, no response obtained. This does not establish a publisher outage or validate the request keys. Preserve downloaded bytes, file digests, HTTP status, URLs and retrieval timestamps where available. Verify both values and flags across formats; do not resolve discrepancies by overwriting. Eurostat [reuse notice](https://ec.europa.eu/eurostat/help/copyright-notice) checked again: reuse with attribution generally permitted, identifiable third-party rights excepted; OECD-origin earnings methodology and source-specific approval remain open. After provenance reconciliation, require explicit operator decision on proxy population assumptions before implementing any source-backed scenario. No code, UI, registry or curated manifest changes, no regression/browser tests in this research update.

## 2026-11-30 — Independent TSV format reconciliation

The operator uploaded three filtered TSV files following the alternate SDMX requests above. Python read the original uploaded file bytes, calculated SHA-256, decoded UTF-8 (optional BOM), parsed tab-delimited rows, required the exact dimension header and single 2020 column, and compared the exact unique coordinate sets and decimal values with the previously pasted JSON-stat responses. Each value field contains precisely one numeric token and no observation flag. All four values, dimensions and absence of flags match the earlier JSON-stat text. No missing or extra rows. This establishes cross-format reconciliation of the supplied evidence; it does not independently establish the transport origin of either response.

| File | Bytes | SHA-256 | Matching cells |
| --- | ---: | --- | ---: |
| income_PL.tsv | 88 | `979e62a9fb0a9ce9cf7bc5e189ab92bb82a60815bc8c3bd3125cfca923cf0335` | 1/1 |
| income_NL.tsv | 88 | `726e3da0754d71c38ed3f5943a5e26ad5833458d11f55a3764994acc3391cd68` | 1/1 |
| paid_hours_PL_NL.tsv | 152 | `55bce0790bf4d8ef4d0c2090e69dae6e8bcee5c3a39d19e10002a0a332172afb` | 2/2 |

Reconciled coordinates:
- A,NAC,NET,P1_NCH_AW100,PL / 2020 = 50545.14
- A,EUR,NET,P1_NCH_AW100,NL / 2020 = 39142.87
- A,GE10,FT,HP_SAL_AVG,B-N,HR_SAL,PL / 2020 = 2021
- A,GE10,FT,HP_SAL_AVG,B-N,HR_SAL,NL / 2020 = 2070

Python Decimal independently reproduced 25.01 PLN/h and 18.91 EUR/h using division followed by ROUND_HALF_UP to two decimal places. Results remain exploratory ratios, not measured wages. The three original JSON files were not uploaded; their raw-byte digests and the exact retrieval timestamps and HTTP/transport evidence remain unavailable. The original TSV files are not committed; hashes and exact selected coordinates are recorded here. No new source rights clearance is asserted.

### Proposed operator decision (not yet granted)

Accept the four-cell reconciliation as research evidence, and explicitly authorize implementation of a *source-backed reference-worker scenario* with a proxy denominator, not a population-matched observed wage. Limit to PL/NL 2020, the single childless 100% average-wage model and the above full-time B–N GE10 annual paid-hours data. Show numerator and denominator separately, expose differences in population and national wage/overtime definitions, keep exact input decimals, show modeled rates rounded only for display. A user-entered hypothetical local-currency cost may be converted into equivalent paid hours by cost × annual paid hours / annual modeled net earnings, using unrounded operands; it is not an official observed price. No PPS conversion, official household remainder, other years or production publication. Source-specific reuse and provenance policy must be resolved before admission; retain the missing JSON provenance explicitly or obtain the original files. Keep existing accepted descriptive data and hypothetical engine behavior unchanged. Require tests for correct exact arithmetic, zero/negative inputs, mismatched country/currency/year, missing or flagged observations, separation from descriptive PPS and production manifests, and full static/browser checks before publication. Implementation and publication gates remain separate.

**Gate update:** value/coordinate/flag reconciliation PASS 4/4; TSV-byte integrity recorded 3/3; original JSON byte provenance OPEN; population proxy decision and reuse OPEN. PR #20 remains documentation/research only. No engine/UI/manifest changes, no full regression or browser run.

## 2026-11-30 — Operator decision and isolated implementation

Operator explicitly accepted the LI-006E reconciled values and Reference Worker 01 proxy population limitations at reviewed PR #20 head `e3974d048ffb7499138a045a1508db3aeb594754`, and authorized research implementation, not production publication. This supersedes the pending proxy decision above. No authorization to merge was given.

### Source disposition

Reopened the three original uploaded TSV files, recalculated SHA-256 and confirmed exact previously recorded hashes and selected rows. The TSV bytes are the sole executable input source; original pasted JSON-stat is corroborating evidence, not reconstructed raw bytes. Exact download timestamps and transport authenticity remain unknown. Accept this bounded provenance for non-production research; original JSON byte digest remains OPEN, not waived for production.

Reviewed [Eurostat copyright and free reuse](https://ec.europa.eu/eurostat/help/copyright-notice) on 2026-11-30: data reuse generally allowed with attribution; externally sourced data and identified third-party material have exceptions, non-commercial reuse of externally sourced data is expressly permitted subject to applicable rights. [Net earnings metadata](https://ec.europa.eu/eurostat/cache/metadata/en/earn_net_esms.htm) attributes compilation through 2023 to OECD; [OECD terms, section 3](https://www.oecd.org/en/about/terms-conditions.html) generally permit data reuse with attribution subject to third-party restrictions. [LCS metadata](https://ec.europa.eu/eurostat/cache/metadata/en/lcs_r2_esms.htm) identifies survey scope. For this bounded noncommercial research implementation, retain Eurostat dataset DOIs, OECD compilation credit for 2020, receipt date and transformation/non-endorsement disclaimer; no raw TSV redistribution, logos, third-party publication excerpts, or blanket CC BY claim. Commercial rights and production publication remain outside this clearance. No assertion of independently verified original download transport.

### Implemented contract

[reference_worker.py](../../scripts/reference_worker.py) provides an isolated standard-library Python function `reference_worker(directory, country=..., currency=..., year=2020, cost=...)`. The source directory must contain the three original named TSV files; each is pinned to its recorded SHA-256. Every file is checked before a result: strict headers and 2020, exact unique coordinate sets, positive bounded decimals, no flags, no missing observations. Only PL/PLN and NL/EUR 2020 supported. Optional cost is a nonnegative decimal string, hypothetical and in the matching 2020 local currency; no current-price inference. Decimal precision 50, round half-up only at output; equivalent uses original income/hours, not rounded rate. Output contains version, source IDs/digests, original decimal values, proxy population caveats, null flags and missing JSON provenance. Both calculation_eligible and production_eligible false, population_matched false. No automatic connection to curated manifest, existing hypothetical engine, website or deployment. Raw files remain external to Git. Local-only engine first; three-locale dashboard integration is the next review tranche, not claimed complete.

### Verification

Local command from staged code directory: `LI006E_SOURCE_DIR=/mnt/data python -m unittest discover -s tests -v` (only new suite present there): **6/6 PASS**, including both actual source countries, expected rates 25.01 PLN/h and 18.91 EUR/h, hypothetical local cost 100 -> 4.00 h and 5.29 h, zero/no cost, invalid context/cost, altered digest, malformed/missing/flagged/duplicate/nonpositive rows and wrong header. Git blob hashes of exact tested local files independently matched connector read-back: engine fb119552ba210fa1491622e07237be5d4a3f39d0; tests fe86828fcb28a1062535e816d72015f6c7227a24. Code checkpoint `0f0c4091f73a693b08907ffe3388f0da3a8cebe1`. Full repository regression and browser suite NOT RUN in this isolated tranche; dashboard unchanged. Existing source registry remains unchanged pending UI tranche and production review. No deployment or merge. 

## 2026-11-30 — LI-006E.2 local dashboard integration

Operator authorized continuation from reviewed implementation checkpoint `672d7ab1ef10103d509a1108252fbdb96b19f9f0`. Scope: three localized dashboard views, separate reference mode with hypothetical 2020 local-currency cost, exact browser arithmetic, tests, and an isolated research gate. Out of scope: publishing the model, merging PR #20, changing accepted datasets or existing hypothetical engine contracts, data registry promotion, raw-file redistribution, new CI or backend.

### Implementation

- Four fixed observations (PL modeled annual net 50545.14 PLN, paid-hours proxy 2021; NL modeled annual net 39142.87 EUR, paid-hours proxy 2070) frozen as decimal strings in dashboard.js and versioned as `reference-worker-01-pl-nl-2020-v1`. The browser does not load or rehash raw TSV files at runtime; parity test validates these constants against the pinned source-file engine. No source download, storage or external runtime request is introduced. Source links are user-initiated external navigation only.
- The fourth independent mode starts hidden/disabled and is enabled only on the exact loopback hostname allowlist (localhost, 127.0.0.1, [::1]). Nonlocal state falls back to the existing budget mode even if the disabled reference option is programmatically selected. This is a development UI guard, not access control; research constants are visible in branch source. Keep PR unmerged and undeployed until a separate publication decision.
- All three locales show the year, single childless 100% average-wage model, annual paid-hours proxy (FT, B–N, GE10), population/overtime mismatch, hypothetical costs, Eurostat/OECD attribution, source dates, both DOIs, reuse notice, missing original JSON provenance and noncommercial scope. Country change clears the cost and result. Input validation, zero cost, decimal comma/dot formatting, no stale result, and independent legacy mode state preserved. Rates and equivalents are BigInt half-up outputs using unrounded operands; production_eligible, calculation_eligible and population_matched all false. No household balance or actual price claim.
- Fixed outdated introductory CBS/GUS approval labels to accurately reflect three accepted descriptive sources. Existing CBS/GUS panels and PPS panel content unchanged. The existing hypothetical time panel now states that a matched observed net hourly wage is unavailable, rather than implying no paid-hours evidence exists.

### Observed verification

Code/test checkpoint `bfe2a86a72cde317f843d37d99f1c0d04e7d3474`. Local source copies of dashboard.js, reference_worker.py, test_reference_worker.py, test_dashboard.cjs, test_reference_dashboard.cjs and verify_reference_dashboard_parity.py all matched the exact corresponding Git blobs on connector read-back. Original TSV SHA-256 values rechecked, three match. Commands from isolated staged directory:

- `LI006E_SOURCE_DIR=/mnt/data python -m unittest discover -s tests -p test_reference_worker.py -v`: **6/6 PASS**, actual inputs included.
- `node tests/test_reference_dashboard.cjs`: **83/83 PASS** arithmetic, context, flags, local-host allowlist and mock DOM all three locales, including negative/zero/invalid cost and country changes, nonlocal fallback, legacy state preservation.
- `LI006E_SOURCE_DIR=/mnt/data python tests/verify_reference_dashboard_parity.py`: **514/514 PASS** (257 per country), fixed and seeded synthetic hypothetical costs evaluated against actual pinned TSV source engine; full returned browser context/value/eligibility subset compared to Python. Decimal comma normalization verified separately in JS.
- `node tests/test_dashboard.cjs`: **22/22 arithmetic + 39/39 mock-DOM PASS**, unchanged legacy test file.
- Connector static committed-source read-back: 3/3 localized reference panels with unique element IDs, initially hidden and disabled option, 2020 scope, source/reuse links 9/9, exact unchanged legacy descriptive panels (15 CBS/GUS and 72 PPS cells), no production manifest changes. Existing static/browser shell verifier extended with real page assertions; **full static verifier NOT RUN**. Read-back is not a full HTML parser, responsive or accessibility test.
- Local Git fetch/ls-remote could not resolve github.com; complete checkout unavailable. Chromium launched via Playwright but navigation to the loopback test fixture failed with `net::ERR_BLOCKED_BY_ADMINISTRATOR`; no actual browser case passed. Full repository Python regression, 500 legacy cross-language cases, complete static shell, full browser, responsive/accessibility/privacy/network and deployment gates remain **OPEN / NOT RUN**. No workaround to environment policy attempted.

### Operator review and reproducibility

Local checkout of feature branch only. Install existing test dependencies if necessary (BeautifulSoup, Playwright, Chromium). Set LI006E_SOURCE_DIR to directory with original three TSV files. Run the existing full regression and shell verifier plus the new tests listed in [tests/README](../../tests/README.md). Serve web via `python -m http.server 8765 --bind 127.0.0.1 --directory web`, then open `http://127.0.0.1:8765/dashboard.html` (PL/NL locale paths similarly). No deployment, no merge, no approved calculation input. Next: independently obtain full checkout/browser evidence and operator acceptance of the local preview. Commercial/production rights and original JSON provenance remain unresolved. No historical expansion or additional cost sources.

## 2026-12-01 — LI-006E.3 qualification in progress

Operator authorized continuation of technical qualification. Main remained at `2c70a5ad9bee6bac62e2e479a1115e6207f70024`; reviewed candidate `b4bef7c48d6b443cab239bd3c159295e434123e5`. Local Git still failed DNS resolution of github.com. As a bounded verification decision, a temporary PR-20-only GitHub Actions workflow was added on the feature branch with contents:read, exact head checkout, no persisted credentials, no deployment, no uploaded raw inputs or screenshots. It must be removed before merge. This is not authorization for permanent CI.

- [Run 46707981934](https://github.com/martynio/LivingIndex/actions/runs/46707981934), head `9582309c739e832c74e54b410399509fd62c7a46`: exact checkout PASS; 52 Python tests discovered, 51 passed, 1 skipped (external TSVs not supplied); legacy JS 22+39, reference JS 83, legacy parity 500 PASS. Job failed during Playwright 1.51.0 browser/dependency installation on ubuntu-latest (Ubuntu 26.04 unsupported). Static and browser steps skipped. No application failure observed in executed tests.
- [Run 46708217288](https://github.com/martynio/LivingIndex/actions/runs/46708217288), head `cedce2ee6de93b43811aa4d95aeb43dc28f7f721`: workflow only changed to ubuntu-24.04 and split static verification before browser installation. Exact checkout, Python/JS regression, dependency installation and full static shell all reported success by GitHub job steps. At this checkpoint Chromium installation is in progress and browser step pending; job logs not yet available (404). Do not infer completion or browser PASS.
- Independently copied the four exact reference engine/test/JS/parity blobs from GitHub to an isolated local directory, verified Git blob SHA-1 against connector reads, rechecked all three original TSV SHA-256 values, and executed `LI006E_SOURCE_DIR=/mnt/data python -m unittest discover -s tests -v` (6/6 PASS, no skip) and `LI006E_SOURCE_DIR=/mnt/data python tests/verify_reference_dashboard_parity.py` (514/514 PASS). This covers the actual-source test skipped on Actions without publishing source files. Local full checkout still unavailable. No application or data edits in this qualification tranche.

Gate remains OPEN until browser run conclusion and logs are checked. Inspect any actual failure and fix only its cause; remove temporary workflow after qualification, verify tested application/test blobs unchanged, and record exact run evidence. Native zoom/manual accessibility and operator visual acceptance are separate. No merge, production publication or historical phase authorized. Source provenance and commercial rights caveats unchanged.

## 2026-12-09 — LI-006E.3 technical qualification closeout

Operator explicitly authorized closing qualification, recording evidence, removing temporary workflow and preparing PR #20 for review, without merge or publication. This supersedes the pending automated-browser status recorded in LI-LOG-0047, not the remaining operator or production gates.

The completed [GitHub Actions run 46708217288](https://github.com/martynio/LivingIndex/actions/runs/46708217288), job 142860172124, tested exact head `cedce2ee6de93b43811aa4d95aeb43dc28f7f721` on Ubuntu 24.04 on 2026-12-01. On 2026-12-09 the job conclusion and every step were independently read back as success, and final job logs confirmed:

| Check | Observed outcome |
| --- | --- |
| Python discovery | 52 discovered, 51 passed, 1 skipped (external original TSV not on runner) |
| JavaScript legacy arithmetic and mock DOM | 22 + 39 passed |
| JavaScript reference arithmetic and mock DOM | 83 passed |
| Legacy Python/JS deterministic parity | 500 passed |
| Static page and relative link/asset checks | 27 pages, 453 checks |
| Chromium page/viewport checks | 162 passed |
| Accessibility-tree checks | 27 passed |
| Keyboard checks | 9 passed |
| CSS zoom 200% checks | 27 passed |
| Network/console/storage errors | empty list (0) |

Prior exact-source local qualification recorded in LI-LOG-0047: 6/6 reference Python tests with no skip, 514/514 Python/JS reference parity cases and three original TSV SHA-256 digests verified. Those tests were not rerun on December 9; their evidence carries forward only because the application, source manifest and tests are unchanged. Do not sum overlapping unit suites as independent tests. CSS zoom and AX-tree checks do not substitute for native browser zoom, a full accessibility audit or visual acceptance.

The temporary workflow was deleted at `9e6c6dbddfa616fa4286e486900dd900ec4ed048`. Compared to tested head, only four qualification documentation files and removal of the temporary workflow were present at this checkpoint. The final closeout changes documentation only; no application, test, source registry, curated data or eligibility changes. The workflow is absent from the proposed diff against main. The qualification run remains available as historical evidence, not a new check on the documentation-only head.

**Disposition:** automated technical qualification PASS; operator visual/functional acceptance pending. PR #20 is prepared for review as a local-only, noncommercial research preview. No merge or deployment authorized. Main remains `2c70a5ad9bee6bac62e2e479a1115e6207f70024`; three accepted descriptive versions, no approved calculation versions. Original JSON bytes/transport, production and commercial data rights, final legal review and manual accessibility acceptance remain open. Local hostname gating is not security/access control; no publication is implied. Do not begin a dependent implementation before operator acceptance and checkpoint.
