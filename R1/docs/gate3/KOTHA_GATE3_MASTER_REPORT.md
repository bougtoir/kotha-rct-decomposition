# KOTHA Gate 3 — Master report (scientific QC)

Branch `devin/1795301541-kotha-jbs-r1-gate2a`, PR bougtoir/wip#854 (open, not merged). Gate 3 commits: `5c82bac5e` (Stage C protocol, before run), `46030737b` (Stage C results, two-world, design), and the Gate 3C/3D commit containing this report. Not submitted.

## Decision: PASS WITH EXPLICITLY LIMITED CLAIMS
The narrower contribution — a transparent workflow for conditional, partial borrowing anchored to randomized evidence, with explicit evidence of when borrowing helps, when it harms, and when the target effect is not identified — is demonstrated. The following are **not** established and are not presented as such: superiority of KOTHA over robust MAP; validated benefit of the Stage C credibility check (guard 0.488 < 0.5); a single optimal discount; validated prospective design method. Submission additionally requires author decisions (below).

## Gate 3A — Baseline
Baseline hashes `R1/docs/gate3/BASELINE_SHA256_GATE3.txt`; historical files untouched. Reviewer proof matrix: 11 PASS, 3 PARTIAL, 0 FAIL (`KOTHA_GATE3_REVIEWER_PROOF_MATRIX.md`). Gap found and fixed: the 10 numbered comments of the review PDF had no point-by-point responses.

## Gate 3B — Verification and added analyses
- Mathematical/causal audit: estimand fully specified; mechanisms separated; identification assumptions explicit; code semantics correct; constructive two-world nonidentification (identical datasets, target gap 0.25).
- Stage C: 72 scenarios × 1,000, protocol committed first. Harmful borrowing 0.564 → 0.039, type I error 0.033 → 0.001; beneficial borrowing 0.764 → 0.488; robust MAP alone lower RMSE in valid scenarios. Net benefit not established.
- Reconciled 0.107 (one-sided P(benefit) > 0.975; 0.112 is two-sided exclusion, not the protocol metric), 76% (main set only), tipping points 0.91/0.77, CE comparator.
- Worked prospective design (illustrative): 1,189 deaths in U for HR 0.85; external evidence replaces ≤ 270 events (161 under bias allowance 0.10).

## Gate 3C — Revisions
Manuscript: new 2.1 mechanism/identification paragraphs, Stage C observable indicators, borrowing-strength logic (2.2 D), new 2.6 and 3.5 (Stage C), formulas 2.7 and worked example 3.6, two-world result 3.4, rejection rule defined, event-rate ratio defined, revised abstract (≤ 250 words), discussion and limitations. New Table 4, Figure 6, Supp. S10, S12, S15, S16; renumbered supplement. Response: point-by-point answers to the 10 numbered comments; single-author "I". Cover letter: single-author, Stage C result, six figures.

## Gate 3D — Independent QC
All automated audits pass (`KOTHA_GATE3_FIGURE_TABLE_CITATION_AUDIT.md`); ledger regeneration identical; tests 6/6; adversarial review in `KOTHA_GATE3_ADVERSARIAL_REVIEW.md`.

## Author decisions required before submission
1. Approve revised manuscript, response and cover letter (Stage C as negative/trade-off result).
2. Affiliation and postal address (title page placeholders).
3. Resubmission as revision vs new submission (title/claims changed).
4. No tracked-changes compare (full rewrite) — confirm portal accepts.
5. Abstract-level source verification as stated limitation, or provide full texts (CORONA arm sizes provisional).
6. Approve public-mirror sync excluding copyrighted abstracts/snapshots (mirror not changed in Gate 3).

## Not verified
Live JBS instructions (HTTP 403); public mirror clean-clone reproduction of Gate 3 commits (mirror not updated without approval); Devin Review on PR fails without logs.
