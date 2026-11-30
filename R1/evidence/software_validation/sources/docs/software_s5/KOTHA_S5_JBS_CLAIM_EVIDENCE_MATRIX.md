# KOTHA S5 — Claim/evidence matrix for a possible later JBS software statement (Gate 3I)

No JBS material was edited in S5. "SUPPORTED" means the wording may be used only with the stated scope; it does not authorise the statement (approval card H).

| # | Domain | Candidate claim | Status | Evidence | Required scope wording |
|---|---|---|---|---|---|
| 1 | Numerical reproducibility | Package and web app reproduce the R1 article values from one frozen engine | SUPPORTED | Web vs R1 CSV 1,320/1,320 (max 1.998e-15); package vs hand/reference H401 1,331/1,331; S5 staged build matrix (this gate) | "on Linux; engine SHA-256 7b7d07f4…" |
| 2 | Numerical reproducibility | Results agree with independent R packages | PARTIAL | metafor 33/33; bayesmeta 130 PASS/2 FAIL; RBesT robust-MAP weights 255 PASS/9 FAIL; Hquad 1,329/2 FAIL (τ grid truncated at 2) | must report the 13 FAIL rows; not "agrees with" unqualified |
| 3 | Implementation feasibility | The workflow runs in a browser without installation and as a local Python package | SUPPORTED | 6 browser profiles on Linux (S4, S5); Python 3.10–3.13 wheel+sdist ×8 | "tested on Linux browsers and emulated mobile profiles" |
| 4 | Implementation feasibility | Runs on Windows | PARTIAL | 0.1.0 native Windows Server 2022 (S3-W: 55 PASS/8 FAIL/5 UNTESTED); 0.2.0rc1 fixes not re-run natively | "Windows Server 2022 (earlier version)"; never "Windows 11" |
| 5 | Implementation feasibility | Runs on macOS | UNTESTED | none | do not state |
| 6 | Code-writing burden | Users write 0 analysis-code lines (manual equivalent 58 lines) | SUPPORTED (engineering measure) | S3-R burden protocol | must state KOTHA requires 123 input fields vs 85 manual and 70 basic Bayesian |
| 7 | Human usability / time / errors | KOTHA reduces user burden, time or errors | NOT SUPPORTED | no human-participant study | do not state |
| 8 | Scientific borrowing benefit | KOTHA improves decisions over robust MAP | NOT SUPPORTED (contradicted) | Gate 2A/3E: no net decision advantage over robust MAP + same screen; Stage C criterion 0.4895 < 0.5 | state the negative finding |
| 9 | Scientific scope | KOTHA is a decision/reporting workflow, not a new estimator | SUPPORTED | engine = normal-normal RE + standard borrowing methods | — |
| 10 | Verification | Edited or inconsistent result files are rejected | SUPPORTED with limit | F0–F9 rejected in CLI and 6 browsers; F10 detectable only with the original job | must state F10 limit and that hashes do not show authorship/provenance |
| 11 | Privacy | Web app sends no analysis data to a server | SUPPORTED for the code as released | static scan + browser network logs (same-origin GET only), CSP `default-src 'self'` | not a guarantee for every deployment/browser; aggregate data only |
| 12 | Accessibility | Accessible / WCAG compliant | NOT SUPPORTED | automated axe-style checks only; screen reader, native zoom, high contrast untested | at most "automated checks found no contrast/name violations" |
| 13 | Availability | Publicly available at GitHub/PyPI/Zenodo with DOI | NOT YET TRUE | nothing published | only after card C/E/F/G and independent check |
| 14 | Licence | MIT licensed | PENDING | card A | only after card A = YES |
