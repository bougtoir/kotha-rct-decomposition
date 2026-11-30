# KOTHA Gate 3I — claim/evidence table for the software text

Status vocabulary from `docs/software_s5/KOTHA_S5_JBS_CLAIM_EVIDENCE_MATRIX.md`; only SUPPORTED rows are stated as findings, PARTIAL rows only with their qualifier, NOT SUPPORTED rows only as negative statements.

| Manuscript sentence (location) | Matrix row | Status | Evidence | Scope wording used |
|---|---|---|---|---|
| Same engine in browser and Python package (§2.9) | 1, 3 | SUPPORTED | engine SHA-256 identical in wheel, web build, R1 code | — |
| Package and browser reproduce the article values (§3.7) | 1 | SUPPORTED | web vs R1 CSV 1,320/1,320; web vs CPython 66/66; H401 1,331/1,331 | "on Linux" |
| Independent R implementations did not agree in every comparison (§2.8 removed, §3.7) | 2 | PARTIAL | metafor 33/33; bayesmeta 130/132; RBesT 255/264; Hquad 1,329/1,331 | all 13 FAIL rows reported |
| τ = 2 truncation explains the adaptive-quadrature rows (§3.7) | 2 | SUPPORTED for Hquad only | N5_extreme rows; no explanation claimed for bayesmeta/RBesT rows | — |
| Runs in browser and as package; Python 3.10–3.13; six Linux browser profiles incl. two emulated mobile (§3.7) | 3 | SUPPORTED | S4/S5 platform matrices | "emulated" |
| Earlier version on Windows Server 2022; fixes not re-tested; Windows 11/macOS not tested (§3.7) | 4, 5 | PARTIAL / UNTESTED | S3-W, S4 | stated as limits |
| No analysis code vs 58 lines; more fields 123 vs 85 vs 70; outputs 3/15 (§3.7, response, CL) | 6 | SUPPORTED (engineering measure) | S3-R burden benchmark, protocol committed 2026-11-22 07:13 UTC | one task, one validator, no participants |
| Time, effort, errors, usability not claimed (§2.9, §3.7, §4.3, response, CL) | 7 | NOT SUPPORTED → stated negatively | no human study | — |
| No net benefit over robust MAP; concern open (§4.1, §4.3, response, CL) | 8 | NOT SUPPORTED → negative finding kept | Stage C 0.4895 < 0.5 | — |
| Decision/reporting workflow, not a new estimator (§1, §2.9) | 9 | SUPPORTED | — | — |
| Edited files rejected except consistently recomputed Stage C edit without job (§3.7) | 10 | SUPPORTED with limit | F0–F9 / F10 | hashes do not show authorship or causal validity |
| No analysis data sent; nothing stored (§3.7) | 11 | SUPPORTED for tested scope | S5 browser matrix; live-site smoke 46/46, 100 same-origin GETs | "in the browsers tested … not for every browser or deployment" |
| Accessibility | 12 | NOT SUPPORTED | — | not mentioned |
| Public availability, URLs, DOI (§2.8, Data availability, CL) | 13 | SUPPORTED (S5-P) | `docs/software_s5p/KOTHA_S5P_RELEASE_REPORT.md`; DataCite record | — |
| MIT for KOTHA code; third-party licences retained (Data availability) | 14 | SUPPORTED (card A) | S5-L decision record | — |
| First browser borrowing tool / novelty of browser use | — | NOT SUPPORTED (ClinicalBayes) | S3-R competitor check | not claimed |
| Comparison with psborrow2, hdbayes | — | UNVERIFIED (not installed) | S3-R competitor check | not mentioned |
