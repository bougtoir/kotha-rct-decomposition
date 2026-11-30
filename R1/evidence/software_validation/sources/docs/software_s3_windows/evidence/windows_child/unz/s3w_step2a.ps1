$ErrorActionPreference='Continue'; [Console]::OutputEncoding=[Text.Encoding]::UTF8
$root = "$env:USERPROFILE\Desktop\KOTHA 検証 S3R"; Set-Location "$root\wip"
$pkg="rct-decomposition\R1\kotha_pkg"
"### build venv 3.12 $(Get-Date -Format o)"
py -3.12 -m venv "$root\b312"; & "$root\b312\Scripts\python.exe" -m pip install -q build 2>&1
$t=Measure-Command { & "$root\b312\Scripts\python.exe" -m build $pkg --outdir "$root\dist312" 2>&1 | Select -Last 3 | Out-Host }; "build secs=$($t.TotalSeconds)"
Get-ChildItem "$root\dist312" | % { "$($_.Name) $((Get-FileHash $_.FullName).Hash)" }
"### wheel venv w $(Get-Date -Format o)"
py -3.12 -m venv "$root\w"
$t=Measure-Command { & "$root\w\Scripts\python.exe" -m pip install -q (Get-ChildItem "$root\dist312\*.whl")[0].FullName pytest jsonschema 2>&1 | Out-Host }; "install secs=$($t.TotalSeconds)"
& "$root\w\Scripts\python.exe" -V; & "$root\w\Scripts\python.exe" -m pip list 2>$null | Select-String 'kotha|numpy|scipy|pytest|jsonschema'
"### pytest"
& "$root\w\Scripts\python.exe" -m pytest $pkg\tests -q -p no:cacheprovider 2>&1 | Select -Last 15; "pytest exit=$LASTEXITCODE"