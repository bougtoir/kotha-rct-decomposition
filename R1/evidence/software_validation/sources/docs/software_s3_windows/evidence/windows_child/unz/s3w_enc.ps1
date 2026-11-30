$ErrorActionPreference='Continue'; [Console]::OutputEncoding=[Text.Encoding]::UTF8
$root="$env:USERPROFILE\Desktop\KOTHA 検証 S3R"; $k="$root\wl\Scripts\kotha.exe"; $ex="$root\wip_lf\rct-decomposition\R1\kotha_pkg\examples"; $o="$root\out_lf312_enc"; New-Item -ItemType Directory -Force $o | Out-Null
"### stdout encoding probe: python sys.stdout.encoding when piped"; & "$root\wl\Scripts\python.exe" -c "import sys,locale;print(sys.stdout.encoding, locale.getpreferredencoding())"
"### run statins, stdout to real console window (Start-Process, no redirection)"
$p = Start-Process -FilePath $k -ArgumentList @('run', "`"$ex\statins_job.json`"", '--output', "`"$o\結果 statins console.json`"", '--report', "`"$o\報告 statins console.html`"") -Wait -PassThru; "console-window run exit=$($p.ExitCode)"
"### run statins piped with PYTHONIOENCODING=utf-8 (workaround)"
$env:PYTHONIOENCODING='utf-8'; & $k run "$ex\statins_job.json" --output "$o\結果 statins utf8.json" --report "$o\報告 statins utf8.html" 2>&1; "piped+PYTHONIOENCODING run exit=$LASTEXITCODE"; Remove-Item Env:PYTHONIOENCODING
"### run statins piped, ASCII output path (control)"
& $k run "$ex\statins_job.json" --output "$o\ascii_statins.json" --report "$o\ascii_statins.html" 2>&1; "piped ascii-path run exit=$LASTEXITCODE"
"### malformed JSON without BOM"
[IO.File]::WriteAllText("$o\壊れた noBOM.json", '{"schema_version": 1, "broken": ', [Text.UTF8Encoding]::new($false))
$out = & $k verify "$o\壊れた noBOM.json" 2>&1; "malformed(noBOM) verify exit=$LASTEXITCODE"; $out | % { "$_" }
$out = & $k validate "$o\壊れた noBOM.json" 2>&1; "malformed(noBOM) validate exit=$LASTEXITCODE"; $out | % { "$_" }
"### CRLF and BOM copies of statins_job.json"
$txt=[IO.File]::ReadAllText("$ex\statins_job.json"); $crlf=$txt -replace "`r?`n","`r`n"
[IO.File]::WriteAllText("$o\statins_job CRLF.json",$crlf,[Text.UTF8Encoding]::new($false))
[IO.File]::WriteAllText("$o\statins_job BOM.json",$txt,[Text.UTF8Encoding]::new($true))
Get-Content -Raw "$ex\statins_job.json" | Set-Content -Encoding UTF8 "$o\statins_job PS51-SetContent-UTF8.json"
foreach ($f in "statins_job CRLF.json","statins_job BOM.json","statins_job PS51-SetContent-UTF8.json") {
 $b=[IO.File]::ReadAllBytes("$o\$f"); "$f first3bytes=$('{0:X2}{1:X2}{2:X2}' -f $b[0],$b[1],$b[2]) crlf=$([regex]::Matches([Text.Encoding]::UTF8.GetString($b),"`r`n").Count)"
 & $k validate "$o\$f" 2>&1 | Select -Last 1 | % {"$_"}; "validate exit=$LASTEXITCODE"
 $env:PYTHONIOENCODING='utf-8'; & $k run "$o\$f" --output "$o\result_from $f" 2>&1 | Select -Last 2 | % {"$_"}; "run exit=$LASTEXITCODE"; Remove-Item Env:PYTHONIOENCODING
 & $k hash "$o\$f" 2>&1 | % {"$_"}
}
& $k hash "$ex\statins_job.json"
"### PowerShell 7 present?"; Get-Command pwsh -EA SilentlyContinue