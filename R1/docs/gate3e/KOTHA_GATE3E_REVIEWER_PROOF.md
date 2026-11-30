# KOTHA Gate 3E — Reviewer proof re-audit

Each row re-checked against `manuscript/src/manuscript_R1.md` (MS), `response_R1.md` (RL) and the rendered DOCX. PARTIAL was not converted to PASS.

| # | Concern | Gate 3 | Gate 3E evidence check | Gate 3E change | Status |
|---|---|---|---|---|---|
| R1 | Conclusions depend on aggregate data, model, discount | PASS | MS 2.1, 2.2 D/E, 3.2–3.4, Table 3, Fig 4–5, Supp S10 present | α* derivation added (2.2 D) | PASS |
| R2 | "Nice work" | PASS | RL acknowledges and states conclusions changed | — | PASS |
| AE-1 | Gain over current Bayesian approaches unclear | PARTIAL | MS 3.3, 3.5, 4.3; Table 3–4 | Robust MAP + same screen comparison added to Abstract, 3.5, 4.1, RL AE-1, cover letter; scenario-level verdicts disclosed | **PARTIAL** — requested gain tested and not found |
| AE-2 | Readability, uncommon wording | PASS (author) | coined terms absent from MS (grep "structural information loss" only in 1. as withdrawn claim) | borrowable-parameter paragraph added in plain terms | PASS pending author read |
| 1 | Compliance, propensity | PARTIAL | MS 2.1 mechanisms list; 2.2 C; 4.4 | borrowable parameters and assumptions (2.1) | **PARTIAL** — patient-level adjustment impossible with aggregate data |
| 2 | Single optimal α bridging K and T | PARTIAL | MS 2.2 D, 3.4, Supp S10 | closed-form \(\alpha^*=V_E/(V_E+\beta^2)\) added to MS 2.2 D and RL; shows α* identified only if β is | **PARTIAL** — justified refusal plus single prespecified primary analysis (robust MAP w=0.5) |
| 3 | Future-study example | PASS | MS 2.7, 3.6; Supp S15–S16 | 3.6 now opens "hypothetical … not a validated design method" | PASS |
| 4 | OIS/TSA in main paper | PASS | MS 2.2 Stage B formula; values in 3.1 and 3.2 | RL location corrected: values are in Sections 3.1–3.2, **not Table 1** (Gate 3 error) | PASS |
| 5 | Misplaced sentence, Introduction ¶2 | PASS | DOCX regenerated; markdown artifacts 0, run-newlines 0 | — | PASS |
| 6 | Fig 1 observational MA → Module T | PASS | Figure1.png: External evidence → C (arrow), C → D (chain) | — | PASS |
| 7 | Garbled Module T sentence | PASS | MS 2.3 rewritten; α=0.3 sensitivity only | — | PASS |
| 8 | Event-rate ratio: which events | PASS | MS 3.2 defines numerator (all-cause deaths, both arms), denominator (N × follow-up), noncausal | — | PASS |
| 9 | Fig 3 y-axis clipping | PASS | Figure2.png power axis 0–100% fully visible; Figure3.png no truncated interval | — | PASS |
| 10 | Fig 6 caption inaccurate | PASS | Fig 4 caption matches panels; new Fig 6 caption (A borrowing frequency, B RMSE) matches Figure6.png | — | PASS |

Summary: 11 PASS, 3 PARTIAL, 0 FAIL (unchanged count; one location error in RL Comment 4 corrected). Response and cover letter use first-person singular only (no "we/our/us").

Note: the manuscript body uses "we" in Methods (e.g. 2.2, 2.5, 2.6, 2.7) and "Our original submission" in Section 1, although single-authored. T&F does not prohibit this, but the author may prefer "I" for consistency — author decision.
