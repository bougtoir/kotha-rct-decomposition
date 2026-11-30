# KOTHA 0.2.0rc1 — minimal user instructions (release candidate, not published)

## Python package and CLI (Linux; Windows see `kotha_pkg/docs/INSTALL_WINDOWS.md`)

```bash
python -m venv .venv && . .venv/bin/activate          # Windows: .venv\Scripts\Activate.ps1
pip install kotha-0.2.0rc1-py3-none-any.whl
kotha validate statins_job.json
kotha run statins_job.json --output statins_result.json --report statins_report.html
kotha verify statins_result.json --job statins_job.json   # VERIFIED only after recomputation
```

Exit codes: 0 success/VERIFIED, 2 input error, 3 NOT VERIFIED. Results from 0.1.0 do not verify under 0.2.0rc1; re-run the job.

## Web app (local build)

```bash
cd rct-decomposition/R1/webapp
python build.py --fetch-runtime            # or: --runtime-dir DIR (files must match the SHA-256 ledger)
python -m http.server 8000 --directory dist --bind 127.0.0.1
```

Open http://127.0.0.1:8000/. Analyses run in the browser; nothing is uploaded. Aggregate data only.

## Windows checkout

Clone only the KOTHA subtree (sparse checkout, commands in `INSTALL_WINDOWS.md`); the full `bougtoir/wip` repository contains paths that NTFS cannot store. Expected engine SHA-256: `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef`.
