# KOTHA S3-W — Windows install log and observed effort

Host: Windows Server 2022 Standard 21H2 build 20348.5622 x64; PowerShell 5.1; Python 3.11.9 / 3.12.10 / 3.13 from python.org; Git 2.47.1 (`core.autocrlf=true`); Chrome 156.0.8078.47; Edge 158.0.4370.33; culture en-US; code page 437. Work directory `<local-win> 検証 S3R`.

Steps actually needed (full commands: `evidence/windows_child/unz/commands_and_output.log`, `s3w_*.ps1`):
1. Full `git checkout` fails (`:` in unrelated file names) → extract `rct-decomposition/` from the commit tree.
2. Default autocrlf extraction changes the engine → a second LF extraction is needed for a valid install.
3. venv + `pip install -r webapp/requirements-build.txt` + `python -m build` → wheel and sdist; install each in a fresh venv.
4. `kotha run` with Japanese output names needs `PYTHONIOENCODING=utf-8` under PowerShell 5.1.
5. Web bundle: `build.py --fetch-runtime` fails twice (TLS, then manifest KeyError) → runtime fetched with `Invoke-WebRequest` (8/8 SHA-256 match) and manifest completed by `tools/manifest_workaround.py` outside the repo.

So, on this machine, the documented one-command install does not work for the web bundle and needs three manual workarounds; the CLI works after an LF checkout plus one environment variable. Timings: one automated agent session, ~25 min for everything above plus testing; this is not a human-user time measurement, and the S3-R burden benchmark (one task, one evaluator) is unchanged.
