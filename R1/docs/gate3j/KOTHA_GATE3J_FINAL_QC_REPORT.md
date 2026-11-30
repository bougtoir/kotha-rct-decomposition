# KOTHA Gate 3J — final pre-submission QC report

**Verdict: CONDITIONAL READY** — documents, numbers, references and builds pass; submission depends on four author items (affiliation/address, AI-use disclosure, research-mirror sync, portal-side instructions). AE-1 remains unresolved; acceptance is not assured. No submission was made.

Build commit for all documents: `52ee28f1d0960ec029475cba9b2e570f8f78d950` (branch devin/1795396430-kotha-s5l-licence, PR #861). Fixed QC order: 1 → 5.

## 1. Initial review
- Gate 3H base, S1–S5-L evidence and S5-P release reconciled (`docs/software_s5p/KOTHA_S5P_RELEASE_REPORT.md`, verdict RELEASE VERIFIED).
- Software statements limited to SUPPORTED/qualified rows (`docs/gate3i/KOTHA_GATE3I_CLAIM_EVIDENCE_TABLE.md`).
- Abstract 249 words (limit 250 in the stored JBS instructions); main text 8,836 words; 6 figures, 4 main tables; supplement unchanged in content.

## 2. Fabrication audit
- Every result number in the sources is a ledger key; unresolved keys stop the build. Scientific values: `results/numerical_ledger_R1.json` (869 entries, 291aca4a…); software values: `results/software_evaluation_ledger_R1.json` (39 entries, each with source file + SHA-256).
- Literal numbers left in the sources are section numbers, design constants (0.05, 0.3, 0.5, 80%, 95% …) or version numbers (Python 3.10–3.13), listed in `manuscript/out/manuscript_audit_R1.json`.
- URLs and DOIs checked live: GitHub repo, release, Pages, PyPI, TestPyPI (S5-P), DOI 10.5281/zenodo.24459449 via DataCite (findable). No DOI or URL is invented.
- Source-verification status unchanged from Gate 3H (CORONA and Mozaffarian full text; others abstract/secondary as stated in §4.4).

## 3. Reproducibility
- Fresh clones (autocrlf true and false) of commit 5a974531: engine 7b7d07f4…, ledger 291aca4a…, raw acquisition ledgers 258 match / 0 mismatch / 10 files not stored in git.
- In a fresh clone: `empirical_R1`, `design_illustration_R1`, `tables_R1`, `sim_summary_R1`, `two_worlds_R1`, `design_prospective_R1`, `stagec_summary_R1`, `mozaffarian_sensitivity_R1`, `gate3g_source_ledger_R1`, `numerical_ledger_R1` (ledger byte-identical), `figures_ms_R1` (all figure PNG/PDF byte-identical), `software_ledger_R1`, `build_ms_R1` (all five rendered documents byte-identical), `pptx_R1` (slide XML identical), `pytest` 6 passed. The two long simulations were not re-run (stored outputs; deterministic seeds verified in Gates 2A/3).
- Defect found and fixed: stale `tables/TableR1_1a_statin_inputs.*` label (see semantic audit); `run_all_R1.sh` lacked the Gate 3 and software-ledger steps (added).
- Public software reproduction: bougtoir/kotha fresh clone tests pass; Pages workflow rebuilt the released wheel byte for byte (S5-P).
- **Not done: public research reproduction.** `bougtoir/kotha-rct-decomposition` (`R1`) predates Gates 3H/3I (manuscript, build code and ledger file differ); syncing it requires the author's approval.

## 4. Consistency
- Section cross-references checked after adding §2.9 and §3.7 (one stale reference in §4.5 fixed); response and cover letter cite existing sections, figures and tables.
- References: 53 cited, 53 with DOI, all resolved (Crossref 51 + Röver 2020; DataCite 1); Chicago author-date, alphabetical; no uncited or ambiguous keys.
- Single-author voice: "we/our/us" = 0 in all rendered documents.
- DOCX: Times New Roman 12 pt black body, captions 10 pt, native OMML (manuscript 169 equations), line numbers in the manuscript, double spacing, 0 Markdown artefacts, 0 character-spacing hacks. Rendered to PDF with LibreOffice and inspected (manuscript 46 pages incl. tables/captions; new §2.9 p.16 and §3.7 p.24 render without clipping).
- Statistical engine, ledger and raw-data hashes as in §3.

## 5. Adversarial review
`KOTHA_GATE3J_ADVERSARIAL_REVIEW.md`: two open high-severity items are author actions (J8 research mirror, J9 AI-use disclosure); J2/J10 are disclosed limitations.

## JBS instructions
Live Taylor & Francis pages (instructions for authors, journal home) returned HTTP 403 (Cloudflare) on 2026-11-30 from this VM, by curl and by the session browser. The stored Wayback snapshot (2022-06-18, `data/raw/journal/`) gives: unstructured abstract ≤ 250 words, order title page → abstract → keywords → main text → acknowledgments → disclosure → references, T&F Chicago author-date, no word limit. Not verifiable here: revision vs new-submission route, article type, tracked-changes requirement, current AI policy wording, data/code statement format, portal fields. A tracked-changes file was not produced: the manuscript was rewritten in full, and the response lists each substantive change.

## Devin Review
PR #861: Devin Review ended "failed" without job ID or logs on every recent commit. Not counted as PASS.

## PRs (no merge; D2)
| PR | base ← head | Needed for submission? |
|---|---|---|
| #854 | master ← devin/1795301541-kotha-jbs-r1-gate2a | no |
| #855–#859 | stacked, each on the previous | no |
| #861 | devin/1795371100-kotha-software-s5 ← devin/1795396430-kotha-s5l-licence (all Gate 3I/3J work) | no |
Merge is only needed to consolidate history on master (order #854 → #861); not required for release or submission.
