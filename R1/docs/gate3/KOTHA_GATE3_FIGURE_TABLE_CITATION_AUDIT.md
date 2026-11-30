# KOTHA Gate 3 — Figure, table and citation audit

Automated: `R1/code/audit_ms_R1.py` (output `R1/results/gate3_audit_ms.json`), `R1/code/audit_docs_R1.py`.

| Check | Result |
|---|---|
| Main figures cited in order / captions | 1–6 / 1–6 |
| Main tables cited in order | 1–4 |
| Supplementary tables cited in main text in order | S1–S17 in order (S6 cited as pair S5–S6); never-cited: none |
| Supplementary figures | S1–S4 cited; none uncited |
| References | 49 cited, 49 with DOI, sorted; Lipsitch 2010 (negative controls) added with Crossref record |
| Numerical ledger | 836 entries; regeneration identical |
| DOCX | Times New Roman 12 pt; double spacing; line numbers in manuscript; 167 native OMML objects in manuscript; 0 runs with newline; 0 Markdown artefacts |

## Gate 3 fixes
- New Table 4 (Stage C), Figure 6 (Stage C), Supp. Tables S10 (two-world), S12 (Stage C verdicts), S15–S16 (worked design); supplementary tables renumbered so first mentions are sequential.
- Table 3 note pointed to S10 for CE verdicts; corrected to S9.
- Supp. Fig. S2: panel titles shortened and wrapped (crowding), x tick labels split over three lines, publication-year axis integer ticks.
- Forest plot: log x-axis 0.25–2.6 so no study interval is truncated (clipping).
- Figure 1: external-evidence box now names negative controls and case mix within Stage C; arrows: RCT evidence → B, external evidence → C → D.
- Power curves: y-axis −2 to 105% so curves at 100% are not clipped (reviewer comment 9).
- Simulation figure caption checked against panels (reviewer comment 10).
- Event-rate ratio: numerator, denominator and event definition stated in 3.2.

## Manual checks
Captions read against rendered PNGs for Figures 1–6 and S2. Individual figure files (PNG 300 dpi + PDF) in `R1/manuscript/figures/`; editable PPTX contains 10 figures.

## Citation ecology
Core methods citations (power prior, NPP, robust MAP, prior-data conflict, OIS/TSA, transportability, GRADE, ROBINS-I, negative controls) are statistical/biopharmaceutical literature appropriate for JBS. No citation supports a claim beyond its content as checked at abstract level.
