# Web interface

**Status: LI-003A development shell — main preview authorized; no production release.**

Static, semantic HTML and locally served CSS, compatible with a conventional Pinegrow/Bootstrap workflow. No build step, third-party service or dataset is required. Local JavaScript enables source filtering and dashboard scenario calculations. The neutral navy/teal palette and text wordmark are provisional.

## Local preview

From the repository root, run:

```sh
python -m http.server 8000 --bind 127.0.0.1 --directory web
```

Open `http://127.0.0.1:8000/` in your browser. For Polish and Dutch, use `/pl/` and `/nl/`. Alternatively open `web/index.html` locally (no server needed for the static navigation). Stop the server with Ctrl+C. Keep local servers bound to loopback. The operator-authorized public preview uses the existing GitHub Pages deployment from main.

## Structure

English pages are at the web root; identical route names exist under `pl/` and `nl/`. Each locale includes index, dashboard, sources, methodology, about, privacy, cookies, terms and data-policy HTML files. Locale links point to the same page in the target language. Shared assets are in `assets/css/`. Edit the static HTML directly in Pinegrow; preserve navigation, landmarks, locale links and draft legal notices across all variants. No new build system.

## Dependency

Bootstrap **5.3.6** CSS is the unmodified distribution from [official release v5.3.6](https://github.com/twbs/bootstrap/tree/v5.3.6). The [MIT license](assets/licenses/bootstrap-5.3.6-MIT.txt) accompanies the CSS. Version selected because exact local and upstream blob hashes matched; no Bootstrap JS is used. Source maps are not required at runtime. Custom design rules: `assets/css/living-index.css`.

See [LI-003A verification](../docs/project/LI-003A-VERIFICATION.md) and [test instructions](../tests/README.md). This shell has no approved legal policy, no analytics and no production data. The noindex directive is not access control. Operator-authorized GitHub Pages development preview is permitted as recorded below; production release is not authorized. Code licensing for the project itself remains a separate decision.

## Preview decision — 2026-11-25

The operator authorized use of the existing, non-promoted GitHub Pages address for review previews of LI-003A. This is permission for a development preview, not acceptance of LI-003A, approval of legal drafts, or authorization to merge to main or issue a production release. GitHub Pages on a public repository remains publicly accessible; noindex is not access control.

The [existing Pages run 45443305037](https://github.com/martynio/LivingIndex/actions/runs/45443305037) build log shows source `.` at main commit `16c611794ca32a0a53fafd205aebab29749ecc43`; deployment log records `https://martynio.github.io/LivingIndex/`. Actual Pages settings cannot be read or modified by the available GitHub connector. No settings, site code, main or deployment changed in this decision record.

Preferred preview: operator selects `feat/li-003a-static-website-shell` and `/(root)` in Settings → Pages → Deploy from a branch. After a successful deployment the expected shell URL is `https://martynio.github.io/LivingIndex/web/`. Verify deployed branch and commit before browser acceptance. All existing draft/noindex markers remain in place. Do not treat the public preview as approved legal content or the release gate as closed.

## Operator amendment — 2026-11-27: main-based development preview

The operator explicitly requested that the development shell be merged into main and visible through GitHub Pages so work can continue. This supersedes the previous branch-only preview restriction for the non-data LI-003A shell. It does not accept unresolved browser tests, approve draft policies, authorize statistical results, or close the production-release gate. Main may host a visibly marked development preview; review branches and logged checkpoints remain the normal workflow. Noindex is not access control.

Observed Pages run [45654489328](https://github.com/martynio/LivingIndex/actions/runs/45654489328) succeeded for the feature branch on 2026-11-25; [46018763155](https://github.com/martynio/LivingIndex/actions/runs/46018763155) was running for the old main checkpoint at the start of this change. The repository root lacked index.html. Add a root entry redirect with a visible fallback link to web/index.html; preserve the 24 original shell pages and local assets unchanged. Expected public preview: https://martynio.github.io/LivingIndex/ (direct route: https://martynio.github.io/LivingIndex/web/). Verify new main deployment and HTTP/rendered behavior separately; the connector cannot modify Pages settings.

The previously observed static checks are retained; browser verification and final LI-003A acceptance remain open. Legal readiness and final release remain separate. No further dependency on a feature-branch Pages configuration.

## Sources Explorer — LI-004A

The Sources route has static localized cards and progressive enhancement via local `assets/js/sources-explorer.js`. No runtime API, tracking or storage. Keep IDs, research scope, units, periods, rights, limitations and publisher links synchronized with the [canonical registry](../docs/research/SOURCE_REGISTRY.csv). See [scope and verification](../docs/project/LI-004A-SOURCES-EXPLORER.md). Do not treat metadata as approved calculation inputs.

## LI-006A dashboard

Open dashboard.html in each locale. Three separate modes: hypothetical national cash budget, PPS research availability, hypothetical worker-hour equivalent. Blank local inputs, no production statistical values, no data transfer or persistence from project code. See [dashboard contract](../docs/project/LI-006A-DASHBOARD-PREVIEW.md). JavaScript and Python parity checks are documented in [tests](../tests/README.md). Browser gate remains open.

## 2026-12-26 — Portal use and main preview integration

The existing main-based GitHub Pages development preview is the intended public entry: [Living Index](https://martynio.github.io/LivingIndex/), [English dashboard](https://martynio.github.io/LivingIndex/web/dashboard.html), [Polish dashboard](https://martynio.github.io/LivingIndex/web/pl/dashboard.html), [Dutch dashboard](https://martynio.github.io/LivingIndex/web/nl/dashboard.html). Public functions remain the hypothetical budget, descriptive PPS and hypothetical work-time modes, with traceable national descriptive values; not an approved production statistical product.

For operator research on the fourth reference-worker mode, run `python -m http.server 8765 --bind 127.0.0.1 --directory web` and open `http://127.0.0.1:8765/pl/dashboard.html` (or English/Dutch counterpart). Its UI is restricted to loopback hostnames and its model is noncommercial research only. This guard is not access control. Fresh verification is recorded under LI-LOG-0049. Deployment and production/source rights remain separate gates.
