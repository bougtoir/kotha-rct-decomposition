# KOTHA Gate 3E — Adversarial review

Written as a hostile JBS referee after Gate 3E corrections.

| # | Objection | Severity | Response in package | Residual risk |
|---|---|---|---|---|
| A1 | No method-level contribution: estimation is robust MAP, screen works equally with robust MAP alone, KOTHA's extra conditions lose valid borrowing. Why publish? | High | Conceded in Abstract, 3.5, 4.1, 4.3, RL AE-1, cover letter. Contribution reframed as corrected empirical record, prespecified negative comparison, explicit nonidentification (two-world, α*), and a testable reporting workflow | **Main rejection risk.** Editor may judge a reporting workflow with no demonstrated gain insufficient for JBS |
| A2 | "Harmful borrowing" is a DGM label, not harm; robust MAP alone helped in 44/56 invalid scenarios | Medium | Disclosed in 3.5 with scenario-level verdicts; KOTHA+Stage C "harms" shown to be nonidentification shared with RCT-only | Referee may argue Stage C is net harmful for RMSE; package does not dispute |
| A3 | Stage C thresholds (±0.10, 0.15) are arbitrary and tuned to the simulation | Medium | Committed before output (`5c82bac5e`); failed own guard (0.488 < 0.5) reported as failure | Generalizability untested |
| A4 | α* derivation is textbook (bias–variance) | Low | Presented as justification for refusing a single α, not as novelty | — |
| A5 | Two worlds is a constructed counterexample, not a theorem | Low | Stated as nonidentification under specified aggregate-data assumptions | — |
| A6 | Type I error 0.107 for robust MAP/KOTHA exceeds 0.05 | Medium | Reported as a cost of borrowing; RCT-only is the primary analysis in both examples | Regulatory readers may still object |
| A7 | Source verification at abstract/dataset level for 25/31 rows | Medium | Disclosed (4.4, S1); CORONA arm sizes now verified via investigators' secondary report | Primary full texts not checked |
| A8 | Post hoc common-effect comparator explains most power gain | Medium | Labelled post hoc; reported with coverage failure under effect modification | — |
| A9 | Manuscript is long (7,076 words, 6 figures, 4 tables, 17 supplementary tables) despite AE's complexity concern | Medium | Supplementary material holds details | Author may wish to trim; no JBS word limit verified |
| A10 | Single author uses "we" in Methods | Low | Flagged for author | — |
| A11 | Extensive rewrite + title change may require a new submission | Process | Not assumed; author must confirm in portal | — |

No objection found that requires changing a reported number or reversing a conclusion.
