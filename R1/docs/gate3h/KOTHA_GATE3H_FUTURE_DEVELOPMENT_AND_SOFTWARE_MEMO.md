# Gate 3H — Future development and software decision memo (not implemented)

Status: PROPOSAL. Nothing in this memo was built, deployed or published. The JBS manuscript does not depend on it.

## 1. Before any originality claim
Audit RBesT, psborrow2, BayesPPD, bayesmeta and any web front-ends (e.g., Shiny apps for robust MAP) for: estimand entry, design-credibility inputs, RCT-only benchmark, tipping-point reporting, provenance capture. A software paper may claim only the combination of features shown to be absent elsewhere.

## 2. Minimal functional scope (candidate)
- Inputs: target estimand; trial and external estimates (log scale, SE or CI with level); Stage B information inputs; Stage C inputs (negative-control estimates, case-mix descriptors); source provenance (DOI, locator, verification level).
- Outputs: RCT-only result (always first); robust MAP result over a weight grid; tipping weight; compatibility p; Stage C flags; trial-size illustration; a downloadable report including provenance.
- Explicit nonclaims: no automatic causal approval; no recommendation to borrow without a recorded design judgement; no clinical decision support.

## 3. Architecture
- GitHub Pages is static: computation must run client-side (JavaScript/WebAssembly, e.g., Pyodide) or be precomputed. The current engine uses grid quadrature (no MCMC), which is plausibly feasible in-browser, but performance must be benchmarked before any claim. No browser MCMC is promised.
- Optional reusable Python engine extracted from `code/kotha_borrow.py`, with the existing tests.

## 4. Evaluation metrics (before any publication)
1. Numerical agreement with validated Python output on the two clinical examples and a sample of simulation scenarios (prespecified tolerance).
2. Setup steps and number of user operations for a standard analysis.
3. Provenance completeness (fraction of inputs with source locator and verification level).
4. Invalid-input handling (CI level mismatch, nonpositive SE, inconsistent scales).
5. Optional prospective usability test with independent analysts; required before any claim of reduced burden.

## 5. Release
Versioned GitHub Release and Zenodo DOI only if the tool is actually published; public repository name must not contain a journal name. A Software Impacts submission would follow, not precede, the evaluation above.
