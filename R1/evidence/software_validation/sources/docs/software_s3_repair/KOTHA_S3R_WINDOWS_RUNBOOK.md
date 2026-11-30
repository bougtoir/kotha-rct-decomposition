# KOTHA S3-R — Windows 11 native validation runbook

Status at the time of writing: **WINDOWS VALIDATION PENDING**. No Windows test has been run. Linux results must not be reported as Windows results; Wine, user-agent spoofing and Linux Edge are not substitutes.

## Environment (record each item)
Windows 11 edition/build (`winver`), architecture; PowerShell version (`$PSVersionTable`); execution policy (`Get-ExecutionPolicy -List`); Python 3.11 and 3.12 from python.org (`py -0p`); Git for Windows (`git --version`, `git config core.autocrlf`); Chrome and Edge versions; locale (`Get-Culture`), code page (`chcp`).

## Steps (PowerShell)
```powershell
$root = "$env:USERPROFILE\Desktop\KOTHA 検証 S3R"          # Japanese characters + space on purpose
New-Item -ItemType Directory -Force $root | Out-Null; Set-Location $root
git clone https://github.com/bougtoir/wip.git repo; Set-Location repo
git checkout <S3-R commit>; git rev-parse HEAD
Get-FileHash rct-decomposition\R1\code\kotha_borrow.py -Algorithm SHA256   # expect 7b7d07f4…a2e7ef
Get-FileHash rct-decomposition\R1\results\numerical_ledger_R1.json -Algorithm SHA256   # expect 291aca4a…edcdf0
foreach ($v in "3.11","3.12") {
  py -$v -m venv "$root\venv$v"; & "$root\venv$v\Scripts\python.exe" -m pip install -r rct-decomposition\R1\webapp\requirements-build.txt
  Set-Location rct-decomposition\R1\kotha_pkg; & "$root\venv$v\Scripts\python.exe" -m build; Set-Location ..\..\..
}
# wheel and sdist, each in its own fresh venv
py -3.12 -m venv "$root\w"; & "$root\w\Scripts\pip.exe" install (Get-ChildItem rct-decomposition\R1\kotha_pkg\dist\*.whl)[0].FullName "pytest" "jsonschema"
py -3.12 -m venv "$root\s"; & "$root\s\Scripts\pip.exe" install (Get-ChildItem rct-decomposition\R1\kotha_pkg\dist\*.tar.gz)[0].FullName "pytest" "jsonschema"
& "$root\w\Scripts\python.exe" -m pytest rct-decomposition\R1\kotha_pkg\tests -q        # expect 57 passed
$k = "$root\w\Scripts\kotha.exe"; $ex = "rct-decomposition\R1\kotha_pkg\examples"
& $k validate "$ex\statins_job.json"; & $k run "$ex\statins_job.json" --output "$root\結果 statins.json" --report "$root\報告 statins.html"
& $k verify "$root\結果 statins.json" --job "$ex\statins_job.json"; "exit=$LASTEXITCODE"     # expect 0
Get-ChildItem rct-decomposition\R1\docs\software_s3_repair\evidence\forged\*.json | ForEach-Object { & $k verify $_.FullName | Out-Null; "$($_.Name) exit=$LASTEXITCODE" }   # F0–F9 expect 3, F10/G1/G2 expect 0
& $k verify "$root\nonexistent.json"; "exit=$LASTEXITCODE"                                 # expect 2, no traceback
```
CRLF / UTF-8: save a copy of `statins_job.json` with CRLF line endings and with a UTF-8 BOM (`Set-Content -Encoding utf8BOM` in PowerShell 7; `-Encoding UTF8` in Windows PowerShell 5.1 writes a BOM); run `validate` and `run` on both and record behaviour.

## Browser (Chrome and Edge, Windows native)
Serve the bundle: `& "$root\w\Scripts\python.exe" -m http.server 8000 -d rct-decomposition\R1\webapp\dist`. Allow or record the Windows Defender Firewall prompt. In each browser: first load time; open `examples\statins_job.json` through the file dialog from the Japanese/space path; validate; run; download job, result and report (record SmartScreen / download warnings and the saved file names); import the CLI result from the Windows run (expect VERIFIED by recomputation) and the forged files (expect rejection, nothing rendered); DevTools Network: only same-origin GET; Application tab: no storage written.

## Cross-platform numerical equality
Copy the Windows `結果 statins.json` and the browser result to the Linux validator; compare all numeric leaves with the Linux results using `R1/kotha_pkg/tools/s3_independent/compare.py` logic (|Δ| ≤ 1e-10), and confirm `input_hash`, engine SHA and `analysis_id` are identical.

## Record
One row per check in `KOTHA_S3R_PLATFORM_MATRIX.csv` with `platform = Windows 11 <build>`, exit codes, screenshots of dialogs/warnings, and logs. Report anything not done as UNTESTED.
