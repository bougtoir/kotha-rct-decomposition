# KOTHA S5 — Security and privacy audit (staged tree and artefacts)

Scope: exact staged commit `e1f6dfc9` (81 files), its wheel/sdist and the 39-file web build. Linux only. Not a penetration test; not a guarantee for any deployment.

## 1. Repository content (leakage)

| Check | Result |
|---|---|
| File types | No PDF/DOCX/XLSX/PPTX, key/certificate, `.env`, database files. Binary files only inside built artefacts (Pyodide runtime, wheels). |
| Credentials | No GitHub/PyPI/AWS/Slack/OpenAI-style tokens or private-key headers (regex scan of tree, wheel, sdist, dist). |
| Personal data | No patient-level fields (patient_id, subject_id, DOB, MRN). Example data are published aggregate trial estimates and synthetic cases. E-mail addresses only in upstream licence texts (zlib, bzip2, etc.). |
| Research working files | Manuscript, figures, R1 results, full-text source documents, internal QC logs with local paths, S4/S5 GitHub-API evidence JSON (contributor e-mails) are excluded; list with reasons in `docs/PROVENANCE.md`. |
| Local paths | No build-machine paths in tracked files, wheel, sdist or web build. The only `/home/` string is `/home/pyodide/kotha_src` in `worker.js`, a path in Pyodide's in-browser virtual file system. |
| `.gitignore` | Contains a few monorepo-only patterns (e.g. `webapp/qc/tmp/`); harmless. |

## 2. Network behaviour

| Component | Finding |
|---|---|
| Web app code | No external URL; fetches only same-origin `manifest.json`, `examples/*.json`, `py/kotha-src.zip`; worker `importScripts("pyodide/pyodide.js")` same-origin. No `XMLHttpRequest`, `WebSocket`, `sendBeacon`, cookies, `localStorage`/`sessionStorage`/IndexedDB in KOTHA code. |
| CSP (`index.html`) | `default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; worker-src 'self'; connect-src 'self'; style-src 'self'; img-src 'self' data:; frame-src 'self'; object-src 'none'; base-uri 'none'; form-action 'none'` |
| HTML report | Own CSP `default-src 'none'; style-src 'unsafe-inline'` (no script, no network). |
| Downloads | Generated in the browser via `Blob`/`createObjectURL`; nothing is uploaded. |
| Python package | No network modules (`requests`, `urllib`, `socket`) in `kotha_pkg/src`. |
| Build | `build.py --fetch-runtime` downloads Pyodide from the jsDelivr CDN over verified TLS and checks every file's SHA-256; `--runtime-dir` builds offline. |
| Browser observation | See `KOTHA_S5_NUMERICAL_AND_SEMANTIC_QC.md` §3 (network log and storage per browser). |

## 3. Workflows (staged, never run)

| Workflow | Trigger | Permissions | Secrets |
|---|---|---|---|
| `tests.yml` | push / pull_request | `contents: read` | none |
| `pages.yml` | `workflow_dispatch` only | build `contents: read`; deploy job `pages: write`, `id-token: write` | none |
| `pypi.yml` | `workflow_dispatch` only, inputs tag + target; publishes only the downloaded files listed in `SHA256SUMS` (any unlisted or hash-mismatched file stops the job) | `contents: read`; publish job `id-token: write`; GitHub environment `testpypi`/`pypi` | none (OIDC trusted publishing) |

Third-party actions are pinned to full commit SHAs.

## 4. Privacy documentation

`kotha_pkg/docs/PRIVACY.md` and README state: aggregate study-level estimates only, not patient-level data; analysis runs locally; no analytics or cookies; the hosting provider (e.g. GitHub Pages) may log requests for static files under its own terms. `SECURITY.md` gives a private reporting route and says the statements describe the released code, not a guarantee.

## 5. Findings

No BLOCKER. Nonblockers: hosting-provider request logs are outside KOTHA's control (documented); `'wasm-unsafe-eval'` is required by Pyodide.
