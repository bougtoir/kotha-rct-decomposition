# KOTHA Gate S3-W — Windows native validation summary

- Commit: `2979b06268dfd0feef99032c6ece7228e61c7edf` (branch devin/1795331592-kotha-software-s3). No code, engine, Stage C rules or ledger modified; nothing pushed/published.
- Host: **Windows Server 2022 Standard 21H2, build 20348.5622, x64** (not Windows 11 client — the Devin Windows image). PowerShell 5.1 only (PowerShell 7 not installed). Culture en-US, code page 437, Python preferred encoding cp1252.
- Work dir: `<local-win> 検証 S3R` (Japanese + space).
- Elapsed wall-clock: ~25 min (session start 11:47 UTC, write-up finished ~12:12 UTC), within the 60-min cap. No child sessions.
- results.csv: 55 PASS, 8 FAIL, 5 UNTESTED.

## Passed on this machine
- Engine/ledger SHA-256 match expected values **in an LF extraction of the commit**.
- Python 3.12.10 wheel and sdist, Python 3.11.9 wheel, fresh venvs: pytest 57 passed each; run+verify exit 0.
- CLI validate/run/report/verify on all four examples, Japanese/space output names; Windows results equal shipped Linux results (max |diff| 2.2e-15, only runtime metadata/hash differ).
- Forged: F0–F9 exit 3; F10/G1/G2 exit 0 without --job; F10 with statins job exit 3 (E_INPUT_HASH). Missing file and malformed JSON exit 2, no traceback.
- Chrome 156.0.8078.47 and Edge 158.0.4370.33: first load 4.4–5.5 s, self-check 134 values exact; statins run; job/result/report downloaded; Windows CLI result imported → VERIFIED by recomputation (193 numbers, max |diff| 2.2e-15); F1 and F4 rejected with nothing displayed; 21 requests, all same-origin GET; no localStorage/sessionStorage/IndexedDB/Cache/ServiceWorker/cookies. Browser-produced results verify in Windows CLI (exit 0, VERIFIED a,b,c).

## Windows-specific findings (repro / cause / proposed minimal fix — NOT applied)
1. **CRLF engine drift (FAIL).** Default Git for Windows `core.autocrlf=true` checkout → engine SHA `915e7616…28cf`, ledger also changed; pytest `test_engine_is_frozen` fails (56/57); `webapp/build.py` asserts "engine drift"; a CLI result from that install is **rejected** by the web app (recomputation MISMATCH). Fix: add `.gitattributes` with `* text=auto` exceptions `*.py`, `*.json` (at least `kotha_borrow.py`, ledger, examples, forged) `eol=lf`, or hash engine after normalising line endings.
2. **CLI crashes on non-ASCII path output under default console encoding (FAIL).** `kotha run statins_job.json --output "結果 statins.json"` in PowerShell 5.1 → `kotha: internal error: UnicodeEncodeError: 'charmap' codec…`, exit 1 (file is written, final `print` fails). Cause: stdout encoding cp1252 when redirected/non-console. Workaround verified: `$env:PYTHONIOENCODING='utf-8'`. Fix: in `cli.main` call `sys.stdout.reconfigure(errors="backslashreplace")` (and stderr), or print paths with `ascii()`-safe fallback.
3. **build.py manifest KeyError (FAIL).** `KeyError: 'py/kotha-src.zip'` because keys come from `os.path.relpath` (backslashes) but are looked up with `/`. Fix: `os.path.relpath(p, DIST).replace(os.sep, "/")` (or `Path.as_posix()`). Dist was completed with an external workaround script (tools/manifest_workaround.py) for browser testing.
4. **`--fetch-runtime` SSL failure (FAIL).** python.org Python urllib → `CERTIFICATE_VERIFY_FAILED` on this host. Assets fetched with Invoke-WebRequest; all 8 match the acquisition ledger SHA-256. Fix: document `pip install truststore`/`certifi`, or allow a pre-downloaded runtime directory.
5. **Repository not fully checkout-able on NTFS.** Other projects in bougtoir/wip contain `:` in file names; plain `git checkout` fails. rct-decomposition subtree was extracted from the commit tree.
6. UTF-8 BOM job (as written by PowerShell 5.1 `Set-Content -Encoding UTF8`/Notepad) is rejected cleanly (exit 2, "Unexpected UTF-8 BOM"); usability issue, consider `utf-8-sig`. CRLF job accepted with identical input_hash.

## UNTESTED
- PowerShell 7 (not installed). DevTools Network/Application **panel UI** screenshots (equivalent data captured via CDP/page JS). Default-profile download shelf / SmartScreen prompts (downloads done in an automation context; no Firewall prompt seen for loopback server). Windows 11 client OS.
- Budget gate from the author prompt (billing mode, ACU price, remaining budget) was not confirmed in this session.

## Limitations retained
RECOMPUTED MATCH / VERIFIED shows integrity and recomputation only, not provenance or authenticity of the producer. AE-1 beneficial-borrowing retention 0.4895 < 0.5 remains failed.
