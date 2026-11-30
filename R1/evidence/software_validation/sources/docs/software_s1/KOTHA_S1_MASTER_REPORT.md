# KOTHA Software Gate S1 — Master report

**Decision: READY FOR S2 WITH REDUCED SCOPE**

Repository `bougtoir/wip`, branch `devin/1795326026-kotha-software-s1`, based on Gate 3H handoff commit `694855889` (branch `devin/1795301541-kotha-jbs-r1-gate2a`, PR #854, not merged). Manuscript, response, cover letter, analyses, figures and numerical ledger (869 entries, SHA-256 prefix 291aca4a0d47deea) unchanged. Nothing deployed, released, merged, synchronized or submitted.

## Files
| File | Content |
|---|---|
| `KOTHA_S1_COMPETITOR_FEATURE_MATRIX.csv` | 15 products + KOTHA × 15 features, PRESENT/PARTIAL/ABSENT/UNVERIFIED |
| `KOTHA_S1_COMPETITOR_EVIDENCE_LEDGER.md` | Evidence IDs E01–E22, verification level, competitor narrative |
| `KOTHA_S1_INCREMENTAL_VALUE_AND_CLAIM_MATRIX.md` | Standard vs underprovided vs not-established; Tier A/B/C contract |
| `KOTHA_S1_WEBAPP_MVP_SPEC.md` | Workflow, validation rules, warnings, non-features |
| `KOTHA_S1_ARCHITECTURE_DECISION.md` | Measured Pyodide/CPython benchmarks; Pyodide chosen |
| `KOTHA_S1_VALIDATION_PROTOCOL.md` | Oracles, tolerances, negative tests, operational measures, failure states |
| `KOTHA_S1_TWO_WEEK_EXECUTION_PLAN.md` | S2→resubmission schedule, fallback, author decisions |
| `KOTHA_S2_DEVIN_HANDOFF.txt` | Executable S2 instructions |
| `R1/data/raw/software_s1/ACQUISITION_LEDGER_S1.csv` | 64 raw snapshots with URL, date, bytes, SHA-256 |
| `R1/software_s1/benchmark/` | Benchmark code and results |

## Verification status
| Item | Status |
|---|---|
| Engine unit tests | 6/6 pass (existing) |
| Engine in Pyodide (Node, desktop Chrome) | Verified, max abs diff 3.3e-16 |
| Independent R cross-check (bayesmeta, RBesT) | Executed; ≤3.4e-4 and ≤3.5e-5 |
| Competitor features | Function index/README/metadata level; packages not executed except RBesT and bayesmeta |
| ClinicalBayes UI | Live page reachable; UI not exercised (UNVERIFIED for most features) |
| Mobile browsers, Firefox, Safari | Not tested |
| TypeScript/WASM alternatives | Not benchmarked (estimates only) |
| Commercial/non-GitHub tools | Not audited |
| Software Impacts policy, APC | UNVERIFIED (not retrieved) |
| Devin Review on PR #854 | Failed, no logs; not treated as passed |

## Why reduced scope
Pyodide reuses the validated engine with exact agreement, but first load is ~12 s and ~20 MB transfer (79 MB decoded) on desktop; mobile is untested. S2 therefore targets desktop, aggregate log-ratio data, Tier B features only; parameter-specific borrowing, trial design, Stage C classification and any usability claim stay Tier C.

## Editorial integration plan (Gate 3I; no edits in S1)
- Methods: one paragraph describing the app as an interface to the same engine, with version/commit and the oracle tolerances — only if S3 passes.
- Results: S3 numerical agreement table (supplement), no user-benefit statements.
- Discussion: replace "browser tool not implemented" with "implemented and numerically validated; usability not evaluated"; keep negative results first.
- AE-1: stays NOT SUPPORTED. A tool can reduce operational burden for the workflow; it does not show benefit over robust MAP.
- Cover letter (I/my/me only): one sentence on the tool and its validation status.
- Software Impacts: possible distinct contribution = audited, client-side, estimand/provenance-recording borrowing workflow; impact evidence currently none; eligibility, APC and current policy must be verified by the author before commitment.

## Adversarial audit
- **Originality:** Every computation exists elsewhere; browser access exists (ClinicalBayes). Only the combination of estimand/provenance capture, separated human decision, RCT-first display and export appears underprovided, and that rests on inspected documentation, not exhaustive search. Claims must say "in the tools inspected".
- **Scientific limits:** The app cannot fix non-identifiability, cannot validate Stage C, and inherits R1's negative result. Recording a human judgement does not make it correct.
- **Competitor evidence:** Many cells are UNVERIFIED; ABSENT cells mean absent from the inspected index/API. ClinicalBayes and hdbayes may do more than recorded. Unfairness risk if UNVERIFIED is read as ABSENT.
- **Feasibility:** One desktop benchmark run; CDN loading; service-worker offline behaviour and self-hosting not yet tested; licence checks of redistributed wheels pending. The two-week plan has ~1 day slack.
- **Acceptance tests:** Pyodide-vs-CPython tolerance checks reuse of the same code, not correctness; correctness rests on the existing tests and the independent R cross-check (≤1e-3/≤1e-4), whose residual bayesmeta difference is not yet explained beyond a likely tau-grid effect.

Stop: awaiting author review before S2.
