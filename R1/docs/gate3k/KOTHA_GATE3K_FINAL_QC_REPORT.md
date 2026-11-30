# KOTHA Gate 3K — final submission clearance QC

**Verdict: CONDITIONAL READY — AUTHOR ACTIONS ONLY.** Public evidence, public reproduction and the major QC steps are complete. Remaining items are author confirmations (title page, AI-use declaration and JBS AI rules, portal fields). AE-1 remains scientifically unresolved; acceptance is not assured. Nothing was submitted; no PR was merged (D2).

## 1. Initial review
- Gate 3J package re-read against the Gate 3K prompt. Gate 3J open items J8 (mirror) and J4 residual (13 rows private) are closed by the public mirror and `R1/evidence/software_validation/`; J9 (AI disclosure) is drafted and awaits the author.
- Abstract 249 words; main text 8,653 words (python-docx body paragraphs, Introduction to before Acknowledgments; Gate 3J counted 8,836 with a different method); 6 figures, 4 main tables, 17 supplementary tables, 4 supplementary figures.

## 2. Fabrication and hard-coded number audit
- Every result number comes from `results/numerical_ledger_R1.json` (869, `291aca4a…`) or `results/software_evaluation_ledger_R1.json` (39, `a716c07d…`); unresolved keys stop the build. Remaining literals are design constants, section and version numbers (`manuscript/out/manuscript_audit_R1.json`).
- New URLs/identifiers checked live: mirror repository, tags v1/v2 and their commits (GitHub API records in `data/raw/github/`); software DOI 10.5281/zenodo.24459449 (DataCite findable, S5-P). No placeholder URL appears in the rendered documents; tag v3 is the name the author creates after the final sync (verification recorded in the handoff).
- AI-use statement contains no invented tool version, model or human review: those are bracketed author confirmations.

## 3. Reproducibility audit
See `KOTHA_GATE3K_REPRODUCTION_REPORT.md`: anonymous clone of tag v2 reproduces ledgers and all data outputs byte for byte, documents semantically; full recomputation of the long simulations reproduces the raw outputs exactly.

## 4. Semantic consistency audit
- Data availability (mirror URL, tag, `R1/run_all_R1.sh`, `R1/evidence/software_validation`, DOI), §2.9, §3.7, Discussion, AE-1 response and cover letter agree on: 4,477 comparisons, 13 out of tolerance, burden counts from one task and one validator, no user study, no net benefit over robust MAP, Stage C beneficial-borrowing guard failed (ledger 0.4895, printed 0.490 < 0.5).
- Corrected in Gate 3K: the response said "the software makes the protocol easier to apply"; replaced by an engineering-count statement (no usability claim).
- Rendered-text scans: "we/our/us" 0; "outperform/superior" 0; "first web/browser tool" 0; claims of reduced time/errors/cognitive load 0 (one negated statement in the response).

## 5. Citation ecology and cross-references
- 53 references, all cited, all with DOI (Crossref 51, Röver 2020, DataCite 1). Comparator software is cited (RBesT, bayesmeta, metafor) alongside the robust MAP, power prior, commensurate prior and dynamic borrowing literature, including work unfavourable to borrowing (Viele 2014).
- Figures 1–6 and Tables 1–4 first cited in order; all supplementary tables and figures cited; no uncited captions (`manuscript_audit_R1.json`).

## 6. DOCX rendering/style audit
- LibreOffice PDF render of the manuscript checked on the new pages (Data availability p. 31, AI declaration p. 30/31): no clipping; URLs and tag on one line each. Times New Roman 12 pt, double spacing, line numbers, native OMML equations, no Markdown artefacts (`audit_docs_R1.py`).

## 7. Adversarial AE-1 review
`KOTHA_GATE3K_ADVERSARIAL_REVIEW.md`.

## 8. FAIL and UNTESTED accounting
| Area | FAIL | UNTESTED / not done |
|---|---|---|
| Numerical comparisons (S5) | 13 of 4,477 (RBesT τ = 0 weights 9, bayesmeta 2, adaptive quadrature 2) | — |
| Linux platform matrix (S3-R, 116 checks) | 0 | screen reader; native zoom/high contrast/forced colours; Windows 11 (pending) |
| Windows Server 2022, earlier version (S3-W, 70 checks) | 8 (CRLF engine hash, frozen-engine test, 4 CLI UnicodeEncodeError, Pyodide download TLS, web build path keys) — repaired in S4, repairs not re-tested natively on Windows | 6 (PowerShell 7, download-warning UI ×2, screenshots, budget confirmation, Windows 11) |
| Other | — | macOS; real mobile devices (emulation only); human usability; live public-service behaviour beyond the 46-item Linux Chrome smoke test; F10 (consistently recomputed Stage C edit without the original job file) |

## 9. AI-use disclosure status
Draft in the manuscript, title page and `KOTHA_GATE3K_AI_USE_DISCLOSURE_DRAFT.md`, based on the saved Taylor & Francis AI policy and authorship pages (HTTP 200, 2026-11-30). Open: Devin version/model identifier, other AI tools, author review and terms-of-use confirmation, and whether JBS restricts AI use beyond language editing (JBS instructions page: HTTP 403 from this VM). T&F policy says authors should not submit work in which AI replaced core author responsibilities, such as text or code generation without rigorous revision; the author must be able to confirm that revision before submitting.

## 10. Public-mirror and portal limitations
- The mirror is rewritten as a single commit at each sync; only tags are stable. Tags v1 (superseded) and v2 remain; the manuscript cites v3.
- 14 non-evidence files contain local VM paths (no credentials).
- Portal-side requirements (revision route, article type, tracked changes, data/code fields, COI/funding fields) could not be verified (HTTP 403); left to the author.
- Devin Review on PR #861 ends "failed" without job ID or logs; not counted as PASS.
