# KOTHA S1 — Architecture decision

Constraint: static GitHub Pages; no server; no clinical data leaves the browser. Engine dependencies (measured): numpy and scipy only (`scipy.stats` norm/halfnorm/halfcauchy/chi2, `scipy.special.ndtr/logsumexp`); 211 lines; deterministic grid quadrature, no MCMC.

## Measured (S1 benchmark, `R1/software_s1/benchmark/`)
| Runtime | Load core | Load numpy+scipy | Run 4 cases | Total | Max abs diff vs CPython |
|---|---|---|---|---|---|
| CPython (reference) | — | — | 1.25 s | 1.25 s | 0 |
| Pyodide 0.26.4, Node 20.18.1 | 2.97 s | 3.30 s | 6.30 s | 12.6 s | 3.3e-16 |
| Pyodide 0.26.4, Chrome 156 desktop (CDN) | 3.34 s | 2.82 s | 5.79 s | 12.0 s | 3.3e-16 |

Download (Chrome, first visit): 19.9 MB transferred, 79.0 MB decoded (core wasm 10.1 MB, stdlib 2.3 MB, numpy 12.0 MB, openblas 6.1 MB, scipy 47.1 MB wheels). Run time includes the first `scipy.stats` import; per-case compute was 0.39–0.57 s in Node. One machine, one run each; not a performance guarantee. Mobile browsers not tested.

## Options
| Option | Fidelity | Size | Speed | Offline | Maintenance | Porting risk |
|---|---|---|---|---|---|---|
| Pyodide + frozen engine | Identical (3.3e-16 measured) | ~20 MB transfer / 79 MB decoded | ~12 s first load | Yes after caching (service worker; untested) | One engine | None |
| TypeScript port | Must be re-validated (erfc/ndtr, quantile bisection, quadrature) | <1 MB (estimate, not measured) | Likely sub-second (not measured) | Yes | Two engines to keep in sync | Real |
| WebAssembly (custom C/Rust) | As TS | Small | Fast | Yes | Highest | Highest |

## Decision
S2 uses Pyodide with the unmodified engine, desktop browsers first, with a visible loading state. Self-host the Pyodide distribution in the Pages artifact rather than relying on the CDN at run time if licences permit (Pyodide MPL-2.0; numpy BSD; scipy BSD; OpenBLAS BSD — to be confirmed from the distributed files in S2). A TypeScript port is deferred; if done later it must pass the same oracle suite. If Pyodide fails S3 performance criteria, fall back to the reduced scope in the MVP spec (precomputed reference examples clearly labelled as such, plus downloadable Python engine), never to simulated "live" results.
