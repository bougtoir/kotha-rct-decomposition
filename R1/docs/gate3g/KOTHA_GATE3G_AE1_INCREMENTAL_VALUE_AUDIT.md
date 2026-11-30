# Gate 3G — AE-1 incremental-value audit

AE-1: "the benefit (gain) from using the current Bayesian approaches is not clear ... illustrate the benefit if to use this complex framework."

Status: **NOT SUPPORTED as a resolved concern.** The benefit was tested with prespecified simulations and was not found. The response says this. No new simulation was run in Gate 3G; no error was found in the existing ones.

## Claim–evidence–comparator table

| Claim tested | Evidence | Comparator | Result |
|---|---|---|---|
| Estimation performance | Core simulation, 66 scenarios × 1,000 replicates (MS 3.3, Table 3, Figure 4) | RCT-only; fixed PP α = 0.3; always-borrow; NPP; robust MAP w = 0.5 | Fixed PP max type I error 0.851 (min coverage 0.134); always-borrow 1.000 (0); NPP 0.427 (0.573); robust MAP 0.107 (0.893); predictive KOTHA 0.107; RCT-only 0.004 (0.917). KOTHA's estimation properties are those of robust MAP. |
| KOTHA workflow vs robust MAP with the same observable screen | Stage C, 72 scenarios (MS 3.5, Table 4, Figure 6) | Robust MAP + same NCO/case-mix screen | Harmful borrowing 0.039 vs 0.057; beneficial borrowing 0.488 vs 0.628; valid low-information RMSE 0.221 vs 0.211; max type I error 0.001 vs 0.001. No net benefit. |
| Harmful vs beneficial borrowing | Stage C | Robust MAP alone | Screen cuts harmful borrowing (1.000 → 0.057 for robust MAP) and loses beneficial borrowing (1.000 → 0.628). Most of the reduction comes from the screen, not from KOTHA-specific rules. |
| Prespecified guard | Stage C protocol (`docs/gate3/stage_c_protocol_R1.md`) | valid ρ = 1 beneficial borrowing ≥ 0.5 | 0.4895: **FAILED**, reported as failed. |
| Target-population relevance | Two-world construction (MS 3.5/4.x, `code/two_worlds_R1.py`) | — | Under the stated aggregate-data assumptions, effect modification in the excluded stratum and observational bias are not identifiable; no method can resolve it without new randomized data in that stratum. |
| Prospective design | MS 3.6 (hypothetical) | — | HR 0.85 needs ≈1,189 events in the target stratum; external information is worth at most ≈270 event-equivalents (161 at bias allowance 0.10). Illustration only. |

## Is KOTHA more than renaming existing diagnostics?
Only as a reporting protocol. Its components are existing methods: OIS/TSA (information), prior-predictive compatibility, negative-control outcomes and case-mix (credibility), robust MAP (borrowing). What KOTHA adds is a fixed order and a required report of each step, separating four different reasons an RCT result may be uninformative for an underrepresented group:
1. information insufficiency (Stage B: OIS/TSA);
2. target-population mismatch (case-mix; two-world limit);
3. causal estimand incompatibility (e.g., as-treated vs ITT, Mozaffarian vs CORONA/GISSI-HF);
4. statistical source conflict (Stage C compatibility).
The manuscript narrows the novelty claim to this protocol and does not claim decision-benefit validation. The RCT-anchored motivation for conditional partial borrowing is kept.

## Gate 3G text changes
None to AE-1 text; Gate 3E/3F wording already separates robust MAP's properties from KOTHA's incremental value and states "No net benefit of the KOTHA workflow over robust MAP — with or without the same observable credibility screen — was demonstrated."
