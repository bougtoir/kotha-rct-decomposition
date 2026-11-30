# KOTHA S4 — semantic code audit

Scope: every source change from `1bbb8c3c4` to `a6c159acb` (`evidence/S4_SOURCE_DIFF_vs_1bbb8c3c4.patch`, raw-data files excluded). Statistical code was not changed.

| # | Change | File | Semantic effect | Could it change a number, a verdict or a claim? | Test |
|---|---|---|---|---|---|
| 1 | `eol=lf` / `-text` attributes | `R1/.gitattributes` | checkout bytes equal repository bytes for hash-sensitive and raw files on every Git configuration | No. Repository blobs unchanged (no renormalisation diff); only the working-tree conversion is prevented | eol tests §2 of QC report |
| 2 | `_safe_console()` | `kotha/cli.py` | strict console streams use `backslashreplace` for characters the console cannot encode | No. Only terminal display of unencodable characters changes (e.g. `\u7d50`). Output files, their names (UTF-8), JSON content and exit codes are unchanged; streams already non-strict are left alone | `test_cli_unencodable_console_still_succeeds` |
| 3 | `load_job` reads `utf-8-sig` | `kotha/__init__.py` | a leading UTF-8 BOM is ignored | No. The BOM is not part of the parsed JSON; `input_hash` is computed from canonical JSON, so a BOM and a no-BOM file give the same hash. Malformed JSON still exit 2. Result files are still written without BOM | `test_bom_job_accepted_with_identical_hash` |
| 4 | `relkey()`; POSIX keys in `det_zip()` | `webapp/build.py` | manifest and ZIP member names use `/` on every OS | No numerical effect; the Linux build manifest keys are identical to before | `test_manifest_keys_posix_on_windows_and_linux` |
| 5 | `ensure_runtime(fetch, runtime_dir)`; `--runtime-dir`; argparse | `webapp/build.py` | runtime files may come from a local directory; each is copied to `.part`, hashed and accepted only if it equals the S2 ledger SHA-256 | No. Same 8 files with the same hashes as `--fetch-runtime`; TLS verification is not disabled; error text names `--runtime-dir` | `test_build.py` runtime tests |
| 6 | version 0.1.0 → 0.2.0rc1 | `analysis.py`, `pyproject.toml`, `CITATION.cff`, UI/docs | result files record `software.kotha_version = 0.2.0rc1` | By design, 0.1.0 results no longer verify under 0.2.0rc1 (`E_RECOMPUTE software.kotha_version`, exit 3). Numerical results are identical | version-mismatch log |
| 7 | tests for unrelated-job import and missing metadata | `tests/test_package.py` | adds coverage only | No | 61 package tests |
| 8 | `package_audit.sh` derives version from `pyproject.toml` | tool | audit follows the package version | No | final-head audit |
| 9 | docs: CHANGELOG, INSTALL_WINDOWS, PRIVACY, README, LOCAL_RUNNER, NOTICES | docs | describe the above, platform status and privacy | Wording only; reviewed for overclaims below | — |

## Unchanged semantics re-confirmed

- **Three verification layers** (integrity; current-engine recomputation with numeric tolerance 1e-10 and the excluded metadata paths `created_at`, `result_hash`, `software.runtime`, `software.build`; trusted-original-job comparison). `verified = recomputation == match and original_job != mismatch`. Unchanged.
- **F10 limitation**: a file whose embedded Stage C was edited and then consistently re-run is accepted unless an independent original job is supplied (CLI exit 0 without `--job`, 3 with `--job`; browsers SHOWN). The UI and CLI say so. Unchanged.
- **Stage C** is a user-entered design-credibility judgement; the software records it and does not classify scientific validity. Stage C rules unchanged.
- **Statistical conflict diagnostics** (compatibility, tipping α) are reported separately from the Stage C record. Unchanged.
- **RCT-only first** in the result table and report. Unchanged.
- **Aggregate data only**; no patient-level input path exists.

## UI / documentation overclaim review (S4 text)

| Text checked | Finding |
|---|---|
| README, CHANGELOG, INSTALL_WINDOWS | state "release candidate — not published"; Windows Server 2022 evidence is for 0.1.0; S4 repairs tested on Linux only; Windows 11 untested |
| PRIVACY | "no upload, analytics, telemetry or third-party runtime requests" is limited to the builds and browsers tested; static hosting described as downloading code/assets |
| web UI | unchanged except the version string; VERIFIED shown only after recomputation; F10 note retained |
| any statement that KOTHA improves decisions, outperforms robust MAP, reduces burden, or validates causal assumptions | none found |
