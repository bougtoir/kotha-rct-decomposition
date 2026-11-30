# KOTHA S3-R — Result verification threat model

Scope: `kotha verify` (CLI), `kotha report` with an imported result, and Web "Import kotha_result.json". Implementation: `kotha_pkg/src/kotha/verify.py` (`verify_by_recomputation`), `contract.py` (`input_hash_ok`, `verify_result`), `webapi.py` (`import_result`), `webapp/src/app.js` (import UI). The statistical engine (`_engine/kotha_borrow.py`, SHA-256 `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef`) is not changed.

## 1. What a result file is

A `kotha_result.json` embeds the job it was computed from (`job`), the job digest (`input_hash`), the outputs (`results`), the fixed settings, the limitations text, software/schema/engine identifiers, and an unkeyed SHA-256 over the document (`result_hash`). Anyone who can edit the file can recompute both digests. There is no signature and no trusted timestamp.

## 2. Verification states (reported separately; never merged into one "verified" flag without the parts)

| State | What is checked | Passes when |
|---|---|---|
| (a) Integrity | schema name/version and analysis ID present and well-formed, `input_hash` recomputes from the embedded job (current or legacy S2 form), `result_hash` recomputes from the document | all equal |
| (b) Current-engine recomputation | the embedded job is re-validated and re-run with the installed frozen engine; the regenerated document is compared leaf by leaf with the file | every numeric leaf within 1e-10 (absolute); every non-numeric leaf, key set, array length, type, null/NaN/Inf, sign identical; only `created_at`, `result_hash`, `software.runtime`, `software.build` excluded |
| (c) Trusted original job | only if the user supplies a job independently (CLI `--job`, or the job currently in the Web form) | its digest equals the embedded `input_hash` |

`verified = (a) pass AND (b) match AND (c) not mismatch`. A skipped, timed-out, cancelled or failed recomputation is `NOT VERIFIED` (CLI exit 3; Web shows "Result rejected: not verified; nothing is displayed" and renders no report).

## 3. Threats and what the design does

| # | Threat | Result | Evidence |
|---|---|---|---|
| T1 | Edit a number, do not rehash (F0) | rejected at (a) | CLI exit 3 on py3.10–3.13 wheel+sdist; browser rejection |
| T2 | Edit a number and rehash (F1), tiny edit 1e-9 (F7) | rejected at (b) | same |
| T3 | Edit settings and rehash (F2) | rejected at (b) (settings compared exactly and the engine re-runs with defaults) | same |
| T4 | Edit engine SHA / software version and rehash (F3, F5) | rejected at (b) (software and engine fields are compared exactly with the installed build's regenerated document) | same |
| T5 | Drop limitations, drop a method, change a type (F6, F8, F9) | rejected at (b) | same |
| T6 | Upgrade Stage C in the result only (F4) | rejected at (b) (outputs no longer follow from the embedded job) | same |
| T7 | Edit Stage C in the embedded job and re-run the engine honestly (F10) | **not detectable without (c)**; (a) and (b) pass; with the original job supplied, (c) fails | CLI: no job → exit 0 with the explicit caveat; `--job original` → exit 3 `E_INPUT_HASH` |
| T8 | Fabricate a whole analysis (invented inputs, honest engine run) | not detectable; (b) only shows the outputs follow from the inputs in the file | by design |
| T9 | Replace the installed package/engine with a modified one | out of scope; verification trusts the installed build. Check `kotha --version` and the engine SHA against the release record | — |
| T10 | Result from an older release | rejected at (b) (version/engine fields differ from this build); legacy S2 explicit-`stage_c: null` digests accepted only when the content is otherwise identical | test `test_legacy_null_stage_c_hash_still_accepted` |
| T11 | Malformed or huge file in the browser | parse error shown; recomputation has a 120 s timeout and a Cancel button; neither counts as a pass | `app.js` `IMPORT_TIMEOUT_S` |
| T12 | Runtime metadata edited (Python/NumPy version strings, build stamp) (G2) | accepted; these fields are documented as unverified | by design |

## 4. What verification can and cannot establish

Can establish (when `verified`): the file is internally consistent; its outputs are exactly what the installed frozen engine produces from the inputs embedded in it; if an original job was supplied independently, the file was computed from that job.

Cannot establish, in any state: who created the file or when; that the embedded inputs (estimates, provenance, estimand, Stage C judgement) are the ones originally entered or are true; that the original Stage C judgement was made by the stated assessor; numerical correctness of the engine itself (that is S3 numerical validation, a separate question); causal validity of borrowing; transportability of the external evidence; any clinical conclusion. Authenticity of origin would require a signature or a trusted repository of jobs; KOTHA does not provide one.

When no original job is supplied, both CLI and Web say: "(c) original job: NOT CHECKED (no separate job supplied). The inputs, including the Stage C record, are taken from the file itself and could have been edited before recomputation." Every summary also states: "Not verified: who produced the file, its runtime/build metadata and timestamp, and whether the analysis or the Stage C judgement is scientifically valid."

## 5. Residual risks

- R1: F10-type edits are undetectable without a trusted job (inherent; mitigated by wording, not by mechanism).
- R2: The 1e-10 tolerance allows edits smaller than 1e-10 in numeric leaves. These cannot change any displayed (rounded) value or decision; recorded as accepted.
- R3: Web verification runs in the same tab that renders the result; a modified copy of the Web app is out of scope (same as T9).
