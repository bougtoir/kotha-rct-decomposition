# KOTHA S4 — JBS claim–evidence matrix

Supersedes the platform and availability rows of `docs/software_s3_repair/KOTHA_S3R_JBS_CLAIM_ELIGIBILITY.md`; the other rows are carried forward unchanged. The manuscript was not revised in S4.

| # | Candidate claim | Eligible? | Evidence | Required wording |
|---|---|---|---|---|
| 1 | Analyses are implemented in one frozen engine used by the browser app and the Python package | YES | engine SHA-256 `7b7d07f4…a2e7ef` identical in all artefacts; 869-entry ledger byte-identical | — |
| 2 | Browser results agree with the published R1 results | YES | 6 Linux browser profiles, max abs diff 2.0e-15 | state tolerance and that browsers were tested on Linux |
| 3 | Independent references agree within prespecified tolerances | PARTIAL | REF-H401 1331/1331; bayesmeta 2 and RBesT 9 FAIL rows retained; N5 2 FAIL rows (τ truncated at 2) | report the FAIL rows and the τ truncation |
| 4 | Imported results are verified by recomputation | YES | F0–F9 rejected in CLI (Python 3.10–3.13) and 6 browser profiles | add: does not prove authorship, provenance, the original Stage C judgement or causal validity; F10 limitation |
| 5 | Analyses run locally; no data leave the browser | YES, scoped | S4 Linux browsers; S3-W Chrome/Edge on Windows Server 2022 (0.1.0) | "in the browsers tested"; aggregate data only |
| 6 | Tested platforms | YES, scoped | Linux (S3-R, S4, 0.2.0rc1); Windows Server 2022 21H2 native (S3-W, 0.1.0, with the defects that S4 repaired; repairs not natively re-tested) | "tested on Linux and on Windows Server 2022 (pre-repair version)"; **do not** say Windows 11 or macOS |
| 7 | Works on Windows 11 / macOS | NO | not tested | — |
| 8 | Reduces analyst time, errors or cognitive burden / more usable | NO | no human-participant study | — |
| 9 | Improves borrowing decisions / outperforms robust MAP | NO | Stage C criterion not met (0.4895 < 0.5); AE-1 unresolved | — |
| 10 | New Bayesian method | NO | components exist in RBesT, bayesmeta, bayesDP, SAMprior, NPP, ClinicalBayes | "decision/reporting workflow" |
| 11 | First browser-based borrowing tool | NO | ClinicalBayes (Shiny) | — |
| 12 | Records estimand, provenance and a human design-credibility judgement separately from statistical conflict | YES | semantic audit | the software records; it does not judge |
| 13 | Accessible / WCAG conformant | NO | scripted checks only | may list the checks done |
| 14 | Supports patient-level data | NO | aggregate only | — |
| 15 | Publicly available (URL/DOI/PyPI) | NOT YET | release candidate only; nothing published | only after approved release; give version 0.2.0rc1 or the final version actually published |
| 16 | One benchmark task needed no analysis code | YES, narrowly (from S3-R) | engineering count, not a burden measurement | must not be presented as reduced burden |
