# KOTHA S3-R — privacy, network and licence audit (Linux)

Scope: the static web build produced from a fresh clone (`webapp/build.py --fetch-runtime`) and served from
`127.0.0.1` with `python -m http.server`. All testing was done in a Linux environment (Ubuntu VM). No deployment was made; nothing
in this document is evidence about a public deployment.

## 1. Data scope
* Aggregate data only (one estimate + CI or SE per source). Patient-level data are not accepted by the schema
  and must not be described as supported.
* The page states that computation runs in the tab, that nothing is sent to a server by the page and that
  nothing is written to browser storage.

## 2. Network evidence (Playwright request log, every request recorded)
Two independent fresh-clone runs: clean2 (pre preview-CSP fix) and clean3 (commit 6b5cd3c, after the fix).
Each browser ran the 11 numerical cases plus 13 result imports (F0–F10, G1, G2).

| Browser (Linux) | Page requests | Hosts | Methods | POST bytes | Query strings from page |
|---|---:|---|---|---:|---|
| Chrome 156 | 16 | 127.0.0.1 only | GET | 0 | none |
| Edge 158 | 16 page + browser-internal `edge://fileicon`, `edge://downloads-hub`, `edge://resources` | 127.0.0.1 only for the page | GET | 0 | only `edge://fileicon/?path=` (download-bubble UI of the browser, not the page) |
| Firefox 159 | 16 | 127.0.0.1 only | GET | 0 | none |
| WebKit 27.2 | 16 | 127.0.0.1 only | GET | 0 | none |
| Pixel 7 emulation (Chromium) | 16 | 127.0.0.1 only | GET | 0 | none |
| iPhone 13 emulation (WebKit) | 16 | 127.0.0.1 only | GET | 0 | none |

The clean3 counts are in `evidence/platform/` (`*_record.json`); clean2 counts are identical except where
noted in `KOTHA_S3R_PLATFORM_MATRIX.csv`.

* No request to a CDN: the worker sets a local `indexURL`; the CDN URL string inside the unmodified
  `pyodide.js` is a fallback default that is never reached when `indexURL` is set (no such request observed).
* Edge's `edge://` entries are browser chrome (the download bubble rendering a file icon for the downloaded
  result); they are not issued by the page and do not leave the machine.

## 3. Storage evidence
After all cases and imports, in every browser: localStorage 0 keys, sessionStorage 0 keys, cookies 0,
Cache Storage 0 caches. IndexedDB was not enumerated (Playwright has no cross-browser API) — **UNTESTED**.
The browser's own HTTP cache and download history are outside the page's control and were not audited.

## 4. Content-Security-Policy
Page CSP: `default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; worker-src 'self'; connect-src 'self';
style-src 'self'; img-src 'self' data:; frame-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'`.

* `connect-src 'self'` and `form-action 'none'` block exfiltration by fetch/XHR/form from the page.
* The report preview iframe is `sandbox=""` (no scripts) with `referrerpolicy=no-referrer`.
* Defect found in this audit (D13): the clean2 run showed the preview stylesheet blocked in all six browsers
  (14 console CSP errors per browser), because a `srcdoc` iframe inherits the page CSP (no inline style) and
  the report's own CSP (`style-src 'unsafe-inline'`, no `'self'`) blocked the linked `report.css`. The S3-R
  D7 fix was therefore incomplete. Fixed in commit 56312ba: the preview copy of the report uses its own CSP
  `default-src 'none'; style-src 'self'`; the downloadable report is unchanged. The effect was cosmetic
  (unstyled preview); no data left the page. Re-verified in clean3 (see platform matrix).

## 5. Licences of distributed third-party code
| Component | Version | Licence evidence | Status |
|---|---|---|---|
| Pyodide | 0.26.4 | GitHub repository `LICENSE` = MPL-2.0 (SHA-256 1f256eca…); npm `package.json` `license` = Apache-2.0 (tarball SHA-256 04c2d423…) | **OPEN** — discrepancy not resolved; both texts kept; needs the author's/legal decision before any public deployment |
| CPython stdlib | 3.12.1 | PSF-2.0 text shipped | recorded |
| Emscripten runtime | 3.1.58 | MIT / UIUC-NCSA text shipped | recorded |
| NumPy (Pyodide build) | 1.26.4 | wheel `LICENSE.txt` identical to shipped copy (SHA prefix 263223390c43a9d4) | matched |
| SciPy (Pyodide build) | 1.12.0 | wheel `LICENSE.txt` identical to shipped copy (SHA prefix c29fb8e5936f3323), includes bundled notices | matched |
| OpenBLAS | 0.3.26 | BSD-3-Clause text shipped | recorded; not compared against an upstream tarball |
| KOTHA code | 0.1.0 | MIT **proposed**, not approved by the author | pending |

A per-file licence audit of every file inside the NumPy/SciPy/OpenBLAS archives was not performed.

## 6. What this audit does not show
* Privacy of any deployed copy (none exists), of browser extensions, or of the operating system.
* Native Windows 11 behaviour: WINDOWS VALIDATION PENDING (runbook `KOTHA_S3R_WINDOWS_RUNBOOK.md`).
* That users enter only aggregate, non-identifying data; the tool cannot enforce this.
