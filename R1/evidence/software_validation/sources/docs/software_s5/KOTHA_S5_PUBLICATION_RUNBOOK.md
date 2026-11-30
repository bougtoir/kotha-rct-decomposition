# KOTHA S5 — Publication runbook (NOT EXECUTED)

Every step below requires the matching YES on `KOTHA_S5_AUTHOR_APPROVAL_CARD.md`. Nothing here has been run.
Order matters: C → D → E/G → F → H.

## Source of truth

| Item | Value |
|---|---|
| Development source | `bougtoir/wip` branch `devin/1795371100-kotha-software-s5` (stacked on PRs #854–#858), export commit `81265e16a1240678a44e60ec1462e70968699c4b` |
| Staged public tree | local repository `<local>`, single commit `e1f6dfc9e29a03c62b294179408547186e03f66f` on `main` (also delivered as `kotha_staged_repo.bundle`) |
| Artefacts built from the staged commit | wheel `af533b03…4c57`, sdist `398aad5a…e06a`, web build (`manifest.json` lists 39 files) — see `KOTHA_S5_REPRODUCIBLE_BUILD_AND_ARTIFACT_CHECKSUMS.md` |

Pushing the staged commit unchanged keeps the source commit embedded in the artefacts (`e1f6dfc9…`) valid.
If the tree is re-committed (other author identity, edits), rebuild with `SOURCE_DATE_EPOCH=$(git log -1 --format=%ct) python webapp/build.py --runtime-dir DIR` and re-verify.

## C. Create `bougtoir/kotha` and publish the staged tree

```
gh repo create bougtoir/kotha --public --description "RCT-anchored conditional borrowing workflow (research use only)"
git clone kotha_staged_repo.bundle kotha && cd kotha
git remote set-url origin https://github.com/bougtoir/kotha.git && git push -u origin main
```
Then: enable private vulnerability reporting; check the `Tests` workflow passes on Python 3.10–3.13.

## D. Relationship to the `bougtoir/wip` PR stack

Option D1: merge #854 → #855 → #856 → #857 → #858 → S5 PR in order (each is based on the previous branch).
Option D2: do not merge; the public repository is the release-export route from S5 commit `81265e16`, recorded in `docs/PROVENANCE.md`.
Either way the public tree must be byte-identical to `docs/EXPORT_MANIFEST.csv`.

## E. GitHub Pages

Settings → Pages → Source: GitHub Actions. Actions → "Deploy web app to GitHub Pages (manual)" → Run workflow.
The workflow fetches Pyodide over TLS, checks every file against the ledger and `manifest.json`, and deploys.
Check after deploy: the footer shows `kotha 0.2.0rc1 · … · source commit e1f6dfc9…`; `downloads/kotha-0.2.0rc1-py3-none-any.whl` SHA-256 equals the release wheel; browser devtools show only same-origin requests.

## G. GitHub release/tag and Zenodo

1. (Zenodo, only if G = YES) Log in to Zenodo with GitHub and switch on `bougtoir/kotha`. From then on **every published GitHub release creates a Zenodo deposit automatically**; `.zenodo.json` supplies the metadata.
2. `git tag -a v0.2.0rc1 e1f6dfc9 -m "kotha 0.2.0rc1"` ; `git push origin v0.2.0rc1`
3. `gh release create v0.2.0rc1 --prerelease --title "kotha 0.2.0rc1" --notes-file RELEASE_NOTES.md kotha-0.2.0rc1-py3-none-any.whl kotha-0.2.0rc1.tar.gz SHA256SUMS`
4. After Zenodo shows the DOI: add it to `CITATION.cff`/README in a follow-up commit. Never write a DOI before the deposit exists.

## F. TestPyPI / PyPI (separate decisions)

1. On test.pypi.org / pypi.org: add a pending trusted publisher — owner `bougtoir`, repository `kotha`, workflow `pypi.yml`, environment `testpypi` (or `pypi`). No API token is created or stored.
2. GitHub: Settings → Environments → create `testpypi` and `pypi`, each with the author as required reviewer.
3. Actions → "Publish release assets to (Test)PyPI (manual)" → tag `v0.2.0rc1`, target `testpypi`. The job downloads the release's wheel/sdist, checks `SHA256SUMS`, refuses any downloaded file not listed there, and uploads.
4. Check: `pip install --pre -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple kotha==0.2.0rc1`, then `kotha --version`.
5. Production PyPI only after a separate YES: same workflow, target `pypi`. PyPI versions cannot be re-uploaded.

## H. JBS Gate 3I software statement

Only after C/E/F/G are done and independently checked; use only rows marked SUPPORTED in `KOTHA_S5_JBS_CLAIM_EVIDENCE_MATRIX.md`.

## Rollback

Pages: disable Pages or re-run from an earlier commit. GitHub release: delete release/tag (a Zenodo version cannot be deleted, only superseded). PyPI: yank the release (files cannot be replaced).
