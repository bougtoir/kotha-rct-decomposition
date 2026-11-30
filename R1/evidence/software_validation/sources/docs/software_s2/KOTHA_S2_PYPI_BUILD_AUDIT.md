# KOTHA S2 — Python package build audit (PyPI-ready, not published)

Script: `R1/kotha_pkg/tools/package_audit.sh`. Logs: `R1/kotha_pkg/docs/logs/package_build_audit_s2.log`, `wheel_install_smoke.log`.

## Build

- Layout: `src/kotha/`, `pyproject.toml` (setuptools backend), `README.md`, `LICENSE` (proposed MIT), `CITATION.cff`, `tests/`, `examples/`, `tools/`, `docs/`.
- Built by `R1/webapp/build.py` with `python -m build` (isolated build environment) from a staged copy, so the same source produces the wheel and the browser ZIP. `_build_info.json` records `source_commit fc5753d4bcc02528e97f35ad75eed9f8bb9b7daf`, `source_dirty false`.
- Dependencies: `numpy`, `scipy`; `Requires-Python >=3.10`. Entry point `kotha = kotha.cli:main`.

| Artefact | Bytes | SHA-256 |
|---|---:|---|
| `kotha-0.1.0-py3-none-any.whl` | 27,231 | `39a16468e7bebfe616d20d05f259f68349a7a72dec882cea77958d832bf26151` |
| `kotha-0.1.0.tar.gz` | 26,891 | `888e5cada15eb88c009eab911d5e65c5fc10d0961bf225efbeb92772fa6a5c91` |
| browser `py/kotha-src.zip` | 25,686 | `8da1d694b8549ad1e6f9aee862891f7de879281eaef0b7f260fe41930ef80116` |
| engine in wheel / sdist / R1 | — | `7b7d07f4bf6e29833ea869e82db5141258a8408682aa2f3ddd1e6059a8a2e7ef` (all three identical) |

Wheels are not bit-reproducible across builds because `_build_info.json` embeds the commit and archive timestamps differ; the engine and module sources are identical.

## Checks

| Check | Result |
|---|---|
| `twine check` (metadata, README rendering) wheel and sdist | PASSED |
| Wheel contents | `kotha/*.py`, `_engine/kotha_borrow.py`, `schemas/*.json`, `_build_info.json`, dist-info with LICENSE; no tests, data or PDFs |
| sdist contents | package source, tests, LICENSE, README, pyproject |
| Fresh venv (Python 3.10.12) install of the wheel | installs numpy 2.2.6, scipy 1.15.3; `kotha --version` → 0.1.0 |
| CLI on 4 examples in the fresh venv | validate, run, report, verify all succeed; results identical to fixtures (max diff 0), input hashes equal, `access_path python-cli` |
| Test suite (`pytest`) | 40 passed |

Not tested: Windows and macOS installation; Python 3.11–3.13 on CPython; installation from the sdist in a fresh venv; NumPy < 2.

## Name availability (checked 2026-11-22T06:35Z, nothing reserved)

| Name | Check | Result |
|---|---|---|
| PyPI `kotha` | `GET https://pypi.org/pypi/kotha/json` | 404 (not registered at that time) |
| TestPyPI `kotha` | `GET https://test.pypi.org/pypi/kotha/json` | 404 |
| GitHub `bougtoir/kotha` | `GET https://api.github.com/repos/bougtoir/kotha` | 404 (does not exist or not public) |

A 404 does not secure the name; it can be taken at any time and PyPI may block similar names. No account, upload or repository was created.
