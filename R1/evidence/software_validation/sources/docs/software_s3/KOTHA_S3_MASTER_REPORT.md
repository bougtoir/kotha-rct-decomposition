# KOTHA Software Gate S3 — Master report (interim, stopped by prespecified stop rule)

**Verdict: BLOCKED.** Prespecified stop rule 2.5 ("a tampered result is displayed as verified") was triggered. S3 stopped at that point; remaining S3 work (burden benchmark, manual accessibility review, competitor verification, adversarial reviews, claim-eligibility matrix) was not started. Nothing was published, deployed, merged, synced or uploaded; the JBS manuscript was not edited.

Validated revision: build commit `fc5753d4bcc02528e97f35ad75eed9f8bb9b7daf` (S2), fresh clone. Engine SHA-256 `7b7d07f4…a2e7ef` identical in source, wheel, sdist and web bundle. Protocol: `KOTHA_S3_BURDEN_PROTOCOL_PRESPECIFIED.md`, committed before measurement (`4fdb58fb9`). Testing environment: Linux VM (Ubuntu 22.04, x86_64). Validator: Devin (procedural independence only: new code that does not import S2 routines).

## 1. Blocking defect — forged results are displayed as verified
`kotha.contract.verify_result` (used by `kotha verify` and the browser import) checks only that the unkeyed SHA-256 hashes are internally consistent, plus schema/version/analysis ID. Anyone who edits a result and recomputes `result_hash` obtains a file that passes.

| File (from `synthetic_not_credible_result.json`) | CLI `kotha verify` | Browser import (Chrome 156, headed) |
|---|---|---|
| F0 number edited, hash not recomputed | rejected (rc 3) | rejected (E_RESULT_HASH) |
| F1 RCT-only median 0.50, P(ratio<1) 0.999, rehashed | accepted (rc 0) | **displayed as verified** |
| F2 tau prior scale 0.05, w_vague 0.01, rehashed | accepted | **displayed as verified** |
| F3 engine SHA-256 zeroed, engine_matches_frozen_r1 false, rehashed | accepted | **displayed as verified** |
| F4 Stage C upgraded to credible, input + result hashes recomputed | accepted | rejected only because the form held a different job (E_INPUT_HASH); accepted when no job is in the form |

Evidence: `evidence/forged/` (files, `import_forged.json`, screenshots). The S2 statement that tampered results are rejected holds only for edits that do not recompute the hash.

Not an engine defect. Candidate fix (needs author approval; changes package code, not `kotha_borrow.py`): on import/verify, re-run the embedded job with the current engine and compare every numeric leaf (tolerance 1e-10, since Pyodide and CPython differ at ~1e-14); require `software.engine_sha256` to equal the running engine, `settings` to equal the frozen defaults and `limitations` to equal the build's text; state in the UI that this confirms "these results are what this engine gives for the embedded inputs", not who produced them. Inputs (including the Stage C record) can still be edited by anyone, which the UI must keep saying. After any fix, S3 must be re-run on the new build commit.

## 2. Results obtained before the stop (no tolerance widened)
| Check | Result |
|---|---|
| Fresh-clone build (wheel, sdist, web) | Builds; `build.py` needs NumPy/SciPy installed first (undocumented). Wheel byte-reproducible with `SOURCE_DATE_EPOCH`; sdist not byte-reproducible (members identical). |
| Python 3.10, 3.11, 3.12, 3.13 × wheel, sdist (fresh venvs) | 8/8 install, CLI run/verify; 39 passed, 1 skipped each (skip: `jsonschema` not in test extra); max diff vs shipped example ≤ 2.2e-15 |
| Package vs REF-H401 (hand code, same grid), 11 cases | 363/363 PASS (≤ 1e-8) |
| Package vs REF-H (adaptive quad over tau), 11 cases | 363/363 PASS (≤ 1e-3) |
| Package vs metafor DL quantities | 33/33 PASS |
| Package vs bayesmeta 3.5 | 130/132 PASS; FAIL on RCT-only upper 97.5% limit for N4 (k_R = 1; 4.9e-3 on ratio scale, 1.6e-3 on log scale) and N5 (3.6e-3). Tightening bayesmeta's own accuracy (`delta`, `epsilon`) moves its value to 1.0938 (log), next to the adaptive hand reference (1.0938) and the package (1.0935): the gap is bayesmeta's default integration accuracy. Recorded as FAIL per protocol. |
| Engine (tau = 0) vs RBesT 1.12 robust MAP | mean, SD, quantiles, probabilities PASS; 255/264 PASS; the 9 FAIL rows are all the posterior informative weight (1.0–2.4e-4 > 1e-4; N2, N4, N6, N7, magnesium, both synthetic fixtures). A closed-form hand calculation agrees with the engine to 1e-16 and differs from RBesT by the same amount, so the gap is in the RBesT reference. Recorded as FAIL per protocol. |
| Browser vs CPython, 11 cases × 6 browser configurations | max numeric difference 2.4e-14 (PASS ≤ 1e-10). Input hash differs for jobs without `stage_c` (N2, N3, N5, N7; 23 rows): the web form writes `"stage_c": null`. FAIL of the roundtrip-identity criterion. |
| Browser vs R1 empirical outputs (statins, magnesium), 6 browser configurations | 1320/1320 PASS; max difference 2.0e-15 (≤ 1e-9); tipping α identical |
| Network / storage (all browsers) | only GET requests to the local origin; 0 POST bytes; no query strings; localStorage, sessionStorage, cookies, Cache Storage empty after runs. `pyodide.js` contains a jsDelivr CDN URL that the CSP (`connect-src 'self'`) would block; not contacted in any run. |
| Adversarial inputs (72 tests) | 64 behave as expected. Not handled: duplicate labels accepted with no warning; CLI prints a Python traceback for a missing file or malformed JSON (exit code is non-zero); result forgery rows as in §1. |

Browsers (Linux, headed, Playwright): Chrome 156, Edge 158, Firefox 159 (Playwright build; the stock Firefox 160 binary cannot be driven by Playwright), WebKit 27.2, and mobile emulation (Pixel 7 on Chrome, iPhone 13 on WebKit). All 11 cases ran in each, except one download timeout on Pixel 7 emulation (N7). WebKit logs three CSP "Refused to apply a stylesheet" messages; the page renders. Chromium logs one 404 (no favicon). Startup 11.8–17.3 s while other S3 jobs shared the 2 CPUs (not a benchmark).

## 3. Not done (because of the stop)
Burden benchmark (W1–W5), manual keyboard/focus/zoom/contrast review, screen-reader review, competitor function verification, five adversarial reviews, JBS claim-eligibility matrix, S4 handoff.

## 4. Author decisions needed
1. Approve the §1 fix (package and web code only; engine unchanged), plus the small fixes (`stage_c: null` normalisation, duplicate-label warning, CLI error messages, build/test dependency declarations), followed by a full S3 re-run on the new commit.
2. Whether the two reference-side tolerance failures (bayesmeta default accuracy; RBesT weight) should be handled by a dated protocol deviation that adds bayesmeta with tightened accuracy as an extra reference, keeping the original FAIL rows.

Files: `KOTHA_S3_INDEPENDENT_NUMERICAL_RESULTS.csv`, `KOTHA_S3_ADVERSARIAL_RESULTS.csv`, `KOTHA_S3_PLATFORM_ACCESSIBILITY_MATRIX.csv`, `evidence/`, tools in `R1/kotha_pkg/tools/s3_independent/`.
