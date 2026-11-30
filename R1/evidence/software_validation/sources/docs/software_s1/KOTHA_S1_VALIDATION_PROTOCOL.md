# KOTHA S1 — Validation protocol for S2/S3 (prespecified)

## 1. Reference cases
- R1: statins (CORONA, GISSI-HF vs primary observational set), magnesium (large trials vs small trials) — inputs in `software_s1/benchmark/inputs_s1.json`, derived as in `code/empirical_R1.py`.
- R2: synthetic compatible and synthetic conflict cases (same file).
- R3: 10 Stage C/core simulation scenarios selected by fixed seed from `results/simulation_scenarios_R1.csv` and `results/stagec_scenarios_R1.csv` (selection rule committed before S3 runs), first replicate data regenerated with the R1 seed.

## 2. Numerical acceptance
| Comparison | Quantities | Tolerance | Rationale |
|---|---|---|---|
| Web (Pyodide) vs frozen CPython `reference_cpython.json` | all outputs | abs ≤ 1e-10 | Same code; measured 3.3e-16 |
| Web vs R1 `results/empirical_results_R1.json`, `statins_borrowing_methods_R1.csv`, `magnesium_borrowing_methods_R1.csv` | medians, CrI, P(benefit), tipping alpha | abs ≤ 1e-9; tipping alpha exact | Same engine and settings |
| Independent: bayesmeta 3.5 | RCT-only, external summary | abs ≤ 1e-3 (log scale) | Measured ≤3.4e-4; residual difference likely from the 401-point truncated tau grid (not yet confirmed) |
| Independent: RBesT 1.12 `postmix` (tau = 0) | robust MAP summary, weight | abs ≤ 1e-4 | Measured ≤3.5e-5 |
Deterministic settings: fixed tau grid (401 points), alpha grids as in R1, no random numbers in the app. CI: GitHub Actions job running pytest, the Node/Pyodide comparison and (optionally) the R cross-check.

## 3. Negative tests (each must produce a specific error, no result)
HR mixed with OR; CI level 95 entered as 95 instead of 0.95 (reject >1); lower ≥ upper; zero or negative SE; non-numeric or missing estimate; missing source locator (block export or flag "incomplete provenance"); Stage C "credible" with no reason; Stage C absent (borrowing panels must show "exploratory"); malformed CSV (wrong columns, extra delimiter, BOM, empty file); single external estimate (allowed, warn); more than 50 rows (performance warning).

## 4. Operational measures (descriptive; no claim of user benefit)
Setup steps to first result (web vs `pip install` + scripts vs RBesT script); mandatory inputs count; analyst actions (clicks/fields) for the statin case; export completeness (fraction of matrix fields present); first-load and warm compute time in desktop Chrome, Firefox, Safari (if available) and one mobile browser (if available), with exact versions; transferred and decoded bundle size; WCAG 2.1 AA automated check (axe-core) and keyboard-only run.
A manual workflow and the web app are compared on identical tasks only by counting steps; any claim about error rates or time savings requires a separate user study, not planned in S3.

## 5. Failure states
If any Section 2 tolerance fails, the corresponding output is hidden and replaced with "not available in this version"; if first load exceeds 60 s on the reference desktop or Pyodide fails to load, the app shows the reduced-scope mode (pre-computed reference examples labelled "pre-computed", plus a link to the Python engine).

## 6. Licences and redistribution
Record licences of Pyodide, numpy, scipy, OpenBLAS and any JS library from the distributed files; the KOTHA code licence must be chosen by the author before publication; bundled example values cite their sources; no images or text from publications.
