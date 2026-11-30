# Gate 3H — Contribution claim–evidence matrix

| Claim | Direct evidence | Best existing comparator | Result | Limitation | MS location | Permitted wording |
|---|---|---|---|---|---|---|
| A. Statistical agreement ≠ causal exchangeability; design/estimand checks can change decisions | Statin example: compatibility p ≈ 0.35 (would borrow), Mozaffarian as-treated vs ITT/mITT; CORONA mITT unadjusted vs GISSI-HF adjusted | Prior-data conflict / robust MAP alone | Automated rule would borrow; design judgement does not | One example; judgement is qualitative | 1 ¶3, 2.4, 3.2, 4.3 | "a design-based judgement that a statistical test cannot replace" |
| B. Benefit/harm of partial borrowing | Core sim 66 × 1,000; Stage C 72 × 1,000 | Fixed PP, NPP, robust MAP, robust MAP + same screen | Robust MAP max type I 0.107; KOTHA = robust MAP estimator; Stage C harmful 0.039 vs 0.057, beneficial 0.488 vs 0.628, RMSE 0.221 vs 0.211, type I 0.001 vs 0.001; guard failed (0.490 < 0.5) | No net decision benefit | 3.3, 3.5, 4.1, 4.3; Tables 3–4; Figures 4, 6 | "no net benefit ... was demonstrated"; "risks being too conservative" |
| C. Identification limits / target relevance | Two-world example; underrepresented-stratum simulation | Any aggregate-data method | Bias and effect modification not separable under stated assumptions | Not a universal theorem | 3.4, 4.2, 4.4 | "a reason to seek targeted data, not a proof that every excluded population is unidentifiable" |
| D. Auditability | Fixed six-stage order; required reports (RCT-only, tipping point, trial needed) | Ad hoc reporting of borrowing analyses | Documented protocol | Decision/user benefit not measured | 1 ¶4, 2.2, 4.3 | "makes the reasons ... auditable"; "has not been measured" |
| E. Trial planning | Hypothetical design: 1,189 events for HR 0.85; ≤270 event-equivalents external (161 at bias 0.10) | Standard event-driven sample size | Illustration only | Not prospectively validated | 2.7, 3.6, 4.5 | "illustration", "hypothetical" |
| F. Parameter-specific borrowing (baseline risk, prognostic info, effect modifiers) | None (not implemented) | Transportability / external-control methods | — | Needs IPD or stratified data and transport assumptions | 2.1 (concepts), 4.5 (future) | FUTURE RESEARCH ONLY |
| G. Browser interface / Python engine / release DOI | None (not built) | RBesT, psborrow2, BayesPPD (R packages) | — | Usability not measured | 4.5 (future), response AE-1 | PROPOSED ONLY |

No component is claimed to be novel in isolation (MS 1 ¶4).
