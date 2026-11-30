$ErrorActionPreference='Continue'; [Console]::OutputEncoding=[Text.Encoding]::UTF8
$root="$env:USERPROFILE\Desktop\KOTHA 検証 S3R"; Set-Location "$root\wip_lf"; $pkg="rct-decomposition\R1\kotha_pkg"; $ex="$root\wip_lf\$pkg\examples"
"### sdist (LF build, py3.12) in fresh venv s312 $(Get-Date -Format o)"
py -3.12 -m venv "$root\s312"; $t=Measure-Command { & "$root\s312\Scripts\python.exe" -m pip install -q --disable-pip-version-check (Get-ChildItem "$root\dist_lf312\*.tar.gz")[0].FullName pytest jsonschema 2>&1 | Out-Null }; "install sdist secs=$($t.TotalSeconds)"
& "$root\s312\Scripts\python.exe" -m pytest $pkg\tests -q -p no:cacheprovider 2>&1 | Select -Last 2; "pytest exit=$LASTEXITCODE"
$env:PYTHONIOENCODING='utf-8'; & "$root\s312\Scripts\kotha.exe" run "$ex\statins_job.json" --output "$root\out_sdist312\結果 statins.json" --report "$root\out_sdist312\報告 statins.html" 2>&1; "run exit=$LASTEXITCODE"
& "$root\s312\Scripts\kotha.exe" verify "$root\out_sdist312\結果 statins.json" --job "$ex\statins_job.json" 2>&1 | Select -Last 1; "verify exit=$LASTEXITCODE"
"### Python 3.11: build from LF tree + wheel venv w311 $(Get-Date -Format o)"
py -3.11 -m venv "$root\b311"; & "$root\b311\Scripts\python.exe" -m pip install -q --disable-pip-version-check build 2>&1 | Out-Null
& "$root\b311\Scripts\python.exe" -m build $pkg --outdir "$root\dist_lf311" 2>&1 | Select -Last 1
Get-ChildItem "$root\dist_lf311" | % { "$($_.Name) sha256=$((Get-FileHash $_.FullName).Hash)" }
py -3.11 -m venv "$root\w311"; & "$root\w311\Scripts\python.exe" -m pip install -q --disable-pip-version-check (Get-ChildItem "$root\dist_lf311\*.whl")[0].FullName pytest jsonschema 2>&1 | Out-Null
& "$root\w311\Scripts\python.exe" -V
& "$root\w311\Scripts\python.exe" -m pytest $pkg\tests -q -p no:cacheprovider 2>&1 | Select -Last 2; "pytest exit=$LASTEXITCODE"
& "$root\w311\Scripts\kotha.exe" run "$ex\statins_job.json" --output "$root\out_lf311\結果 statins.json" --report "$root\out_lf311\報告 statins.html" 2>&1; "run exit=$LASTEXITCODE"
& "$root\w311\Scripts\kotha.exe" verify "$root\out_lf311\結果 statins.json" --job "$ex\statins_job.json" 2>&1 | Select -Last 1; "verify exit=$LASTEXITCODE"
Remove-Item Env:PYTHONIOENCODING