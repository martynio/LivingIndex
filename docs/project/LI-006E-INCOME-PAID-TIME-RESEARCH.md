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
