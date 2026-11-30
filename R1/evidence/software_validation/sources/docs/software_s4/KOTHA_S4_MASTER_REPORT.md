# KOTHA Software Gate S4 — master report

**S4 verdict: RELEASE CANDIDATE 0.2.0rc1 PREPARED — NOT PUBLISHED; PUBLICATION REQUIRES AUTHOR APPROVAL.**
**Windows: `WINDOWS REPAIR NOT NATIVELY RE-TESTED`; Windows 11 UNTESTED.**
**S3-W: CLOSED WITH EXPLICIT LIMITATIONS (not PASS); original BLOCKED verdict and FAIL/UNTESTED rows preserved.**

| Item | Value |
|---|---|
| Branch | `devin/1795351152-kotha-software-s4` (base `1bbb8c3c4`, PR #857 HEAD) |
| Final tested code/config commit | `a6c159acb9fd33a965a18b705bc2ade74450523b` |
| Full QC commit | `d36af1b707cd6862c165580c70a9c17186bb1bb0` (a6c159acb adds docs and `.gitattributes` only) |
| Proposed version | 0.2.0rc1 (unpublished) |
| Frozen engine SHA-256 | `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef` (unchanged) |
| Numerical ledger SHA-256 | `291aca4a0d47deeaa82304d80fa8e13103315097b8aac958cb1de12a50edcdf0`, 869 entries, byte-identical |
| Stage C rules, tolerances | unchanged |
| AE-1 | unresolved (Stage C beneficial-borrowing criterion 0.4895 < 0.5) |
| Platform of S4 testing | Linux only |

## 1. Repairs (S3-W defects)

LF attributes for hash-sensitive files; byte-for-byte checkout of raw acquisitions; safe console output under cp1252; UTF-8 BOM accepted with identical hash; POSIX manifest/ZIP keys; verified `--runtime-dir` without disabling TLS; NTFS sparse-checkout procedure documented. Details: `KOTHA_S4_S3W_CLOSURE_AND_DEFECT_MATRIX.md`, `KOTHA_S4_SEMANTIC_CODE_AUDIT.md`.

## 2. QC summary (Linux)

- Fresh clones with `core.autocrlf=true` and `false`: engine and ledger hashes correct; base commit reproduces the S3-W drift; raw-ledger SHA-256 155/155 after the fix (57 mismatches before).
- Python 3.10–3.13 × wheel/sdist: install, 61 package + 4 build tests, CLI run/verify/report, F0–F9 rejected (exit 3), F10 accepted without job / rejected with job, G1/G2 accepted, missing file and bad JSON exit 2 without traceback, cp1252 Japanese-path run exit 0, BOM job valid.
- Chrome 156, Edge 158, Firefox 159, WebKit 27.2, Pixel 7 and iPhone 13 emulations: 11/11 cases; F0–F9 REJECTED; only same-origin GET; storage empty; 0 console errors.
- Numerical: 4,477 comparisons; web vs R1 ≤ 2.0e-15; the same 13 FAIL rows as S3-R (RBesT 9, bayesmeta 2, N5 τ-truncation 2), tolerances unchanged.
- Final commit: wheel/sdist rebuilt with `build.py --runtime-dir`, `twine check` PASSED, smoke test VERIFIED, verbose pytest 61 + 4 passed.

Details: `KOTHA_S4_CROSS_PLATFORM_AND_NUMERICAL_QC.md`.

## 3. Privacy, security, licences

Same-origin only, no storage, CSP `connect-src 'self'`, no secrets/private documents in artefacts. Pyodide 0.26.4: MPL-2.0 per repository LICENSE and upstream correction of the Apache-2.0 metadata field (evidence persisted with SHA-256); residuals recorded. KOTHA MIT licence: proposed, not approved. PyPI/TestPyPI `kotha` and `bougtoir/kotha`: not taken at check time; nothing created. Details: `KOTHA_S4_PRIVACY_SECURITY_AND_LICENSE_AUDIT.md`.

## 4. Limitations

1. S4 repairs not natively re-tested on Windows; Windows 11 and macOS untested.
2. Full browser and multi-Python matrix ran on d36af1b70, not repeated on a6c159acb (docs/attributes-only delta).
3. F10: consistent re-runs after editing the embedded Stage C are detectable only with an independent original job.
4. Hash agreement does not establish authorship, provenance, numerical correctness of inputs, causal validity, transportability or the original Stage C judgement.
5. Aggregate data only; no human-usability evidence; accessibility checks scripted only.
6. `pyodide.asm.wasm` not licence-audited per component.
7. Devin Review on earlier PR #857 commits failed without logs; not counted as a pass.

## 5. Not done (prohibited without approval)

No merge, public sync, new public repository, GitHub Pages deployment, PyPI/TestPyPI upload, Zenodo release, JBS submission or manuscript revision.

## 6. Documents

`KOTHA_S4_S3W_CLOSURE_AND_DEFECT_MATRIX.md`, `KOTHA_S4_CROSS_PLATFORM_AND_NUMERICAL_QC.md`, `KOTHA_S4_SEMANTIC_CODE_AUDIT.md`, `KOTHA_S4_PRIVACY_SECURITY_AND_LICENSE_AUDIT.md`, `KOTHA_S4_RELEASE_CANDIDATE_CHECKLIST.md`, `KOTHA_S4_JBS_CLAIM_EVIDENCE_MATRIX.md`, `KOTHA_S4_ADVERSARIAL_REVIEW.md`, `KOTHA_S4_FINAL_HANDOFF.txt`, `KOTHA_S4_USER_INSTRUCTIONS.md`, `evidence/`, `S4_CHECKSUMS.sha256`.
