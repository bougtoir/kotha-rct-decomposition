# kotha 0.2.0rc1 (pre-release)

Research use only. Release candidate of the KOTHA decision/reporting workflow for RCT-anchored conditional
borrowing of external aggregate evidence. Not a novel estimator; in the accompanying simulations it showed no
net decision advantage over robust MAP with the same observable screen.

- Source commit: `b1659165b6ba2ecb1dae0fe41c5ddca069724188` (shown by `kotha --version` and in the web-app footer)
- Frozen engine SHA-256: `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef`
- Assets: `kotha-0.2.0rc1-py3-none-any.whl`, `kotha-0.2.0rc1.tar.gz`, `SHA256SUMS`
- Web app: https://bougtoir.github.io/kotha/ (built from the same commit; `manifest.json` lists every file with its SHA-256)
- Tested on Linux (Python 3.10–3.13; Chromium, Edge, Firefox, WebKit, Pixel 7 and iPhone 13 emulation). Version 0.1.0
  ran natively on Windows Server 2022; the 0.2.0rc1 Windows fixes were not re-run on Windows. Windows 11 and macOS
  were not tested. No study with human users has been done.
- Licence: MIT for KOTHA code only. Pyodide is MPL-2.0; it and the other bundled runtime and numerical components
  (CPython, NumPy, SciPy, OpenBLAS/reference LAPACK, libf2c and others) keep their own licences, listed in
  `webapp/third_party/NOTICES.md`. The third-party audit was targeted, not a full SBOM.
- Changes: `kotha_pkg/CHANGELOG.md`. In addition to the entries there, this commit adds the notice files for the
  components bundled in the NumPy, SciPy and OpenBLAS WebAssembly builds (no code or numerical change).
