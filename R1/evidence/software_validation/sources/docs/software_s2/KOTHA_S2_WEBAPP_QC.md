# KOTHA S2 — Web application QC

Build: `R1/webapp/dist/` from commit `fc5753d4b`, `source_dirty: false` (per-file SHA-256 in `KOTHA_S2_WEBAPP_DIST_MANIFEST.json`). Not deployed. Served locally with `python -m http.server` (no compression, no cache headers beyond defaults).

Test environment: Chrome 156.0.8078.47 for Testing, headless, Linux, viewport 1366×900, driven by Playwright over CDP (`R1/webapp/tests/browser_smoke.py`). Result: **46/46 checks passed** (`R1/webapp/qc/browser_smoke_chrome.json`, `browser_smoke_stdout.log`, screenshots `01_loaded.png` … `05_selfcheck_failure.png`).

## Browsers

| Browser | Status |
|---|---|
| Desktop Chrome 156 (Linux, headless) | tested |
| Firefox, Safari, Edge, any mobile browser | **not tested** |

## Workflow behaviour (S1 MVP steps)

| Step | Verified behaviour |
|---|---|
| 1 Input | form rows and CSV import with all provenance fields; four examples load by analysis ID |
| 2 Validate | errors/warnings/flags returned by `kotha.validate` and shown verbatim; Run disabled until valid |
| 3 RCT-only first | RCT-only median, 95% CrI, P(ratio<1), information fraction shown before any borrowing output |
| 4 Stage C | user-entered judgement and five reasons, assessor, date; conflict z/p shown in a separate box labelled statistical-only |
| 5 Borrowing | robust MAP w=0.2/0.5/0.8, fixed-alpha grid, NPP, tipping alpha; labelled EXPLORATORY unless Stage C = credible (checked for all four examples) |
| 6 Export | `kotha_job.json`, `kotha_result.json`, printable HTML report (rendered by `kotha.report` inside Pyodide, shown in a sandboxed iframe) |
| 7 Limitations | fixed limitation box visible on every screen and in every report |
| Roundtrip | browser job → `python -m kotha run` → browser import: hashes verified, numbers identical |
| Reopened job without `settings` | importing its locally computed result verifies (the form does not add default settings to such a job) |
| Stage C draft | uncertainty and date entered without a judgement are kept in the exported job |
| Import rejection | tampered, wrong schema version, wrong analysis ID, modified job: rejected and nothing displayed |
| Self-check failure | forced 1e-6 perturbation: "Computation unavailable", Run disabled, no result |
| Slow load | after 60 s without readiness (1 s in the QC hook) a message offers waiting, retry or the local runner; loading continues and the message clears when ready |
| Clear | "Clear all inputs" empties the form; reload starts empty |

## Performance (one machine, local server; not a guarantee)

| Measure | Value |
|---|---|
| Cold load to ready (wall, incl. self-check) | 12.01 s |
| Worker breakdown | Pyodide core 3.90 s, NumPy+SciPy 2.54 s, self-check 0.77 s, total 11.60 s |
| Second load in same browser context | 11.15 s (no measurable cache benefit with this server) |
| Compute per example (validate+run+download) | 0.75–0.94 s |
| Decoded runtime size (all files fetched) | 79,024,367 bytes |
| Estimated gzip-6 size of the same files | 23,485,544 bytes (estimate; actual transfer depends on host compression) |
| Main-thread JS heap after the run | 3.47 MB (worker/WebAssembly memory not measured) |
| Requests in the full smoke flow | 84, all to one origin |

Transfer size over the network was not measured for the worker's fetches (the page-level CDP session does not see worker requests; 32,609 encoded bytes were recorded for the main page only). Offline use after caching was not tested and is not claimed.

## Accessibility

- axe-core 4.10.2 with WCAG 2.0/2.1 A and AA rules: 0 violations, 31 passes, `color-contrast` incomplete (not decided automatically).
- Keyboard: the first tab stops are the skip link, "Clear all inputs" and the runtime details; an example can be loaded and run with the keyboard.
- Status messages use `role="status"` / `aria-live`.
- No screen-reader, zoom, high-contrast or manual WCAG review was done. Full accessibility is not claimed.

## Usability instrumentation

Not implemented in S2. Step, field and click counts for a fair comparison are left to the S3 protocol; no claim of reduced burden is made.
