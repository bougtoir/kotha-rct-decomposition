# KOTHA Gate 3E — Citation, figure and format audit

## Journal instructions (not verified as current)

| Source | Result (2026-11-22T02:05Z) |
|---|---|
| JBS instructions for authors (tandfonline.com, lbps20) | HTTP 403 |
| Submission portal rp.tandfonline.com/submission/create?journalCode=LBPS | HTTP 404 to unauthenticated request |
| T&F Author Services (general) | HTTP 200 |
| Wayback 2022-06-18 JBS instructions (stored `data/raw/journal/`) | abstract ≤ 250 words, unstructured; order title page → abstract → keywords → main text → acknowledgments → disclosure → references; T&F US Chicago (B) author–date style; no word limit stated in the snapshot |

Current journal-specific requirements, article type, revision vs new-submission route, and tracked-changes requirement **could not be verified**. The decision letter says the revised manuscript must be resubmitted via the portal and may be treated as a new submission if delayed; it does not state the route for an extensively rewritten paper. Author must confirm in the portal (screenshot of the article-type and file-type menu would suffice).

## Manuscript format (DOCX inspection)

| Check | Result |
|---|---|
| Body font | Times New Roman 12 pt, black; captions 10 pt; double spacing; line numbers (manuscript) |
| Native OMML equations | 169 (manuscript), 5 (response), 2 (supplement) |
| Character-spacing hacks (`w:spacing w:val`) | 0 in all DOCX |
| Markdown remnants (`**`, `{{`, `[@`, `$\`) | 0 in all DOCX |
| Abstract | 249 words, unstructured, no references |
| Main-text word count | 7,076 (title page) |
| Title page | affiliation and postal address still `[AUTHOR TO CONFIRM]` |

## References

50 cited keys, 50 reference entries, 50 Crossref DOIs resolved, 0 uncited; reference list alphabetical (author–date). New: Lorgelly et al. 2010 (doi 10.1093/eurjhf/hfp172), Crossref record stored. Author-name overrides (5) documented in `build_audit_R1.json`.

## Figures and tables

| Item | Result |
|---|---|
| Main figures 1–6, tables 1–4 | cited in numeric order in main text |
| Supplementary tables S1–S17, figures S1–S4 | all cited in main text; within the supplement, S4 (scale audit) is cited in Section S3 before S2/S3 tables appear (topic order) — minor |
| Figure 1 | External evidence → C, RCT evidence → B, chain A→F; no orphan arrows |
| Figure 2 | power axis 0–100%, all curves visible (Comment 9) |
| Figure 3 | forest plots; no interval truncated; HR and OR on separate panels with scale labelled |
| Figure 6 | caption (A borrowing frequency, B RMSE in valid scenarios) matches panels (Comment 10) |
| Individual figure files | PNG + PDF for Figures 1–6, S1–S4; editable PPTX |
| Figures regenerated in Gate 3E | no (hashes equal Gate 3 handoff) |
