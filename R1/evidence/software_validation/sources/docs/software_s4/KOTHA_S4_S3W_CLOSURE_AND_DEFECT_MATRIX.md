# KOTHA S4 — S3-W closure and defect matrix

## S3-W closure (author decision recorded in the S4 prompt, 2026-11-22)

**S3-W status: CLOSED WITH EXPLICIT LIMITATIONS — not PASS.**

- The original S3-W verdict (**BLOCKED**) and every S3-W FAIL / UNTESTED row are unchanged in `docs/software_s3_windows/` (55 PASS, 8 FAIL, 5 UNTESTED; host Windows Server 2022 Standard 21H2, build 20348.5622, x64, KOTHA 0.1.0 at commit 2979b06). Count note: the S3-W master report states 55/8/5; a row count of `KOTHA_S3W_PLATFORM_MATRIX.csv` gives 56 PASS, 8 FAIL, 6 UNTESTED rows (the CSV also carries the Windows 11 summary row). Neither file is altered; the 8 FAIL rows are the same in both.
- Native Windows Server 2022 evidence is accepted **within its measured scope** (that host, that build, KOTHA 0.1.0, Python 3.11/3.12, PowerShell 5.1, Chrome 156, Edge 158).
- **Windows 11: UNTESTED.** No Windows 11 VM was procured (author instruction). Windows Server 2022 results are not presented as Windows 11 results.
- Absence of Windows 11 evidence does not by itself block the JBS revision (author instruction); any software statement must say which platforms were tested.
- **The S4 repairs below were NOT natively re-tested on Windows: `WINDOWS REPAIR NOT NATIVELY RE-TESTED`.** No Windows Server environment was available without starting a new chargeable session, and the S4 prompt forbids that without explicit approval. All S4 evidence for the repairs is from Linux (including Linux git simulating `core.autocrlf=true`, and a Python `cp1252` strict stream); that is simulation, not native Windows testing.

## S3-W FAIL rows → S4 disposition

| S3-W row (verbatim scope) | Root cause | S4 change | S4 evidence (Linux only) | Native Windows status |
|---|---|---|---|---|
| git autocrlf worktree: engine SHA-256 `915e7616…` (CRLF), ledger also differs | no `eol` attributes; Git for Windows default `core.autocrlf=true` | `R1/.gitattributes`: `text eol=lf` for engine, results JSON, package src/tests/examples/metadata, web build/src/third_party; `-text` for `data/raw/**` | fresh sparse clones, autocrlf true and false: engine/ledger OK at d36af1b70 and a6c159acb; 1bbb8c3c4 + autocrlf=true reproduces `915e7616…` / ledger `d79662a1…` (`evidence/eol/`) | NOT NATIVELY RE-TESTED |
| pytest 56/57, `test_engine_is_frozen` fails (autocrlf tree) | same | same | 61 + 4 tests pass from the autocrlf=true clone, Python 3.10–3.13 wheel and sdist | NOT NATIVELY RE-TESTED |
| CLI ×4: `kotha run` → `結果 *.json` exits 1 with `UnicodeEncodeError` under PowerShell 5.1 cp1252 (file written) | `print()` of a non-cp1252 path on a strict console stream | `cli._safe_console()`: strict stdout/stderr reconfigured to `errors="backslashreplace"`; file names and file contents unchanged | regression test `test_cli_unencodable_console_still_succeeds`; matrix column `jp_cp1252_run_rc=0`, 2 files written with real UTF-8 names, all 8 Python/artefact combinations | NOT NATIVELY RE-TESTED |
| web `--fetch-runtime`: urllib `CERTIFICATE_VERIFY_FAILED` | host trust store lacks the CA used by the CDN (environmental) | TLS verification unchanged; new `--runtime-dir DIR` copies locally supplied files and accepts each only if its SHA-256 equals the S2 acquisition ledger; mismatches are deleted and rejected; the TLS error message says verification was not disabled | `webapp/tests/test_build.py` (valid dir, hash rejection, missing-runtime guidance); fresh-clone build with `--runtime-dir` (`evidence/eol/fresh_clone_autocrlf_true_build.log`) | NOT NATIVELY RE-TESTED |
| web manifest: `KeyError 'py/kotha-src.zip'` | `os.path.relpath` gives `\` keys on Windows | `build.relkey()` and `det_zip()` use `/` keys on every OS | `test_manifest_keys_posix_on_windows_and_linux` uses `ntpath` with a Japanese/space path; fresh build manifest has 31 POSIX keys | NOT NATIVELY RE-TESTED |

## S3-W UNTESTED rows → S4 disposition

| Row | S4 disposition |
|---|---|
| PowerShell 7 | still UNTESTED |
| Chrome / Edge Firewall and SmartScreen download warnings | still UNTESTED |
| DevTools Network/Application UI screenshots | still UNTESTED (equivalent data captured programmatically in S3-W and S4 Linux runs) |
| budget/ACU-price gate | closed by the measured cost record (S3-W budget ledger: weekly quota 5% → 7%, on-demand unchanged at $304.01) |
| any check on Windows 11 | **UNTESTED** (no Windows 11 machine; not procured by author decision) |

## Other S3-W observations

| Observation | S4 disposition |
|---|---|
| NTFS checkout of the full `bougtoir/wip` fails (tracked paths containing `:` outside the KOTHA subtree) | Documented, not changed: 8 such paths, all outside `rct-decomposition/R1`; `kotha_pkg/docs/INSTALL_WINDOWS.md` gives the sparse-checkout commands. A future public mirror of only the KOTHA subtree would not contain them. |
| UTF-8 BOM job rejected with exit 2 | Changed (low-risk compatibility): `load_job` reads `utf-8-sig`; parsed job and `input_hash` identical to the no-BOM file (`test_bom_job_accepted_with_identical_hash`); malformed input still exits 2. A BOM is an encoding artefact and is not part of the canonical job, so provenance/hash semantics are unchanged. |

## Additional defect found in S4 (Linux autocrlf simulation)

| Defect | Evidence | Fix |
|---|---|---|
| Under `core.autocrlf=true`, 57 raw acquisition files outside `data/raw/software_s2|s4` checked out with CRLF and no longer matched their acquisition-ledger SHA-256 (106 match / 57 mismatch at d36af1b70) | `evidence/eol/final_head_check.log` and S4 master report §4 | `data/raw/** -text` → 155 match / 0 mismatch at a6c159acb (10 ledger rows refer to files deliberately not in the repository) |
| Under `core.autocrlf=true`, `kotha_pkg/tools/package_audit.sh` failed (`set: pipefail\r: invalid option`) | first final-head audit attempt | `text eol=lf` for tool `.sh/.py/.R/.json` and `webapp/tests/**`; 0 CRLF tool/test files after checkout; audit then completed |
