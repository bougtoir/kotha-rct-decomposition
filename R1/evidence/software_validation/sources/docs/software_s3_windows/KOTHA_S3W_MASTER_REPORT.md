# KOTHA Software Gate S3-W — Windows native validation (master report)

**Verdict: S3-W BLOCKED.** Two reasons, both under prompt §5:
1. The available machine was **Windows Server 2022 Standard 21H2 (build 20348.5622, x64)**, not Windows 11. A genuine Windows 11 environment was not available, so Windows 11 native validation remains **PENDING**.
2. On that Windows machine, the main web workflow failed in its default setup (Windows-specific defects 1–4 below). Nothing was fixed in this Gate.

Target: `bougtoir/wip`, [PR #857](https://github.com/bougtoir/wip/pull/857) (stacked on #856, #855, #854; none merged), code commit `2979b06268dfd0feef99032c6ece7228e61c7edf`. Run by one Windows child session (`db0796699cfc447aa0dc2fce173cd15b`), 11:47–12:12 UTC (~25 min, inside the author's 60-minute time box). No code, engine, Stage C rule or ledger was changed; nothing was pushed from Windows, merged, published, deployed or uploaded.

| Item | Result |
|---|---|
| Windows checks (Server 2022) | 55 PASS, 8 FAIL, 5 UNTESTED (`KOTHA_S3W_PLATFORM_MATRIX.csv`) |
| Windows 11 client | UNTESTED — WINDOWS 11 VALIDATION PENDING |
| Engine / 869-item ledger SHA-256 | match in an LF checkout: `7b7d07f4…a2e7ef` / `291aca4a…edcdf0`; **differ** in a default `core.autocrlf=true` checkout (engine `915e7616…28cf`) |
| Python 3.12 wheel + sdist, 3.11 wheel (LF tree) | pytest 57 passed each; CLI run/verify exit 0 |
| Forged results (CLI) | F0–F9 exit 3; F10/G1/G2 exit 0 without `--job`; F10 with the original job exit 3 |
| Chrome 156 / Edge 158 | load 4.4–5.5 s; run; job/result/report downloaded; Windows CLI result imported as VERIFIED; F1/F4 rejected with nothing shown; 21 requests, all same-origin GET; no browser storage |
| Web → Local → Web | browser result verifies in Windows CLI (exit 0); Windows CLI result verifies in browser |
| Numerical (Linux re-check of 16 Windows results) | 12 LF-engine results match on Linux and with the original job (max \|Δ\| 2.2e-15); 4 CRLF-engine results are rejected (`KOTHA_S3W_NUMERICAL_COMPARISON.csv`) |
| Cost | 0 USD additional; weekly quota 5 % → 7 % (whole account, includes the parent session) — `KOTHA_S3W_BUDGET_LEDGER.md` |
| AE-1 | unresolved (0.4895 < 0.5) |

## Windows-specific defects (not fixed; minimal fixes proposed)

| # | Defect | Effect | Proposed minimal fix |
|---|---|---|---|
| 1 | Default Git for Windows (`core.autocrlf=true`) rewrites line endings | engine hash changes; `test_engine_is_frozen` fails (56/57); `build.py` stops ("engine drift"); results from that install are rejected by the web app | `.gitattributes` forcing `eol=lf` for `*.py`, `*.json` under `R1/` |
| 2 | `kotha run` prints a non-ASCII output path to a cp1252 stdout | exit 1 `UnicodeEncodeError` after the file is written (PowerShell 5.1 default) | `sys.stdout/stderr.reconfigure(errors="backslashreplace")` in `cli.main`; workaround `PYTHONIOENCODING=utf-8` verified |
| 3 | `webapp/build.py` manifest keys use `os.path.relpath` (backslashes) | `KeyError: 'py/kotha-src.zip'`; web build impossible on Windows | `.replace(os.sep, "/")` / `Path.as_posix()` |
| 4 | `--fetch-runtime` urllib TLS | `CERTIFICATE_VERIFY_FAILED` on this host | document `truststore`/`certifi`, or accept a pre-downloaded runtime directory (assets fetched with `Invoke-WebRequest` matched all 8 ledger SHA-256 values) |
| 5 | Other projects in `bougtoir/wip` have `:` in file names | full checkout fails on NTFS | sparse checkout of `rct-decomposition/`, or the public mirror |
| 6 | UTF-8 BOM job (Notepad / PowerShell 5.1 `Set-Content -Encoding UTF8`) | cleanly rejected, exit 2 | consider reading with `utf-8-sig` |

Defects 1–3 are packaging/build issues; none touches the statistical engine. They need a code change and a new Linux regression run, which this Gate does not authorise; author decision required.

## Untested
Windows 11 client; PowerShell 7 (not installed); DevTools panel screenshots (same data captured programmatically); SmartScreen / download-shelf warnings in a normal browser profile.

## Scope of claims
RECOMPUTED MATCH / VERIFIED means integrity plus reproduction by the installed engine; it is not a signature and says nothing about authorship or provenance (F10 limitation unchanged). This Gate gives no evidence on statistical superiority or user burden.
