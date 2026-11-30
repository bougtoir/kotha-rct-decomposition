# KOTHA S3-R — Claim eligibility for the JBS revision

This matrix states which software-related sentences the evidence supports. It does **not** revise the manuscript; whether and when the software is mentioned is the author's decision.

| # | Candidate claim | Eligible? | Evidence / reason | Required wording conditions |
|---|---|---|---|---|
| 1 | The R1 analyses are implemented in a single frozen engine that also runs in a browser (Pyodide) and as a Python package | YES | engine SHA 7b7d07f4…a2e7ef identical in all artefacts; browser vs CPython ≤ 1e-10; 869-entry ledger unchanged | "tested in a Linux environment" |
| 2 | Browser results agree numerically with the published R1 results | YES | direct comparison (S3; S3-R rerun) | state tolerance |
| 3 | Independent reference implementations agree within prespecified tolerances | PARTIAL | REF-H401 and adaptive REF-H pass; bayesmeta 2 and RBesT 9 original FAIL rows retained; additional precision runs are a dated protocol deviation | report the FAILs; do not say "all comparisons passed" |
| 4 | Exported results are verified on import by recomputation | YES | F0–F9 rejected, G1/G2 accepted, Python 3.10–3.13, Linux browsers | add: does not prove authorship, provenance, original Stage C judgement, causal validity or transportability |
| 5 | Analyses run locally; no data leave the browser | YES (Linux browsers tested) | network and storage records | "in the Linux browsers tested"; aggregate data only |
| 6 | For one benchmark task the workflow required no analysis code (vs 58 lines in a validator-written equivalent R script) and no proportional increase in implementation burden | YES, narrowly | burden benchmark, protocol 2.4 criteria met | one task, one validator, engineering counts; also state that it needs more user-entered fields (123 vs 85) |
| 7 | KOTHA reduces analyst time, errors or cognitive burden / is more usable | NO | no human-participant study | — |
| 8 | KOTHA improves borrowing decisions / outperforms robust MAP | NO | Stage C criterion failed (0.4895 < 0.5); AE-1 unresolved | — |
| 9 | KOTHA is a new Bayesian method | NO | all components exist in RBesT, bayesmeta, bayesDP, SAMprior, NPP, ClinicalBayes | call it a decision/reporting workflow |
| 10 | First browser-based borrowing tool | NO | ClinicalBayes (Shiny) offers rMAP and power prior in a browser | — |
| 11 | Records estimand, provenance and a human design-credibility judgement separately from statistical conflict | YES | semantic audit items 1–4 | the software records, it does not judge |
| 12 | Works on Windows / macOS | NO | tested in a Linux environment only; native Windows 11 validation PENDING | say "tested in a Linux environment" |
| 13 | Accessible (WCAG conformant) | NO | partial scripted checks only; screen reader UNTESTED | may state which checks were done |
| 14 | Supports patient-level data | NO | aggregate only | — |
| 15 | Software is publicly available (URL/DOI) | NOT YET | not deployed, not published, licence pending author approval | only after an approved release |

JBS author instructions were not re-verified in S3-R (previous attempts returned HTTP 403); any software statement must also follow the journal's current data/code availability policy.
