# KOTHA 0.1.0 — Quickstart (two access paths, one engine)

Both paths run the same Python engine (`kotha_borrow.py`, SHA-256 `7b7d07f4…a2e7ef`). Input: aggregate ratio estimates (HR, OR or RR) with CIs or log-SEs and their sources.

## A. Browser (no installation)

Not deployed yet. Locally:

```
cd R1/webapp && python build.py --fetch-runtime   # first build on a clean clone downloads the git-ignored Pyodide files, checked against the ledger SHA-256
cd dist && python -m http.server 8790      # open http://127.0.0.1:8790/
```

1. Wait for "Runtime ready (self-check passed)" (about 12 s; a message offers the local runner if it takes over 60 s).
2. Enter rows or import CSV (template download available). Record source DOI, locator and verification level.
3. Validate. Fix errors; read warnings.
4. Read the RCT-only result first.
5. Record the Stage C judgement and reasons. Without "credible", borrowing is labelled exploratory.
6. Run. Download `kotha_job.json`, `kotha_result.json` or the HTML report.
7. To check a result made elsewhere, import `kotha_result.json` (with its job, if available).

Nothing is stored in the browser; "Clear all inputs" empties the form.

## B. Local runner (Python ≥ 3.10)

Install from the built wheel (not on PyPI):

| OS | Commands |
|---|---|
| Linux / macOS | `python3 -m venv .venv && . .venv/bin/activate && pip install kotha-0.1.0-py3-none-any.whl` |
| Windows PowerShell | `py -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install .\kotha-0.1.0-py3-none-any.whl` |

Only the Linux commands were tested.

```
kotha validate kotha_job.json
kotha run kotha_job.json --output kotha_result.json --report kotha_report.html
kotha verify kotha_result.json --job kotha_job.json
kotha report kotha_result.json --output kotha_report.html
kotha template-csv --output estimates.csv
```

Python API:

```python
import kotha
job = kotha.load_job("kotha_job.json")
res = kotha.run_analysis(job)
open("report.html", "w").write(kotha.render_html(res))
```

Exit codes: 0 success, 2 validation error, 3 verification failure.

## Shared files

`kotha_job.json` (schema `kotha-job` 1.0) and `kotha_result.json` (`kotha-result` 1.0) are interchangeable between paths. A result made in one path can be verified in the other.
