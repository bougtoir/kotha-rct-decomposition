# KOTHA S4 — adversarial review

| # | Challenge | Response | Residual |
|---|---|---|---|
| 1 | "The Windows defects are fixed" — on what evidence? | Only Linux evidence: git autocrlf simulation, strict cp1252 stream, `ntpath` unit test, local runtime directory. No native rerun (`WINDOWS REPAIR NOT NATIVELY RE-TESTED`) | A native Windows rerun of the S3-W FAIL rows would be needed to say "fixed on Windows" |
| 2 | Windows Server 2022 ≠ Windows 11 | Agreed. Windows 11 UNTESTED; S3-W closed with limitations, not PASS | Client-specific behaviour (SmartScreen, Store Python, default PowerShell profile) unknown |
| 3 | Did `.gitattributes` silently rewrite the frozen engine or ledger? | No: the attributes do not change repository blobs (no renormalisation diff); hashes identical in all fresh clones | — |
| 4 | Could `backslashreplace` hide an error? | It applies only to display of unencodable characters on a strict stream; exceptions and exit codes are untouched (missing file and bad JSON still exit 2 with a message, no traceback) | Users on cp1252 consoles see escaped file names in messages |
| 5 | Does accepting a BOM change provenance or hashes? | No: hash is over canonical JSON; test shows identical parsed job and `input_hash` | A BOM-carrying job is not byte-identical to its BOM-free twin; KOTHA never claimed byte identity of job files |
| 6 | Is `--runtime-dir` a way around TLS? | It replaces the transport, not the integrity check: every file must match the SHA-256 recorded in the S2 acquisition ledger, which was itself obtained over verified TLS | The trust root is the committed ledger |
| 7 | Version bump breaks old results | Intended: version is part of the recomputed result; 0.1.0 results fail with a clear `E_RECOMPUTE software.kotha_version` | Users must re-run old jobs; documented in CHANGELOG |
| 8 | QC was run on d36af1b70, not the final commit | The full matrix ran on d36af1b70; a6c159acb differs only in docs and `.gitattributes`; the final commit was re-checked (hashes, raw ledgers, CRLF scan, build, twine, smoke test, verbose pytest on Python 3.12) | The browser and multi-Python matrix were not repeated on a6c159acb |
| 9 | 13 numerical FAIL rows | Retained exactly; tolerances unchanged; explanations remain dated protocol deviations | The N5 τ truncation at 2 is a property of the frozen engine and must be disclosed |
| 10 | Pyodide licence "resolved" by citing a GitHub PR? | The repository LICENSE is MPL-2.0 at the shipped tag, and the maintainers corrected the conflicting metadata field; evidence persisted with SHA-256 | Published 0.26.4 metadata still reads Apache-2.0; `pyodide.asm.wasm` not audited per component; not legal advice |
| 11 | Privacy claims rely on an emulated environment | Network/storage probes were real browser engines (Chromium, Firefox, WebKit) on Linux; Windows Server 2022 for 0.1.0 | Not repeated on Windows for 0.2.0rc1; host access logs after deployment are outside KOTHA's control |
| 12 | Overclaiming in docs | Overclaim review found no claim of improved decisions, superiority over robust MAP, burden reduction, causal validation or Windows 11 support | Must be repeated for any manuscript text |
| 13 | Raw data ledger integrity on Windows | S4 found 57 raw files that would not match their ledger after an autocrlf checkout; fixed with `data/raw/** -text` | Previously distributed ZIPs were built on Linux and unaffected |
| 14 | Devin Review | Runs on earlier PR #857 commits failed without job IDs or logs; not counted as a review pass | Human review of the PR remains necessary |
