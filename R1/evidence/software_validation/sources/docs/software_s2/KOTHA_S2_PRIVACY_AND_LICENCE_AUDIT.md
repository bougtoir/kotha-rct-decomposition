# KOTHA S2 — Privacy, security and licence audit

## Data scope

Supported input: published or appropriately de-identified **aggregate** statistics (ratio estimates with CIs or log-SEs and their provenance). There is no patient-level upload, and no claim is made that patient-level data can be processed.

## Network and storage (browser, measured)

| Check | Result | Evidence |
|---|---|---|
| Hosts contacted during the full smoke flow (load, 4 analyses, CSV, import/export, roundtrip) | 1 (`127.0.0.1:8790`, the static server), 84 requests, all GET of static files | `browser_smoke_chrome.json` → `requests`, `request_hosts` |
| Runtime CDN | none; Pyodide, NumPy, SciPy, OpenBLAS self-hosted under `pyodide/` | same |
| POST / upload requests | none | same |
| Analytics, telemetry, remote error reporting | none in source; none observed | source review; network log |
| Data in URL / query string | none; only the QC hooks `#qc-force-selfcheck-failure` and `#qc-slow-load-1s` use the fragment, which carries no data and is not sent to the server | source review |
| localStorage, sessionStorage, IndexedDB, Cache Storage, cookies after use | all 0 | check `no_persistent_storage` |
| Clearing | "Clear all inputs" button; inputs are not restored on reload | checks `clear_button`, `form_cleared_after_reload` |
| Referrer | `no-referrer` | `index.html` |

The local runner (`kotha` CLI) reads and writes only the files named on the command line and makes no network calls (source review of `kotha/cli.py`; the package has no networking imports). This was not tested with a network monitor.

These measurements support "no data was transmitted in this test environment". They do not yet support a general "no data transmitted" statement for the JBS paper; that needs the S3 audit on the deployed site and other browsers.

## Content Security Policy (as built)

```
default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; worker-src 'self'; connect-src 'self';
style-src 'self' 'sha256-<hash of kotha.report.CSS>'; img-src 'self' data:; frame-src 'self';
object-src 'none'; base-uri 'none'; form-action 'none'
```

No `unsafe-eval` and no `unsafe-inline` scripts. The style hash is computed at build time from the report CSS. No CSP violations and no console errors were recorded.

## Injection defences

- All user strings reach the DOM via `textContent`; the HTML report escapes every value and contains no scripts (its own CSP is `default-src 'none'; style-src 'unsafe-inline'`). Test payloads (`<img onerror>`, `<script>`) were not executed.
- Imported JSON is parsed as data only and verified before display; nothing is evaluated.
- CSV: strict header, comma delimiter, UTF-8 without BOM; cells starting with `=`, `+`, `@`, tab, CR, or a non-numeric `-` are prefixed with `'` on export.
- Analysis IDs are restricted to `[A-Za-z0-9._-]{1,64}`.

## Asset integrity

- `manifest.json` records SHA-256 and size of every distributed file (`KOTHA_S2_WEBAPP_DIST_MANIFEST.json`).
- The worker checks the SHA-256 of `py/kotha-src.zip` against the manifest and checks that the loaded engine matches the frozen R1 engine hash before computing.
- Pyodide runtime files: SHA-256 recorded in `R1/data/raw/software_s2/ACQUISITION_LEDGER_S2.csv`; package files match the hashes in `pyodide-lock.json`.
- Limitation: the manifest is served from the same origin as the files it describes, so it detects corruption and mismatched builds, not a compromised host. Subresource Integrity on `<script>` tags was not added.

## Licence ledger

| Component | Version | Redistributed in | Licence as recorded | Text kept |
|---|---|---|---|---|
| KOTHA original code | 0.1.0 | wheel, sdist, web build | **MIT, proposed, pending author approval** | `kotha_pkg/LICENSE` |
| Frozen engine `kotha_borrow.py` | R1 | same | written in this project; covered by the KOTHA licence once approved | — |
| Pyodide | 0.26.4 | web build | MPL-2.0 per repository LICENSE; npm `package.json` declares Apache-2.0 — **discrepancy open** | `pyodide_0.26.4_LICENSE` |
| CPython stdlib | 3.12.1 | web build | PSF-2.0 | `cpython_3.12.1_LICENSE` |
| Emscripten runtime | 3.1.58 | compiled into `pyodide.asm.*` | MIT / University of Illinois NCSA | `emscripten_3.1.58_LICENSE` |
| NumPy (Pyodide build) | 1.26.4 | web build | BSD-3-Clause + bundled notices | `numpy_1.26.4_LICENSE.txt` |
| SciPy (Pyodide build) | 1.12.0 | web build | BSD-3-Clause + bundled notices | `scipy_1.12.0_LICENSE.txt` |
| OpenBLAS | 0.3.26 | web build | BSD-3-Clause | `openblas_0.3.26_LICENSE` |
| NumPy, SciPy (CPython) | user-installed | not redistributed (dependencies) | BSD-3-Clause | — |
| Playwright, axe-core 4.10.2, R bayesmeta 3.5, RBesT 1.12.0 | — | not redistributed (tests only) | Apache-2.0, MPL-2.0, GPL ≥2, GPL-3 | — |

Licence texts: `R1/webapp/third_party/` (shipped in the web build with `NOTICES.md`) and persistent originals in `R1/data/raw/software_s2/licences/` (URLs, dates and SHA-256 in the acquisition ledger). There are no JavaScript dependencies at runtime.

Open items:
1. Pyodide MPL-2.0 vs Apache-2.0 declaration: both permit redistribution of unmodified files with notices; MPL-2.0 additionally requires that the source of MPL files be available (upstream link in `NOTICES.md`). Needs author or licence-review sign-off.
2. Per-file notices bundled inside the NumPy/SciPy wheels (e.g. ARPACK, Qhull, pocketfft, uarray, compiled libgfortran/OpenBLAS components) were not audited one by one.
3. MIT for KOTHA code is proposed only. Because the engine and package were written in this project and contain no copied third-party source, no conflict was found; author approval is still required.
4. No journal PDFs or abstract texts are in examples or builds; examples contain summary statistics, DOIs and locators only.
