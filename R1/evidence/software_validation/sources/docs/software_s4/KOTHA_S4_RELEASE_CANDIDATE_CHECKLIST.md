# KOTHA S4 — release candidate checklist (0.2.0rc1)

**Proposed version 0.2.0rc1 is a release candidate. It is NOT published.** No merge, public sync, public repository, GitHub Pages deployment, PyPI/TestPyPI upload, Zenodo release or JBS submission has been made.

| # | Requirement | Status | Evidence |
|---|---|---|---|
| 1 | Static, desktop-first web app on Pyodide with the frozen engine, GitHub Pages compatible (relative paths, no server code) | DONE (built, not deployed) | fresh-clone build: 31 files, 79,196,439 bytes, engine `7b7d07f4…` |
| 2 | pip-installable package: API, CLI (`kotha`), local runner | DONE | Python 3.10–3.13 wheel+sdist matrix |
| 3 | Web → local JSON job → CLI → JSON result → Web import | DONE (Linux; Windows Server 2022 for 0.1.0) | S3-R/S4 browser imports; S3-W round trip |
| 4 | RCT-only results first | DONE | UI/report unchanged |
| 5 | Source and estimand provenance; human Stage C separate from statistical conflict | DONE | semantic audit |
| 6 | Conditional borrowing, sensitivity results, machine-readable audit report | DONE | `kotha report`, result JSON |
| 7 | One authoritative versioned job/result schema | DONE | `kotha-job-1.0.json`, `kotha-result-1.0.json` |
| 8 | Deterministic canonicalisation | DONE | `input_hash` equal across OS/Python/BOM |
| 9 | Rejection of version mismatch, missing metadata, duplicate labels, corrupted data, forged results, unrelated-job imports | DONE | F0–F9 rejected; version mismatch exit 3; tests `test_missing_metadata_rejected`, `test_result_from_unrelated_job_rejected`, duplicate-label and corrupted-file tests |
| 10 | VERIFIED only after frozen-engine recomputation; integrity/recomputation separate from origin authenticity; F10 limitation stated | DONE | three verification layers |
| 11 | Not described as an automatic causal-validity check | DONE | overclaim review |
| 12 | Aggregate data only; no analytics/uploads/telemetry/analysis API | DONE (browsers tested on Linux; Windows Server 2022 for 0.1.0) | privacy audit |
| 13 | Windows repairs (LF, console, manifest, runtime dir, BOM, NTFS doc) | DONE on Linux; **WINDOWS REPAIR NOT NATIVELY RE-TESTED** | S3-W closure matrix |
| 14 | Frozen engine and 869-entry ledger byte-identical | DONE | QC §2 |
| 15 | Original reference FAIL rows retained (bayesmeta 2, RBesT 9, N5 τ-truncation 2) | DONE | QC §5 |
| 16 | Wheel/sdist from clean checkout; `twine check` | DONE | twine 6.1.0 PASSED |
| 17 | Pinned dependencies | PARTIAL: runtime requirements are lower bounds (`numpy>=1.24`, `scipy>=1.10`); the resolved versions per Python are recorded in the matrix; the web build pins Pyodide 0.26.4 (NumPy 1.26.4, SciPy 1.12.0) by SHA-256 | matrix.csv |
| 18 | CHANGELOG, README, CITATION.cff, INSTALL_WINDOWS, PRIVACY, NOTICES | DONE | `kotha_pkg/`, `webapp/third_party/` |
| 19 | Checksums | DONE | `S4_CHECKSUMS.sha256`; artefact hashes below |
| 20 | Third-party licence review | DONE with residuals (Pyodide 0.26.4 metadata; `pyodide.asm.wasm` not audited per component) | licence audit |
| 21 | KOTHA licence (MIT) | **AUTHOR DECISION PENDING** | — |
| 22 | Name availability (PyPI, TestPyPI, `bougtoir/kotha`) | CHECKED, nothing created | licence audit §5 |
| 23 | Windows 11 | **UNTESTED** | — |
| 24 | Screen reader, native zoom, high contrast | **UNTESTED** | — |
| 25 | Human usability / burden | NOT EVALUATED (no human-participant study) | — |

## Artefacts (built from the fresh autocrlf=true clone of a6c159acb, not uploaded)

See `evidence/release_candidate_artifacts.sha256`.

## Publication operations still requiring author approval

1. Licence for KOTHA code (MIT proposed) and acceptance of third-party licence residuals.
2. Public repository name and creation (topic-only name, no journal name; `bougtoir/kotha` is free).
3. Merge of PR stack #854–#857 (+ S4 commits).
4. GitHub Pages deployment.
5. PyPI/TestPyPI upload.
6. Zenodo/DOI release.
7. Any software statement in the JBS revision.
