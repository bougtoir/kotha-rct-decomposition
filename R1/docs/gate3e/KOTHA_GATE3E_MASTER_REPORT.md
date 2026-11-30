# KOTHA Gate 3E — Master report

**Decision: READY WITH DISCLOSED LIMITATIONS** (author actions required before submission; not submitted, not merged, public mirror not synchronized).

Baseline: branch `devin/1795301541-kotha-jbs-r1-gate2a`, PR https://github.com/bougtoir/wip/pull/854 (open), Gate 3 source commit `a84878947`, Gate 3 handoff `6ffed41a7`. Gate 3 reports and hashes preserved unchanged in `docs/gate3/`; original submission history untouched.

## Principal finding

No net benefit of KOTHA over robust MAP — alone or gated by the same observable screen — was demonstrated. Robust MAP + screen borrowed less from invalid sources (0.057 vs 1.000) while keeping more valid borrowing (0.628) than KOTHA with Stage C (0.039 / 0.488). The estimation gain belongs to robust MAP; the screening gain belongs to the screen. See `KOTHA_GATE3E_INCREMENTAL_VALUE_PROOF.md`.

## Gate 3E changes

| Area | Change |
|---|---|
| Manuscript | Abstract: robust-MAP-plus-screen comparison, "no net benefit"; 2.1 borrowable parameters (effect, baseline risk, prognostic) with assumptions; 2.2 D closed-form α* and why it is unidentified; 3.5 definitions of harmful/beneficial borrowing, robust MAP + screen comparison, scenario-level verdicts and nonidentification; 3.6 "hypothetical, not validated"; 4.1 and 4.4 updated; Lorgelly 2010 cited; "our original submission" → "the original submission" in abstract |
| Response | AE-1 robust MAP + screen comparison; Comment 2 α* formula; Comment 4 location corrected (Sections 3.1–3.2, not Table 1) |
| Cover letter | states no net benefit over robust prior |
| Sources | CORONA arm sizes verified against Lorgelly et al. 2010 (open access, CORONA investigators); raw XML + Crossref record stored, ledger + SHA-256 updated; primary NEJM still inaccessible |
| Numbers | ledger unchanged (836 entries); no new simulation |

## Reports

`KOTHA_GATE3E_INCREMENTAL_VALUE_PROOF.md`, `KOTHA_GATE3E_SOURCE_VERIFICATION.md`, `KOTHA_GATE3E_REVIEWER_PROOF.md` (11 PASS / 3 PARTIAL / 0 FAIL), `KOTHA_GATE3E_NUMERICAL_AND_SEMANTIC_AUDIT.md`, `KOTHA_GATE3E_CITATION_FIGURE_FORMAT_AUDIT.md`, `KOTHA_GATE3E_ADVERSARIAL_REVIEW.md`, `KOTHA_FINAL_HANDOFF.txt`.

## Checks not passed / not possible

- Current JBS instructions and portal: inaccessible (403/404); not verified.
- Devin Review on PR #854: status `skipped` (no job logs exposed); not a pass.
- Public clean-clone reproduction: not done (mirror sync not authorized).

## Author actions (blocking submission)

1. Approve manuscript, response and cover letter, including the "no net benefit" framing.
2. Supply affiliation and postal address (title page placeholders).
3. Confirm in the portal: revision vs new submission, article type, tracked-changes requirement (screenshot sufficient).
4. Accept CORONA arm-size verification via the investigators' secondary report, or provide the NEJM full text.
5. Authorize (or decline) public-mirror synchronization (excluding PubMed abstracts and journal snapshots).
6. Optional: "we" → "I" in the manuscript body; trimming length.
