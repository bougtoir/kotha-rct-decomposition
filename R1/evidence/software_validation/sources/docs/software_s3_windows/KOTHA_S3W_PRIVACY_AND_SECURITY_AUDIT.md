# KOTHA S3-W — privacy and security audit (Windows Server 2022, native)

Evidence: `evidence/windows_child/unz/out_browser_{chrome,edge}/*_browser_log.json`, `log_browser_*.txt`.

* Network (Chrome 156, Edge 158): 21 requests per browser, all `GET http://127.0.0.1:8000/…` (same origin, local `http.server`). No POST, no third-party host. Captured programmatically (CDP / page JS), not from the DevTools panel UI.
* Storage after the run: localStorage, sessionStorage, IndexedDB, Cache Storage, Service Workers, cookies all empty (IndexedDB was enumerated here, unlike the Linux S3-R run).
* Windows Defender Firewall: no prompt for the loopback-bound server. SmartScreen / download warnings: not observable in the automation profile — UNTESTED.
* Tampering: CLI rejected F0–F9 (exit 3); browsers rejected F1 and F4 with no values rendered; F10 is accepted without the original job and rejected with it (exit 3, `E_INPUT_HASH`) — the documented limitation, reproduced on Windows.
* New Windows-specific integrity observation: a default CRLF checkout changes the engine file, and results produced by that install are rejected by the web app and on Linux (recomputation mismatch). The rejection is safe behaviour; the defect is that the default Windows install path produces an engine that differs from the frozen one (defect 1).
* Authenticity: VERIFIED is not a signature or proof of authorship or provenance.
* No deployment was made; nothing here is evidence about a public deployment. Pyodide licence discrepancy (MPL-2.0 vs Apache-2.0) remains open.
