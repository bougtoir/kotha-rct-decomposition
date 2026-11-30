# KOTHA S3-W — adversarial review

* **"Windows validated" would be an overclaim.** The machine was Windows Server 2022. Server and Windows 11 share the NT kernel and the browsers, but they differ in editions, default policies, SmartScreen, and user setups. Allowed wording: "tested natively on Windows Server 2022 (Chrome 156, Edge 158)". Windows 11 remains pending.
* **A Windows user following the README would fail.** Defects 1–3 hit the default Git, console encoding, and the build script. The passing results needed an LF extraction, `PYTHONIOENCODING`, and an out-of-repo manifest script. Any claim like "works on Windows" must wait until these are fixed and re-tested.
* **Defect 1 is also a reproducibility hazard.** The engine identity check depends on byte-level hashing, and a CRLF engine is computationally identical but fails identity. The tool rejects such results, which is safe, but users will see "mismatch" for honest work. The fix belongs in `.gitattributes`, not in loosening the check.
* **The browser evidence is automation-driven.** Network and storage were read programmatically, not from DevTools panels. Downloads ran in an automation profile, so SmartScreen and download prompts were not seen.
* **The numerical agreement is real but narrow.** 12 LF results matched on Linux (max |Δ| 2.2e-15) across four examples. That does not test other inputs or the bayesmeta/RBesT/N5 FAIL rows, which stay as recorded.
* **The budget gate inside the child was not re-checked.** The child did not query billing. The parent applied the author's time box instead, and the measured cost comes only from the author reading the usage page.
* AE-1 unchanged (0.4895 < 0.5). Nothing here bears on statistical benefit or user burden.
