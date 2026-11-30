# KOTHA S5 — Numerical and semantic QC of the staged tree (Linux only)

Object: staged public tree commit `e1f6dfc9` and artefacts built from it (wheel `af533b03…`, sdist `398aad5a…`, web build manifest `0240dbf2…`).
Tolerances, reference implementations, Stage C rules and the frozen engine are unchanged from S3-R/S4. Native Windows and macOS were not tested.

## 1. Python 3.10–3.13 × wheel/sdist (8 clean virtual environments)

| Check | Result (all 8) | Evidence |
|---|---|---|
| install + pytest (`kotha_pkg/tests` + `webapp/tests/test_build.py`, parametrised) | 66 passed | `evidence/python_matrix.log` |
| installed engine SHA-256 = `7b7d07f4…` | True | same |
| `kotha --version` | `kotha 0.2.0rc1 (source commit e1f6dfc9e29a03c62b294179408547186e03f66f)` | same |
| run → verify of the four example jobs vs. packaged example results | 32 runs, 6,000 numeric leaves, max abs diff 2.22e-15 (Python 3.10: 0), input hash identical in 32/32 | `evidence/python_matrix_numeric.csv` |
| forged results F0–F9 | rejected, exit 3 | `evidence/cli_forged_and_errors.csv` |
| F10 (Stage C edited, consistently recomputed) without original job | accepted (exit 0) — documented limitation | same |
| F10 with original job (`--job`) | rejected, exit 3 | same |
| G1 genuine / G2 genuine with runtime metadata edited | accepted, exit 0 | same |
| missing file / malformed JSON | exit 2, no traceback | same |
| Japanese path under `PYTHONIOENCODING=cp1252` (simulated, Linux) | exit 0, both files written | same |
| UTF-8 BOM job | valid (exit 0) | same |
| HTML report from result | exit 0 | same |

## 2. Browsers (Linux; headed Playwright on the staged web build served from 127.0.0.1)

| Profile | Version | Cases | F0–F9 | F10 / G1 / G2 | Requests | Storage after use | Console errors |
|---|---|---|---|---|---|---|---|
| Chrome | 156.0.8078.47 | 11/11 | 10 REJECTED | shown (F10 with "inputs come from the file itself" wording) | same-origin GET only, 0 POST bytes | empty | 0 |
| Edge | 158.0.4370.33 | 11/11 | 10 REJECTED | shown | same-origin GET only | empty | 0 |
| Firefox | 159.0 | 11/11 | 10 REJECTED | shown | same-origin GET only | empty | 0 |
| WebKit | 27.2 | 11/11 | 10 REJECTED | shown | same-origin GET only | empty | 0 |
| Pixel 7 emulation (Chromium) | 156.0.8078.47 | 11/11 | 10 REJECTED | shown | same-origin GET only | empty | 0 |
| iPhone 13 emulation (WebKit) | 27.2 | 11/11 | 10 REJECTED | shown | same-origin GET only | empty | 0 |

Emulation is not a real device. Evidence: `evidence/browser/`.

Chrome smoke harness (`webapp/tests/browser_smoke.py`, 46 checks): **46/46 PASS**, including
Web → `kotha_job.json` → local CLI (`kotha validate`, `kotha run`, Python 3.12 wheel) → `kotha_result.json` → Web import
"VERIFIED by recomputation and matched to the job in this form", local vs web numbers within 1e-10, unsafe-HTML payload not
executed, no CSP violations, axe-core WCAG 2.1 AA rules: no violations. Footer shows version, engine hash and source commit.
Harness deviation: the `unsafe_html_not_executed` check read the iframe `srcdoc` attribute, which the app stopped using in S3-R
(the report is now rendered into a same-origin sandboxed frame); the check was rewritten to inspect the frame DOM (no injected
`script`/`img` nodes; payload present as text). Application code unchanged. Evidence: `evidence/browser_smoke/`.

When the local runner is needed: never for the analyses in the web app; it is optional for users who want to run the same job
on their own Python (`kotha_pkg/docs/LOCAL_RUNNER.md`), e.g. for archiving or scripted re-runs.

## 3. Numerical references (4,477 comparisons; identical counts to S4)

| Comparison | PASS | FAIL | Max abs diff |
|---|---|---|---|
| package vs hand reference H401 | 1,331 | 0 | 1.7e-13 |
| package vs adaptive quadrature Hquad | 1,329 | 2 | 1.9e-3 (N5, τ grid truncated at 2) |
| package vs bayesmeta | 130 | 2 | 4.9e-3 |
| engine τ=0 vs RBesT robust-MAP weights | 255 | 9 | 2.4e-4 |
| package vs metafor | 33 | 0 | 4.5e-13 |
| web (6 profiles) vs CPython | 66 | 0 | 2.4e-14 |
| web (6 profiles) vs R1 CSV | 1,320 | 0 | 2.0e-15 |

The 13 FAIL rows are retained unmasked (explanations and dated deviation in S3-R/S4 reports). Evidence: `evidence/numerical_s5.csv`.

## 4. Accessibility (automated only)

60 tab stops with visible focus, 0 unnamed controls, 3 polite live regions, `lang=en`, 0 contrast failures among 87 checked
elements, no horizontal scroll at 200 %/400 % equivalent widths (`evidence/a11y/`). Screen reader, native browser zoom and OS
high-contrast mode: UNTESTED. No accessibility-compliance claim.

## 5. Semantic code review (staged tree)

| Topic | Finding |
|---|---|
| Estimand provenance | Target estimand (population, contrast, outcome, follow-up, measure, estimand type) is required per analysis and per estimate; missing locator → `F_PROVENANCE_INCOMPLETE` (browser check PASS). |
| RCT-only first | Section 5 shows the RCT-only random-effects result before any borrowing; result page labels it "primary result". |
| Stage C vs statistical diagnostic | Stage C is a user-entered record ("the software records this judgement; it does not assess or verify it"); the prior-data conflict z/p is shown under a separate heading "separate from Stage C". |
| Conditional borrowing | Borrowing analyses are always computed as sensitivity output; their status is `supported_by_recorded_design_judgement` only when the recorded Stage C judgement is "credible", otherwise `exploratory`. The web section is labelled "judgement not verified by software"; the tipping-α scan and several α / robust-MAP weights are always shown. |
| Verification | Three layers (integrity, recomputation with the installed engine at 1e-10, optional original-job comparison); `verified` requires recomputation match and no original-job mismatch; unverified metadata paths listed. |
| Canonical JSON hash | `json.dumps(sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False)` after normalisation; BOM accepted with identical hash. |
| Duplicate labels / missing metadata | Duplicate labels (case and spacing ignored) give error `E_LABEL_DUPLICATE`; missing metadata reported with codes (e.g. `F_PROVENANCE_INCOMPLETE`). |
| Error handling | CLI exits 2 with a message for missing/malformed files; no tracebacks. |

No wrong calculation, integrity defect or data leak found.
