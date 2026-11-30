# KOTHA R1 — Reviewer Comment → Evidence Map (Gate 2A)

Comment IDs follow the Gate 1 matrix (`KOTHA_REVIEWER_COMMENT_MATRIX.md`). "Evidence" points to R1 files. Manuscript text is written in Gate 2B.

| ID | Comment (short) | R1 scientific action | Evidence (file) | Status |
|---|---|---|---|---|
| R1 | Conclusions uncertain; depend on aggregate data, assumptions, discounting parameter | Discounting is no longer fixed: robust MAP is primary, NPP is the comparator, α grid + tipping-point α are reported, and both RE and CE RCT models are shown. Limitations of aggregate data are stated (U-c non-identifiability) | Method Selection; Table R1_2; Fig. 5 R1; Simulation Results §2 | Evidence ready |
| R2 | "Nice work" | Thank | — | — |
| AE1 | Framework complex | Three modules + neologisms replaced by six stages A–F built on standard terms (estimand, information size, indirectness, prior–data conflict) | Estimand & Relevance doc; Fig. 1 R1 | Evidence ready; prose in 2B |
| AE2 | Benefit over existing Bayesian approaches unclear | Head-to-head comparison against fixed-α PP, NPP, robust MAP and always-borrow in a prespecified 66-scenario simulation. **Result: no superiority of KOTHA over robust MAP.** Value restated as protective decision workflow | Simulation Results; Incremental Value | Evidence ready (outcome is unfavourable to the original claim) |
| AE3 | Difficult to read | Gate 2B (prose); docx run-order bug found in Gate 1 | Gate 1 readability audit | Pending 2B |
| AE4 | Illustrate benefit | Case studies re-analysed with corrected data. Benefit illustrated as avoiding false positive conclusions (statins: fixed α = 0.3 → HR 0.92 vs robust MAP 1.01/0.94; tipping α = 0.91) and by a prospective trial-design calculation | Table R1_2; Clinical Application R1; Table R1_4 | Evidence ready |
| PRR-1 | Real-world vs RCT effect differences (adherence, confounding) | Simulation separates (i) observational bias, (ii) population mismatch, (iii) effect modification. Stage C design-credibility assessment added. Adherence/confounding are not modelled mechanistically; they are represented as bias b (stated limitation) | Protocol §2; Simulation Results §2–3; Estimand doc | Evidence ready; limitation to state |
| PRR-2 | Bridge K and T; single α | Information and relevance (Stage B) determine *whether* to borrow. Robust MAP determines *how much* from the data, with no user α. Fixed α is a sensitivity analysis only | Method Selection §4; `kotha_borrow.kotha_decision` | Evidence ready |
| PRR-3 | Forward-looking example | Illustrative design: events/N for HR 0.85 at three baseline risks, plus subgroup precision | Clinical Application R1; Table R1_4/4b | Evidence ready |
| PRR-4 | OIS and TSA in main paper | OIS formula, D² heterogeneity adjustment and O'Brien–Fleming boundary reported. Information fractions corrected (statins 2.35 at HR 0.85; 0.99 at HR 0.90) | `empirical_R1.py`; `results/*_tsa_R1.csv`; Fig. 3 R1 | Evidence ready |
| PRR-5 | Intro ¶2 order | docx builder defect | Gate 1 audit | Fix in 2B |
| PRR-6 | Fig. 1: observational MA should feed Module T | New Fig. 1 routes observational evidence into Stage C → D | Fig. 1 R1 | Ready |
| PRR-7 | Module T typo | docx builder defect | Gate 1 audit | Fix in 2B |
| PRR-8 | Event-rate ratio of which events? | Statin ratio was computed from **treatment-arm deaths only**. Corrected to all-arm deaths (2,788); the 0.51 ratio is withdrawn. Approximate person-time rates (exploratory) are reported | Corrected Data Audit; `statins_event_rates_R1.csv`; Fig. 2 R1 | Ready; correction must be disclosed |
| PRR-9 | Fig. 3 y-axis / curve | Redrawn with full range. Shows that corrected information is adequate for HR 0.85 | Fig. 3 R1 | Ready |
| PRR-10 | Fig. 6 caption | New simulation figures (Fig. 6/7 R1) with four labelled panels each | Fig. 6–7 R1 | Ready; captions in 2B |
| (self) | Mg evidence set omitted MAGIC; legacy values differ from source | 22-trial Li 2007 set incl. MAGIC. MAGIC-in/out sensitivity analysis. Legacy discrepancies tabulated | Corrected Data Audit; Table R1_2c | Ready; disclosure required |
