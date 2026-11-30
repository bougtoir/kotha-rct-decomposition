param([string]$Tree,[string]$V,[string]$Tag,[string]$Py="3.12",[switch]$Build)
$ErrorActionPreference='Continue'; [Console]::OutputEncoding=[Text.Encoding]::UTF8
$root = "$env:USERPROFILE\Desktop\KOTHA 検証 S3R"; Set-Location "$root\$Tree"
$pkg="rct-decomposition\R1\kotha_pkg"
if ($Build) {
 "### [$Tag] build Python $Py from $Tree $(Get-Date -Format o)"
 py -$Py -m venv "$root\b$Tag"; & "$root\b$Tag\Scripts\python.exe" -m pip install -q --disable-pip-version-check build 2>&1 | Out-Null
 & "$root\b$Tag\Scripts\python.exe" -m build $pkg --outdir "$root\dist_$Tag" 2>&1 | Select -Last 1
 Get-ChildItem "$root\dist_$Tag" | % { "$($_.Name) sha256=$((Get-FileHash $_.FullName).Hash)" }
 py -$Py -m venv "$root\$V"
 $t=Measure-Command { & "$root\$V\Scripts\python.exe" -m pip install -q --disable-pip-version-check (Get-ChildItem "$root\dist_$Tag\*.whl")[0].FullName pytest jsonschema 2>&1 | Out-Null }; "install wheel secs=$($t.TotalSeconds)"
 & "$root\$V\Scripts\python.exe" -V
 "### [$Tag] pytest"
 & "$root\$V\Scripts\python.exe" -m pytest $pkg\tests -q -p no:cacheprovider 2>&1 | Select -Last 4; "pytest exit=$LASTEXITCODE"
}
$k="$root\$V\Scripts\kotha.exe"; $ex="$root\$Tree\$pkg\examples"; $o="$root\out_$Tag"; New-Item -ItemType Directory -Force $o | Out-Null
& $k --version
foreach ($n in "statins","magnesium","synthetic_credible","synthetic_not_credible") {
 "### [$Tag] example $n"
 & $k validate "$ex\${n}_job.json" 2>&1 | Select -Last 3; "validate exit=$LASTEXITCODE"
 & $k run "$ex\${n}_job.json" --output "$o\結果 $n.json" --report "$o\報告 $n.html" 2>&1 | Select -Last 3; "run exit=$LASTEXITCODE"
 & $k report "$o\結果 $n.json" --output "$o\再報告 $n.html" 2>&1 | Select -Last 2; "report exit=$LASTEXITCODE"
 & $k verify "$o\結果 $n.json" --job "$ex\${n}_job.json" 2>&1 | Select -Last 3; "verify(own,--job) exit=$LASTEXITCODE"
 & $k verify "$ex\${n}_result.json" 2>&1 | Select -Last 3; "verify(shipped Linux example result) exit=$LASTEXITCODE"
}
"### [$Tag] forged"
Get-ChildItem "$root\branch_tip\rct-decomposition\R1\docs\software_s3_repair\evidence\forged\*.json" | % { $out = & $k verify $_.FullName 2>&1; "$($_.Name) exit=$LASTEXITCODE :: $(($out | Select -Last 1))" }
$f10="$root\branch_tip\rct-decomposition\R1\docs\software_s3_repair\evidence\forged\F10_stagec_changed_consistent_rerun.json"
$out = & $k verify $f10 --job "$ex\statins_job.json" 2>&1; "F10 --job statins_job exit=$LASTEXITCODE :: $(($out|Select -Last 2) -join ' | ')"
"### [$Tag] error inputs"
$out = & $k verify "$o\存在しない ファイル.json" 2>&1; "missing exit=$LASTEXITCODE"; $out
'{"schema_version": 1, "broken": ' | Set-Content -Encoding UTF8 "$o\壊れた JSON.json"
$out = & $k verify "$o\壊れた JSON.json" 2>&1; "malformed verify exit=$LASTEXITCODE"; $out
$out = & $k validate "$o\壊れた JSON.json" 2>&1; "malformed validate exit=$LASTEXITCODE"; $out
$out = & $k run "$o\壊れた JSON.json" --output "$o\x.json" 2>&1; "malformed run exit=$LASTEXITCODE"; $out