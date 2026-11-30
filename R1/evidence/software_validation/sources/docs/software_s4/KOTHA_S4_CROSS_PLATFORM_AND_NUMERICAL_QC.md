# KOTHA S4 — cross-platform and numerical QC

All S4 runs were performed **in a Linux environment** (Devin VM). Rows that simulate Windows behaviour on Linux are labelled as simulations. No native Windows run was made in S4 (`WINDOWS REPAIR NOT NATIVELY RE-TESTED`); native Windows Server 2022 evidence for 0.1.0 is in `docs/software_s3_windows/`. macOS was not tested.

## 1. Revisions tested

| Revision | Content | QC performed |
|---|---|---|
| `1bbb8c3c4` | S4 base (PR #857 HEAD, 0.1.0) | line-ending reproduction of the S3-W defect |
| `d36af1b707cd6862c165580c70a9c17186bb1bb0` | all S4 code repairs, version 0.2.0rc1 | **full QC** below, from a fresh sparse clone with `core.autocrlf=true` (`git 2.56.0`); `source_dirty=false` |
| `a6c159acb9fd33a965a18b705bc2ade74450523b` | + docs (CHANGELOG, INSTALL_WINDOWS, PRIVACY, README, NOTICES) + extended `.gitattributes` (no code change: `git diff d36af1b70 a6c159acb -- '*.py' '*.js' '*.html' '*.json'` is empty) | fresh clones (autocrlf true/false): engine/ledger hashes, raw-ledger SHA-256, CRLF scan, wheel/sdist build, `twine check`, wheel smoke test, verbose pytest (Python 3.12) |

Scripts: `evidence/scripts/run_s4_qc.sh`, `eol_test.sh`, `final_head_check.sh`.

## 2. Frozen engine and ledger

| Check | Result |
|---|---|
| engine `code/kotha_borrow.py` and `kotha_pkg/src/kotha/_engine/kotha_borrow.py` | SHA-256 `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef`, byte-identical (both revisions, both autocrlf settings) |
| `results/numerical_ledger_R1.json` | SHA-256 `291aca4a0d47deeaa82304d80fa8e13103315097b8aac958cb1de12a50edcdf0`, 869 top-level entries, `cmp` byte-identical to the working tree |
| 1bbb8c3c4 + `autocrlf=true` (reproduction) | engine DRIFT `915e76169bda…` (211 CRLF lines), ledger DRIFT `d79662a1f55b…` — matches S3-W |
| d36af1b70 / a6c159acb + `autocrlf=true` | engine OK, ledger OK, 0 CRLF lines |
| raw acquisition files vs their ledgers, autocrlf=true | d36af1b70: 106 match / **57 mismatch**; a6c159acb: **155 match / 0 mismatch** (10 rows refer to files not stored in git, e.g. private full texts) |

## 3. Package matrix (d36af1b70, fresh autocrlf=true clone; `evidence/qc/pkgmatrix/matrix.csv`)

| Python | Artefact | NumPy / SciPy resolved | Install | Package tests | Build tests | run / verify / report | F0–F9 (no job) | F10 no job / with job | G1, G2 | missing file / bad JSON | traceback | cp1252 Japanese path | BOM validate | max abs diff vs shipped example |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3.10 | wheel | 2.2.6 / 1.15.3 | 0 | 61 passed | 4 passed | 0/0/0 | all 3 | 0 / 3 | 0, 0 | 2 / 2 | none | rc 0, 2 files | 0 | 0 |
| 3.10 | sdist | 2.2.6 / 1.15.3 | 0 | 61 passed | 4 passed | 0/0/0 | all 3 | 0 / 3 | 0, 0 | 2 / 2 | none | rc 0, 2 files | 0 | 0 |
| 3.11 | wheel | 2.4.6 / 1.17.1 | 0 | 61 passed | 4 passed | 0/0/0 | all 3 | 0 / 3 | 0, 0 | 2 / 2 | none | rc 0, 2 files | 0 | 2.22e-15 |
| 3.11 | sdist | 2.4.6 / 1.17.1 | 0 | 61 passed | 4 passed | 0/0/0 | all 3 | 0 / 3 | 0, 0 | 2 / 2 | none | rc 0, 2 files | 0 | 2.22e-15 |
| 3.12 | wheel | 2.5.5 / 1.18.1 | 0 | 61 passed | 4 passed | 0/0/0 | all 3 | 0 / 3 | 0, 0 | 2 / 2 | none | rc 0, 2 files | 0 | 2.22e-15 |
| 3.12 | sdist | 2.5.5 / 1.18.1 | 0 | 61 passed | 4 passed | 0/0/0 | all 3 | 0 / 3 | 0, 0 | 2 / 2 | none | rc 0, 2 files | 0 | 2.22e-15 |
| 3.13 | wheel | 2.5.5 / 1.18.1 | 0 | 61 passed | 4 passed | 0/0/0 | all 3 | 0 / 3 | 0, 0 | 2 / 2 | none | rc 0, 2 files | 0 | 2.22e-15 |
| 3.13 | sdist | 2.5.5 / 1.18.1 | 0 | 61 passed | 4 passed | 0/0/0 | all 3 | 0 / 3 | 0, 0 | 2 / 2 | none | rc 0, 2 files | 0 | 2.22e-15 |

Exit codes: 0 = success/VERIFIED, 2 = input error (clean message, no traceback), 3 = NOT VERIFIED. "cp1252 Japanese path" runs `kotha run` with stdout/stderr forced to a strict cp1252 stream (Linux simulation of PowerShell 5.1) and an output name containing Japanese characters and spaces.

Final-head (a6c159acb) checks: wheel/sdist rebuilt; `twine check` 6.1.0 PASSED for both; fresh-venv wheel smoke test on the four shipped examples: `kotha verify` VERIFIED, max abs diff vs shipped results ≤ 2.22e-15, `input_hash` equal; verbose pytest (Python 3.12 wheel): 61 passed + 4 passed (`evidence/pytest_verbose_*.log`).

Version mismatch: a 0.1.0 result verified with 0.2.0rc1 → exit 3, `E_RECOMPUTE software.kotha_version` (`evidence/eol/version_mismatch_0.1.0_result_under_0.2.0rc1.log`). Results created by 0.1.0 must be re-run with 0.2.0rc1, or verified with 0.1.0.

## 4. Browsers (d36af1b70 fresh-clone `dist`, served from 127.0.0.1; Playwright on Linux)

| Profile | Version | 11 cases | F0–F9 import | F10 import (no job) | G1/G2 import | hosts | methods | POST bytes | storage after run (localStorage/sessionStorage/cookies/caches) | console errors |
|---|---|---|---|---|---|---|---|---|---|---|
| Chrome | 156.0.8078.47 | 11/11 | REJECTED | SHOWN (known F10 limitation) | SHOWN | 127.0.0.1:8791 | GET | 0 | 0/0/0/0 | 0 |
| Edge | 158.0.4370.33 | 11/11 | REJECTED | SHOWN | SHOWN | 127.0.0.1:8791 | GET | 0 | 0/0/0/0 | 0 |
| Firefox | 159.0 | 11/11 | REJECTED | SHOWN | SHOWN | 127.0.0.1:8791 | GET | 0 | 0/0/0/0 | 0 |
| WebKit | 27.2 | 11/11 | REJECTED | SHOWN | SHOWN | 127.0.0.1:8791 | GET | 0 | 0/0/0/0 | 0 |
| Pixel 7 emulation (Chromium) | 156.0.8078.47 | 11/11 | REJECTED | SHOWN | SHOWN | 127.0.0.1:8791 | GET | 0 | 0/0/0/0 | 0 |
| iPhone 13 emulation (WebKit) | 27.2 | 11/11 | REJECTED | SHOWN | SHOWN | 127.0.0.1:8791 | GET | 0 | 0/0/0/0 | 0 |

Edge additionally logged `edge://fileicon/?path=…` entries: internal browser-UI requests for download icons, not network requests (host list is only the local server). Mobile rows are emulations on Linux, not devices.

## 5. Numerical comparison (`evidence/qc/numerical_s4.csv`, 4,477 rows, same comparator and tolerances as S3-R)

| Comparison | PASS | FAIL |
|---|---|---|
| package vs REF-H401 (hand reference, 401-point grid) | 1331 | 0 |
| package vs REF-Hquad (adaptive quadrature, untruncated τ) | 1329 | **2** (N5_extreme: τ truncation at 2 in the frozen engine; dated protocol deviation from S3-R) |
| package vs REF-BM (bayesmeta) | 130 | **2** (original S3 FAIL rows: N4, N5 `rct_only.ratio_hi`) |
| engine τ=0 vs REF-RB (RBesT robust MAP weights) | 255 | **9** (original S3 FAIL rows: `w_informative`, abs diff 1.04e-4 to 2.40e-4, tolerance 1e-4) |
| package vs metafor | 33 | 0 |
| web (6 profiles) vs CPython | 66 | 0 (max abs diff 2.38e-14) |
| web (6 profiles) vs R1 CSV | 1320 | 0 (max abs diff 2.0e-15) |

The 13 FAIL rows are the same rows as in S3-R; no tolerance was changed and no row was removed. The S3-R explanations (reference-side precision for bayesmeta/RBesT; τ truncation for N5) remain dated protocol deviations recorded in `docs/software_s3_repair/`.

## 6. Accessibility (scripted, Chromium; `evidence/qc/a11y/`)

Unnamed controls 0; contrast failures 0 of 86 checked; no page-level horizontal scroll at 200% and 400% zoom-equivalent viewports; 3 polite live regions; `lang=en`; visible focus on all tab stops. Screen reader, native browser zoom and OS high-contrast mode: **UNTESTED**. These checks do not establish WCAG conformance.
