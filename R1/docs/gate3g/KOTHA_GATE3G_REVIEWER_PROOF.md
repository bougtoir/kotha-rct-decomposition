# Gate 3G — Reviewer proof

Two separate judgements per row: whether the **response's claims are supported** by the manuscript and evidence, and whether the **reviewer's concern is resolved**. A row is not marked supported because a limitation is mentioned.

Scale: SUPPORTED / SUPPORTED WITH LIMITATIONS / NOT SUPPORTED. MS = manuscript section; RL = response letter.

| # | Concern | Manuscript location and evidence | Response claim | Concern resolved? |
|---|---|---|---|---|
| R1 | Conclusions depend on aggregate data, model and discount | MS 2.1, 2.2 D/E, 3.2–3.4, Table 3, Figures 4–5, Supp S10; Gate 3F Mozaffarian sensitivity and Gate 3G CORONA/GISSI-HF estimand note (MS 2.4, Supp S2) | SUPPORTED | SUPPORTED WITH LIMITATIONS — dependence is quantified, not removed |
| R2 | "Nice work" | RL acknowledges; notes conclusions changed | SUPPORTED | SUPPORTED |
| AE-1 | Benefit over current Bayesian approaches unclear | MS 3.3, 3.5, 4.1, 4.3; Tables 3–4; Figure 6; robust MAP + same screen comparator | SUPPORTED (RL states no net benefit was shown) | **NOT SUPPORTED** — the requested benefit was tested and not found; the response says so rather than claiming it |
| AE-2 | Readability, uncommon wording | Coined terms removed; plain-language parameter paragraph (2.1); single-author voice | SUPPORTED | SUPPORTED WITH LIMITATIONS — needs the author's read |
| 1 | Compliance and propensity | MS 2.1 mechanism list and estimand; 2.2 C; 2.4 Mozaffarian as-treated vs ITT, CORONA modified ITT unadjusted vs GISSI-HF all-randomized adjusted (Gate 3G); 4.4 | SUPPORTED | SUPPORTED WITH LIMITATIONS — patient-level adjustment impossible with aggregate data |
| 2 | Single optimal α linking K and T | MS 2.2 D: \(\alpha^*=V_E/(V_E+\beta^2)\), β unidentified; robust MAP w = 0.5 prespecified as primary; fixed α as sensitivity; 3.4 tipping points | SUPPORTED | SUPPORTED WITH LIMITATIONS — a justified refusal of a unique α, not an optimal α |
| 3 | Example of a future study | MS 2.7, 3.6 (labelled hypothetical); Supp S15–S16 | SUPPORTED | SUPPORTED |
| 4 | OIS/TSA in the main paper | MS 2.2 Stage B formulas; values in 3.1 and 3.2 (RL location corrected in Gate 3E) | SUPPORTED | SUPPORTED |
| 5 | Misplaced sentence, Introduction ¶2 | DOCX regenerated; Markdown artefacts 0 | SUPPORTED | SUPPORTED |
| 6 | Figure 1: observational MA → Module T | Figure 1: external evidence → Stage C → Stage D | SUPPORTED | SUPPORTED |
| 7 | Garbled Module T sentence | MS 2.3 rewritten | SUPPORTED | SUPPORTED |
| 8 | Event-rate ratio: which events | MS 3.2: all-cause deaths in both arms / (N × follow-up), approximate, noncausal | SUPPORTED | SUPPORTED |
| 9 | Figure 3 y-axis | Figures 2–3 axes complete | SUPPORTED | SUPPORTED |
| 10 | Figure 6 caption | Figure 4 caption matches panels; Figure 6 (A borrowing frequency, B RMSE) matches image | SUPPORTED | SUPPORTED |

Response claims: 14 SUPPORTED, 0 NOT SUPPORTED. Concerns: 8 SUPPORTED, 5 SUPPORTED WITH LIMITATIONS, 1 NOT SUPPORTED (AE-1).

Specific items rechecked in Gate 3G:
- Structural information deficiency vs estimand mismatch: MS 2.1 separates low event rates and underrepresentation (information) from nonadherence/treatment switching (estimand) and confounding (bias); MS 2.4 applies this to Mozaffarian.
- K → T logic: Stage B (information) and C (credibility) gate Stage D (robust MAP borrowing); MS 2.2, Figure 1.
- No fictitious optimal α: MS 2.2 D.
- Prospective design example: MS 3.6, labelled illustrative.
- OIS/TSA and event-rate ratio definitions: MS 2.2 Stage B, 3.2.
- Figure 1 flow, Figure 3 scale, Figure 6 panels: checked against the PNGs in Gate 3E; figures are byte-identical in Gate 3F and Gate 3G (no figure file changed).
- Alpha: MS 2.2 D gives \(\alpha^*=V_E/(V_E+\beta^2)\) only as an illustration of why a unique α is not identified (β unknown); no universally optimal α is claimed. Checked against `code/kotha_borrow.py` (normal–normal random-effects synthesis, HalfNormal(0.5) τ prior, robust MAP w = 0.5 with vague N(m_E, 2²)).
- Event-rate ratio (Comment 8): numerator = all-cause deaths in both arms; denominator = N × median follow-up; CORONA inputs 728 + 759 deaths, 5,011 patients, 32.8 months, now confirmed against the primary full text.
- MAGIC (eligibility): included in the 22-trial Li 2007 set; unchanged.
- Prospective example: MS 3.6 still labelled hypothetical and not a validated design method.

Gate 3G change to this table: none of the 14 judgements changed. AE-1 remains NOT SUPPORTED as a resolved concern.
