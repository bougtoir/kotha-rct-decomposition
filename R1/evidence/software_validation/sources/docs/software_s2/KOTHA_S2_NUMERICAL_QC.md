# KOTHA S2 — Numerical and negative-test QC

All thresholds are those of `R1/docs/software_s1/KOTHA_S1_VALIDATION_PROTOCOL.md`; none were changed after seeing results. All runs used build commit `fc5753d4b` (engine SHA-256 `7b7d07f4…a2e7ef`) unless stated. This is internal QC by the implementer, not S3 independent validation.

## Environments

| Path | Runtime |
|---|---|
| CPython | Python 3.10.12, NumPy 2.2.6, SciPy 1.15.3, Linux x86-64 |
| Browser | Chrome 156.0.8078.47 (headless, Linux), Pyodide 0.26.4 (Python 3.12.1, NumPy 1.26.4, SciPy 1.12.0) |
| R | R 4.6.2, bayesmeta 3.5, RBesT 1.12.0 |

## Equivalence

| Comparison | Values | Threshold | Max abs. difference | Evidence |
|---|---|---|---|---|
| Browser start-up self-check (synthetic_credible reference) | 134 | 1e-10 | 0 | `R1/webapp/qc/browser_smoke_chrome.json` |
| Browser vs CPython, statins | all result leaves | 1e-10 | 2.0e-15 | same; `R1/webapp/qc/web_*_result.json` |
| Browser vs CPython, magnesium | all | 1e-10 | 0 | same |
| Browser vs CPython, synthetic_credible | all | 1e-10 | 0 | same |
| Browser vs CPython, synthetic_not_credible | all | 1e-10 | 6.9e-17 | same |
| CPython package vs R1 empirical outputs, statins | 116 | 1e-9 | 1.1e-16 | `R1/kotha_pkg/docs/logs/numerical_qc_s2.json` |
| CPython package vs R1 empirical outputs, magnesium | 116 | 1e-9 | 2.2e-16 | same |
| Tipping alpha vs R1, statins (0.975 / 0.95) | 2 | exact | 0.91 / 0.70, exact | same |
| Tipping alpha vs R1, magnesium (0.975 / 0.95) | 2 | exact | 0.77 / 0.66, exact | same |
| Fresh-venv wheel CLI vs fixture results, 4 cases | all | identical | 0; input hashes equal | `R1/kotha_pkg/docs/logs/wheel_install_smoke.log` |
| Python API vs `webapi` string API | all | identical | pass | `tests/test_package.py::test_web_api_matches_python_api` |
| CLI roundtrip and determinism | all | identical | pass | `test_cli_roundtrip`, `test_result_roundtrip_and_determinism` |
| Browser job → local runner → browser import | 1 roundtrip | identical numbers, hashes verified | pass | browser checks `local_runner_ok`, `roundtrip_*` |

Pyodide vs R1 empirical outputs (≤1e-9) was not compared directly, because the R1 reference CSVs are read with pandas, which is not in the self-hosted runtime. The bound is derived: |Pyodide − R1| ≤ |Pyodide − CPython| + |CPython − R1| ≤ 2.0e-15 + 2.2e-16 on the same fields. S3 should run the direct comparison.

## Independent R cross-check (`R1/kotha_pkg/tools/r_crosscheck/`)

bayesmeta checks RCT-only and external random-effects posteriors (log scale). RBesT checks the robust MAP posterior (w_vague = 0.5) with the external evidence entered at a tau = 0 likelihood, as specified in the S1 protocol; RBesT was not compared for tau > 0.

| Fixture | bayesmeta RCT-only | bayesmeta external | RBesT robust MAP | Pass (1e-3 / 1e-4) |
|---|---:|---:|---:|---|
| statins | 2.84e-4 | 2.82e-5 | 5.97e-6 | yes |
| magnesium | 3.13e-4 | 3.00e-5 | 3.51e-5 | yes |
| synthetic_credible | 3.42e-4 | 3.82e-5 | 4.00e-6 | yes |
| synthetic_not_credible | 3.42e-4 | 1.26e-5 | 8.08e-6 | yes |

The R run used the fixtures as regenerated in S2; the engine has not changed since.

## Negative tests

| Case | Python tests (`test_package.py`) | Browser (`browser_smoke.py`) |
|---|---|---|
| Mixed HR/OR | E_MEASURE_MIXED, run refused | rejected in UI |
| CI level 95 instead of 0.95 | E_CI_LEVEL with "did you mean 0.95?" | same |
| lower ≥ upper (reversed and equal) | E_CI_ORDER | rejected |
| SE 0, negative, non-numeric | E_SE_INVALID | rejected |
| Missing / non-numeric / non-positive estimate | E_ESTIMATE_MISSING / NONNUMERIC / NONPOSITIVE | missing and non-numeric rejected |
| Both CI and SE given | E_PRECISION_BOTH | — |
| Missing source locator | provenance-incomplete flag | flagged |
| Stage C credible without all reasons; no assessor | E_STAGEC_REASON; E_STAGEC_ASSESSOR | rejected |
| Missing Stage C | W_STAGEC_MISSING, borrowing exploratory | exploratory label shown |
| Malformed CSV (columns, delimiter, BOM, empty) | rejected | E_CSV_COLUMNS / DELIMITER / BOM / EMPTY |
| CSV formula injection (`=`, `+`, `-`, `@`) | neutralised on export | — |
| One external estimate | W_ONE_EXTERNAL | warning shown |
| > 50 rows | W_ROWS | warning shown after CSV import |
| Missing RCT / missing external | E_NO_RCT / E_NO_EXTERNAL | — |
| Non-default settings | E_SETTINGS | settings not editable in UI |
| Incompatible schema / version | E_SCHEMA / E_VERSION | result rejected, nothing shown |
| Wrong hash / tampered result | E_RESULT_HASH | rejected, nothing shown |
| Analysis ID mismatch; modified job vs result | E_ANALYSIS_ID / input-hash mismatch | rejected |
| Unsafe HTML in labels | escaped in report | not executed (no dialogs, no injected nodes) |
| Self-check tolerance failure (forced 1e-6 perturbation) | `selfcheck(perturb=…)` reports failure | "Computation unavailable"; Run disabled; no result shown |

Every case that should fail did fail; no unfavourable result was removed.

## Reproduce

```
cd R1/kotha_pkg && python -m pytest -q tests && python tools/numerical_qc.py
./tools/package_audit.sh
cd tools/r_crosscheck && python prepare.py && Rscript crosscheck.R && python compare.py
cd R1/webapp && python build.py && (cd dist && python -m http.server 8790) & CDP=http://localhost:9333 python tests/browser_smoke.py
```
