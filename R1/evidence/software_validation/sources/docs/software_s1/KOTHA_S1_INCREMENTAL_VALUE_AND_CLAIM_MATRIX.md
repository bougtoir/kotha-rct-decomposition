# KOTHA S1 — Incremental value and claim–capability contract

## Standard components (no originality)
Robust MAP, fixed and normalized power priors, random-effects synthesis with a half-normal tau prior, prior-predictive conflict check, required information size, tipping point by scanning alpha, OC simulation, browser access to borrowing (ClinicalBayes).

## Combination that appears underprovided (inspected evidence only)
Structured estimand + provenance entry; RCT-only shown first; user-authored Stage C design decision stored separately from the compatibility p-value; tipping point and sensitivity grid always shown; machine-readable export of inputs, decisions, versions and limitations; explicit non-identifiability warning.

## Advantages NOT established
Better estimation; better decisions; fewer analyst errors; time savings; easier use than RBesT/ClinicalBayes; clinical benefit; validity of Stage C as a classifier.

## Tiers and claim → feature → test
| Tier | Claim allowed in UI/paper | Feature | Oracle / test |
|---|---|---|---|
| A VALIDATED NOW | Engine reproduces R1 results; agrees with bayesmeta and RBesT within stated differences; runs unmodified in Pyodide (desktop Chrome 156, Node 20) | `kotha_borrow.py` | pytest 6/6; `result_r_crosscheck.json`; `result_pyodide.json`; `result_browser_chrome.json`; numerical ledger 291aca4a0d47deea (sha256 prefix of results/numerical_ledger_R1.json) |
| A | R1 findings (no net benefit; guard failed 0.4895 < 0.5) | Shown verbatim in About/limitations page | Ledger keys `sc_*` |
| B IMPLEMENTABLE IN S2 | "Computes" RCT-only, robust MAP (w grid), fixed alpha grid, NPP, compatibility p, tipping alpha | Pyodide calls to frozen engine | `reference_cpython.json` (abs ≤1e-10) + R1 empirical results |
| B | "Checks" input schema | Validator: scale, CI level, SE > 0, required provenance | Negative-test suite (VALIDATION_PROTOCOL §3) |
| B | "Records" Stage C decision | Form with reasons, uncertainty, author, timestamp; never auto-filled | Export contains decision verbatim; no code path sets "eligible" without user input |
| B | "Exports" analysis record | JSON + human-readable report | Schema test; round-trip re-import reproduces results |
| C FUTURE ONLY | Parameter-specific borrowing; validated trial design; Stage C classifier; IPD; usability/decision benefit; mobile support | Not built | — |

No UI text may describe Tier C as available or Tier B as validated before S3 passes.
