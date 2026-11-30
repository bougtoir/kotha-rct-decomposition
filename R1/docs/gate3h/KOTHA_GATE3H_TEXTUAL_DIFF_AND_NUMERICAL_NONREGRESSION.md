# Gate 3H — Textual diff and numerical nonregression

Baseline: Gate 3G head `989a574bad4bfde2c22dbc3c87c35e7851a8b378` (handoff commit). The Gate 3G handoff names `d7e1b941...` as the implementation commit; `989a574` is the handoff commit on top of it (`git log`: 989a574 ← d7e1b94 ← 99c7e52). Both are correct for their roles. Pre-edit hashes: `pre_gate3h_hashes.txt`.

## Paragraph-level changes
| Document | Location | Change |
|---|---|---|
| Manuscript | 1 ¶1 | Clinical opening sentence added |
| Manuscript | 1 ¶3 | Sentence: discounting cannot by itself justify borrowing |
| Manuscript | 1 ¶4 | Contributions rewritten: four separate questions; protocol not estimator; no component novel in isolation; robust MAP in existing software (new citation weber2021); three tested objectives; explicit no-net-benefit statement |
| Manuscript | 4.1 | Opens "The main findings of this revision are negative"; adds failed guard ({{sc_kc_ben1}} vs 0.5) and risk of excessive conservatism |
| Manuscript | 4.3 | Refusing vs selectively allowing borrowing; reporting structure is a protocol property, decision/analyst benefit not measured |
| Manuscript | 4.4 | **Defect fix:** stale sentence said CORONA arm sizes were verified only against Lorgelly 2010 "rather than the primary publication"; now states Mozaffarian and CORONA were full-text checked (consistent with Gate 3G). Two-world example: "a reason to seek targeted data, not a proof ..." |
| Manuscript | 4.5 | Renamed "Implications and future development"; new paragraph on parameter-specific borrowing, evidence-gap-to-design link, browser interface — all labelled not implemented/validated |
| Response | AE-1 first comment | Rewritten in three parts (what was tested / what is added / how complexity is addressed); concern stated as kept open |
| Cover letter | body | Rewritten (≈700 words): transformation of claim, source verification, comparator simulations, negative results, future directions as not delivered |
| Build | `code/build_ms_R1.py` | Author override for weber2021 (Crossref stores "III" as family name); pages 1–32 from JSS |
| References | `manuscript/reference_keys_R1.csv` | + weber2021 (10.18637/jss.v100.i19); Crossref record persisted and logged in `data/raw/ACQUISITION_LEDGER_GATE3H.csv` |

## Numerical nonregression
- Numerical ledger regenerated: byte-identical to Gate 3G (869 entries, hash prefix 291aca4a0d47deea). 0 values changed.
- No analysis, simulation or figure rerun; figure files unchanged; main tables and supplement content unchanged.
- New text uses ledger placeholders (`sc_kc_ben1`, `sc_rc_rmse`, `sc_kc_rmse`, existing `sc_*`); the only literal is the prespecified threshold 0.5.
- pytest 6 passed. Citations 51 cited / 51 listed / 51 DOIs resolved. Figure/table first-mention order 1–6 and 1–4; no uncited supplement item; audit_docs label count 50 (was 49), 0 missing, sorted.
- Residual we/our/us: 0 in all DOCX/PPTX deliverables.
- Main-text word count (title page): 7,334 → 7,839 (+505; Introduction, Discussion). Gate 3G FINAL DOCX, figures, PPTX, main tables and supplement DOCX restored to Gate 3G bytes (regeneration changed only container metadata; text identical).
