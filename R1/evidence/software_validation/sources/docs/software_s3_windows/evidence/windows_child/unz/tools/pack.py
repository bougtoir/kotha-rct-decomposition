import csv, os, glob, zipfile, hashlib, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
OS = "Windows Server 2022 Standard 21H2 build 20348.5622 x64"
rows = []
def a(surface, runtime, artifact, check, result, verdict, evidence, note=""):
    rows.append([OS, surface, runtime, artifact, check, result, verdict, evidence, note])
a("env","PS5.1","env.txt","environment record","recorded","PASS","env.txt","Host is Windows Server 2022, not Windows 11 client")
a("git","git 2.47.1 autocrlf=true","commit 2979b062","rev-parse HEAD","2979b06268dfd0feef99032c6ece7228e61c7edf","PASS","env.txt; log_step2a.txt","Full checkout fails: repo has paths with ':' invalid on NTFS (other projects); rct-decomposition subtree extracted from the commit tree")
a("git","LF extract (wip_lf)","code/kotha_borrow.py","SHA-256 = 7b7d07f4...e7ef","match","PASS","env.txt","")
a("git","LF extract (wip_lf)","results/numerical_ledger_R1.json","SHA-256 = 291aca4a...cdf0","match","PASS","env.txt","")
a("git","autocrlf worktree (wip)","code/kotha_borrow.py","SHA-256 frozen","915e7616...28cf (CRLF)","FAIL","env.txt","Windows-specific: autocrlf converts engine; no .gitattributes eol=lf. Ledger also differs (d79662a1...)")
a("package","py3.12.10 autocrlf tree","pytest","57 passed","56 passed, 1 failed test_engine_is_frozen","FAIL","log_step2a.txt","Same CRLF cause")
a("package","py3.12.10 LF tree","wheel+sdist build","built","built","PASS","log_step2a.txt","")
a("package","py3.12.10 wheel fresh venv","pytest","57 passed","57 passed","PASS","log_cli_lf312.txt","")
a("package","py3.12.10 sdist fresh venv","pytest + run + verify","57 passed; exit 0/0","57 passed; run 0; verify 0","PASS","log_py311_sdist.txt","")
a("package","py3.11.9 wheel fresh venv","pytest + run + verify","57 passed; exit 0/0","57 passed; run 0; verify 0","PASS","log_py311_sdist.txt; out_lf311/","")
for ex in ["statins","magnesium","synthetic_credible","synthetic_not_credible"]:
    a("cli","py3.12 PS5.1 default (cp1252)",f"{ex}_job.json -> 結果 {ex}.json","run exit 0","exit 1 UnicodeEncodeError (file written, stdout print fails)","FAIL","log_cli_lf312.txt; log_cli_crlf312.txt","Windows-specific stdout encoding bug, see summary.md")
    a("cli","py3.12 PS5.1",f"{ex}","validate / report / verify --job","0 / 0 / 0","PASS","log_cli_lf312.txt; out_lf312/","")
    a("cli","py3.12 LF",f"{ex} vs shipped Linux example result","numeric non-regression <=1e-10","max |diff| <=2.2e-15; only runtime metadata/hash differ","PASS","numcmp.csv","")
a("cli","py3.12 PYTHONIOENCODING=utf-8","結果 statins utf8.json","run exit 0 with Japanese/space path","exit 0","PASS","log_enc_lf312.txt; out_lf312_enc/","Workaround only, not applied to code")
for f in ["F0","F1","F2","F3","F4","F5","F6","F7","F8","F9"]:
    a("cli","py3.12",f"forged/{f}*.json","verify exit 3","3","PASS","log_cli_lf312.txt","")
for f in ["F10","G1","G2"]:
    a("cli","py3.12",f"forged/{f}*.json","verify (no --job) exit 0","0","PASS","log_cli_lf312.txt","")
a("cli","py3.12","F10 --job statins_job.json","verify fails","exit 3 E_INPUT_HASH","PASS","log_cli_lf312.txt","")
a("cli","py3.12","存在しない ファイル.json","exit 2, no traceback","exit 2, no traceback","PASS","log_cli_lf312.txt","")
a("cli","py3.12","壊れた JSON.json","validate/run/verify exit 2, no traceback","2/2/2","PASS","log_cli_lf312.txt","")
a("cli","py3.12","statins_job CRLF.json","validate+run accepted, same input_hash","same input_hash","PASS","log_enc_lf312.txt","")
a("cli","py3.12","statins_job BOM.json","handled","exit 2 'Unexpected UTF-8 BOM (decode using utf-8-sig)', no traceback","PASS","log_enc_lf312.txt","Rejected cleanly; Notepad/PS5.1 Set-Content -Encoding UTF8 writes BOM -> usability issue")
a("cli","PowerShell 7","-","PS 5.1 vs 7","pwsh not installed","UNTESTED","env.txt","")
a("web","py3.12 build.py","--fetch-runtime","Pyodide 0.26.4 SHA-256","urllib CERTIFICATE_VERIFY_FAILED; assets fetched with Invoke-WebRequest, all 8 match ledger","FAIL","log_step2a.txt; log_manifest_workaround.txt","Windows-specific (python.org Python lacks system CA store)")
a("web","py3.12 build.py","manifest","build completes","KeyError 'py/kotha-src.zip' (os.path.relpath backslash keys)","FAIL","log_manifest_workaround.txt","Windows-specific; dist completed by external manifest workaround script, no repo change")
for br, ver in [("chrome","Chrome 156.0.8078.47"),("edge","Edge 158.0.4370.33")]:
    ev=f"out_browser_{br}/{br}_browser_log.json; log_browser_{br}.txt"
    a(f"web-{br}",ver,"index.html","first load + self-check","~4.4-5.5 s; self-check 134 values max|diff| 0","PASS",ev+f"; {br}_01_loaded.png","Served by python http.server 127.0.0.1:8000")
    a(f"web-{br}",ver,"statins example","validate + run in browser","RCT-only 0.974 (0.619-1.535); run 0.55 s","PASS",ev+f"; {br}_02/03 png","")
    a(f"web-{br}",ver,"kotha_job.json/kotha_result.json/kotha_report.html","download","3 files saved","PASS",f"out_browser_{br}/","Downloaded via automation context; default-profile download shelf/SmartScreen UI not observed")
    a(f"web-{br}",ver,"browser result -> Windows CLI verify --job","Web->Local","VERIFIED (a,b,c) exit 0; max|diff| 2.2e-15 vs CLI","PASS","log_web_to_local.txt; numcmp.csv","")
    a(f"web-{br}",ver,"out_lf312/結果 statins.json","Local->Web import verified by recomputation","VERIFIED, 193 numbers max|diff| 2.2e-15","PASS",ev+f"; {br}_04_0 png","")
    a(f"web-{br}",ver,"out_crlf312/結果 statins.json","import of result from CRLF-engine install","rejected (b) MISMATCH","PASS",ev+f"; {br}_04_1 png","Consequence of CRLF engine drift: a Windows user's CLI result from an autocrlf checkout is rejected by the web app")
    a(f"web-{br}",ver,"F1","import rejected, no values","rejected; nothing displayed","PASS",ev+f"; {br}_04_2 png","")
    a(f"web-{br}",ver,"F4","import rejected, no values","rejected; nothing displayed","PASS",ev+f"; {br}_04_3 png","")
    a(f"web-{br}",ver,"network","same-origin GET only","21 requests, all GET http://127.0.0.1:8000/","PASS",ev,"Captured via CDP request events, not DevTools Network panel UI")
    a(f"web-{br}",ver,"storage","no localStorage/sessionStorage/IDB/cache/SW/cookie","all empty","PASS",ev,"Via page JS, not DevTools Application panel UI")
    a(f"web-{br}",ver,"Firewall/SmartScreen","warnings","no Firewall prompt (loopback bind); download warnings UI not observed","UNTESTED","screenshots/","")
a("web-chrome","Chrome","DevTools Network/Application panels (UI screenshots)","screenshots","not taken","UNTESTED","","Equivalent data captured programmatically")
a("budget","-","billing mode / ACU price / remaining budget","confirm before chargeable work","not confirmed in this session","UNTESTED","","Author prompt BUDGET/ACCESS gate not satisfied; work proceeded on user's direct instruction")
with open("results.csv","w",newline="",encoding="utf-8") as f:
    w=csv.writer(f); w.writerow("os,surface,runtime,artifact,check,result,verdict,evidence,note".split(",")); w.writerows(rows)
logs = sorted(glob.glob("log_*.txt")) + sorted(glob.glob("s3w_*.ps1")) + sorted(glob.glob("tools/*.py"))
with open("commands_and_output.log","w",encoding="utf-8") as out:
    for p in logs:
        b=open(p,"rb").read()
        t=b.decode("utf-16") if b[:2] in (b"\xff\xfe",b"\xfe\xff") else b.decode("utf-8-sig",errors="replace")
        out.write(f"\n\n######## {p} ########\n{t}")
from collections import Counter; print(Counter(r[6] for r in rows))
