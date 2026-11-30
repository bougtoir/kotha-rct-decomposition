# KOTHA S1 — Web application MVP specification (S2 target)

Status: specification only. Nothing deployed.

## Scope
Aggregate data, two or more estimates per side, ratio measures (HR, OR, RR) analysed on the log scale. One target estimand per analysis.

## Workflow
1. **Enter/import** (form or CSV): per estimate — label, role (RCT/external), effect scale, point estimate, CI lower/upper, CI level (or SE), population, contrast, outcome, follow-up, estimand type (ITT/mITT/as-treated/other), source locator (DOI + page/table), verification level (full text/abstract/secondary/unverified).
2. **Validate**: reject mixed effect scales within an analysis; reject CI level outside (0,1), lower ≥ upper, non-positive estimate on ratio scale, SE ≤ 0 or non-finite; require locator and verification level (warn, and flag the export, when "unverified"); flag estimand-type mismatch between RCT and external sources.
3. **RCT-only first**: posterior median, 95% CrI, P(ratio < 1); information fraction against a user-entered clinically relevant ratio.
4. **Stage C record** (user-authored): design credibility for the target estimand (credible / not credible / uncertain), reasons (confounding control, treatment definition, outcome match, negative controls, population), named author, date. The statistical compatibility p is shown beside it but never sets the decision.
5. **Borrowing outputs**: if the user records "credible", show robust MAP (w = 0.2/0.5/0.8), fixed-alpha grid, NPP, tipping alpha; if "not credible" or "uncertain", show RCT-only as the result and the same outputs under a banner "Exploratory — not supported by the recorded design judgement".
6. **Export**: JSON (inputs, validation messages, settings, engine and app version, commit SHA, Pyodide version, decisions, results, limitations) and a printable HTML report.
7. **Warnings** (always visible): research use only; not validated for individual treatment decisions; aggregate data cannot separate bias from effect modification; no automatic causal transportability; KOTHA showed no net decision benefit over robust MAP with the same screen in R1.

## Non-features (explicit)
No patient-level upload; no analytics or trackers; no cookies beyond local storage of the user's own session; no automatic eligibility decision; no parameter-specific borrowing; no trial-design tool (Tier C, unless the illustrative formula is added with an "illustration" label and its own oracle).

## Example data
Statin and magnesium aggregate inputs are published summary statistics (HR/CI, event counts) from cited papers; provenance is in the R1 source ledger. Redistribution of numbers with citation is expected to be acceptable, but S2 must record the source of every bundled value; no PDFs or abstracts are bundled.
