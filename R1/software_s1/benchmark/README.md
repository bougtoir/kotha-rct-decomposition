# S1 feasibility benchmark (not production code)

Spike scripts used only to measure feasibility for the S1 architecture decision.
They call the frozen engine `code/kotha_borrow.py` unchanged.

- `make_inputs.py` — writes `inputs_s1.json` (statin and magnesium aggregate inputs derived exactly as in `code/empirical_R1.py`, plus two synthetic cases).
- `engine_cases.py` — evaluates the cases with `kotha_borrow` (used by CPython and by Pyodide).
- `pyodide_bench.mjs` — runs the same code in Pyodide under Node.js and compares with the CPython reference.
- `r_crosscheck.R` — independent cross-check against bayesmeta (RCT-only random effects) and RBesT (`postmix` with a two-component robust prior).

## Recorded results (S1, 2026-11-22)
- CPython 3.10.12: 4 cases 1.25 s (`reference_cpython.json`).
- Pyodide 0.26.4 / Node v20.18.1: total 12.6 s, max abs diff 3.3e-16 (`result_pyodide.json`).
- Pyodide 0.26.4 / Chrome 156.0.8078.47 desktop via CDN: total 12.0 s (core 3.34 s, numpy+scipy 2.82 s, cases 5.79 s), 19.9 MB transferred, 79.0 MB decoded, max abs diff 3.3e-16 (`result_browser_chrome.json`).
- R 4.6.2 cross-check (`result_r_crosscheck.json`): bayesmeta 3.5 ≤3.4e-4; RBesT 1.12.0 ≤3.5e-5.
- `kotha_borrow.py` here is a byte-identical copy of `R1/code/kotha_borrow.py` (SHA-256 prefix 7b7d07f4bf6e2983) so the static benchmark page can fetch it.
