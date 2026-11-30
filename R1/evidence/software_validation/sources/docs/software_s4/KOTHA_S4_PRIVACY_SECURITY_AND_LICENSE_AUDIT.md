# KOTHA S4 — privacy, security and licence audit

## 1. Privacy and data flow

| Item | Evidence (S4, Linux) | Result |
|---|---|---|
| Network requests during load, 11 analyses, downloads and 13 imports | 6 browser profiles, request logs (`evidence/qc/browser/*_record.json`) | only `127.0.0.1:8791`, GET only, 0 POST bytes |
| Third-party resources / CDNs | same; source scan of `webapp/src` | none; no absolute external URL in the app source |
| Browser storage after use | storage probe | localStorage 0, sessionStorage 0, cookies 0, Cache Storage 0 in all profiles |
| Storage APIs in source | `grep` of `webapp/src` | no `indexedDB`, `serviceWorker`, `localStorage`, `sessionStorage`, `document.cookie`, `caches.`, `sendBeacon`, `WebSocket` |
| Workers | `worker.js` (same origin, CSP `worker-src 'self'`) | Pyodide runs in a dedicated worker loaded from the site |
| CSP | `index.html` | `default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; connect-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'`; report preview frame `default-src 'none'` + `no-referrer` |
| Console logs | Playwright console capture | 0 errors; no analysis data logged |
| URLs | request logs | no query strings carrying data (Edge additionally lists internal `edge://fileicon` download-icon entries, not network requests) |
| CLI | code review | offline; reads/writes only named files |
| Static hosting statement | `kotha_pkg/docs/PRIVACY.md` | hosting is described as visitors downloading code/assets; host access logs are outside KOTHA's control |
| Scope | UI, README, PRIVACY | aggregate research data only; patient-level data not supported |

## 2. Security of the S4 repairs

- **TLS** is never disabled. `--fetch-runtime` uses default certificate verification; on failure the message states that verification was not disabled and points to `--runtime-dir`.
- **`--runtime-dir`** accepts only files whose SHA-256 equals the S2 acquisition ledger; others are deleted and the build stops (tested).
- **Console fallback** changes only how unencodable characters are displayed.
- **BOM acceptance** does not relax JSON parsing or validation.
- **Hash checks** were not weakened; tolerances unchanged (numeric 1e-10 in recomputation).
- Threat model unchanged from S3-R: integrity + recomputation detect edited numbers/settings/engine/version/metadata (F0–F9) but cannot authenticate origin; F10 needs an independent original job.

## 3. Private documents, secrets, clinical data

Wheel (22 files) and sdist (35 files) at a6c159acb: no PDF/DOCX, no private full texts, no credentials (pattern scan for `ghp_`, `AKIA`, private-key headers, `api_key=`), no patient-level data. Examples are published aggregate estimates and synthetic data.

## 4. Third-party licences

| Component (redistributed in the web build) | Version | Licence evidence | Status |
|---|---|---|---|
| Pyodide (`pyodide.js`, `pyodide.asm.js/.wasm`, `pyodide-lock.json`) | 0.26.4 | Repository `LICENSE` at tag 0.26.4 = MPL-2.0; 0.26.4 `src/js/package.json` and npm metadata say `Apache-2.0`; upstream commit `00c83747c89271cb67d9de0b1668950f10f50c51` (2025-06-03, PR #5680, "We are MPL licensed not Apache licensed") changed the field to MPL-2.0. All files persisted in `data/raw/software_s4/pyodide_licence_evidence/` with `ACQUISITION_LEDGER_S4.csv` (10 rows, URL, UTC time, bytes, SHA-256) | **Discrepancy explained by upstream maintainers: MPL-2.0.** Residual: the published 0.26.4 artefact metadata still says Apache-2.0. Not a legal opinion; author acceptance required before publication |
| CPython stdlib | 3.12.1 | PSF-2.0 text in `webapp/third_party/` | notice present |
| Emscripten runtime | 3.1.58 | MIT / UIUC-NCSA text | notice present |
| NumPy (Pyodide wheel) | 1.26.4 | BSD-3-Clause; top-level `LICENSE.txt` in the wheel byte-identical to local copy; nested notices present in the unmodified wheel | notice present |
| SciPy (Pyodide wheel) | 1.12.0 | BSD-3-Clause; same check; nested ARPACK/Qhull/pocketfft/uarray notices in wheel | notice present |
| OpenBLAS (Pyodide build) | 0.3.26 | archive contains only `libopenblas.so`, no licence file; BSD-3-Clause text supplied separately in `webapp/third_party/openblas_0.3.26_LICENSE` | notice supplied by KOTHA |
| Everything compiled into `pyodide.asm.wasm` | — | not audited component-by-component | **limitation**; file redistributed unmodified as published by Pyodide |

KOTHA-original code: **MIT proposed, not approved**. MPL-2.0 permits redistribution of unmodified Pyodide files with the licence and source location (both provided in `NOTICES.md`); MPL-2.0 does not impose its terms on separate MIT files.

**Licence verdict:** no unresolved contradiction that blocks a release candidate; publication still requires the author's approval of (a) the MIT licence for KOTHA code, (b) acceptance of the Pyodide upstream-correction evidence, (c) the `pyodide.asm.wasm` per-component limitation.

## 5. Name availability (read-only checks, 2026-11-22T13:03Z; `evidence/names/name_checks.txt`)

| Name | Result |
|---|---|
| PyPI `kotha` (`/pypi/kotha/json`, `/simple/kotha/`) | HTTP 404 (not registered at check time; PyPI may still refuse a name at upload) |
| TestPyPI `kotha` | HTTP 404 |
| GitHub `bougtoir/kotha` | HTTP 404 (does not exist; **not created**) |
| Other GitHub repositories named `kotha` | exist (GitHub search: 3,150 name matches, e.g. `tareq1988/kotha`); unrelated projects, possible name confusion |

No repository, package name or Pages site was created.
