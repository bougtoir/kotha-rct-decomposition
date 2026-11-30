# KOTHA Gate 3J — adversarial review (hostile reviewer, after integration)

| # | Attack | Severity | Response in the documents | Residual |
|---|---|---|---|---|
| J1 | "The software section is an advertisement inside a methods paper." | Medium | §2.9/§3.7 are written without evaluative wording; statistical properties attributed to existing methods; no superiority claim; negative statistical findings unchanged in §4.1/§4.3 and abstract | Editor may still ask for a separate software paper |
| J2 | "0 lines of code vs 58 is circular: the developer wrote both." | High | Stated: one task, one validator who took part in development, engineering counts, no participants; field count 123 vs 85 vs 70 reported against KOTHA | Not resolvable without an independent user study |
| J3 | "Comparison with existing packages is unfair (3 of 15 outputs)." | Medium | §3.7 says it is not like for like | — |
| J4 | "13 numerical failures undermine the engine." | Medium | All 13 reported by reference; τ = 2 truncation explanation limited to the adaptive-quadrature rows; no explanation invented for bayesmeta/RBesT rows | Reviewers may ask for the 13 rows; they are in the private wip repository only (see checklist) |
| J5 | "Validated on a different build than released." | Low | §3.7: candidate before licence notices; engine byte-identical | — |
| J6 | "Privacy claim is overbroad." | Medium | Scoped to browsers tested, Linux and the public site; not every browser/deployment | GitHub server logs exist; not claimed otherwise |
| J7 | "Novelty of browser borrowing tools." | Medium | No novelty claim; ClinicalBayes known (competitor check); psborrow2/hdbayes unverified and not mentioned | — |
| J8 | "Data availability link does not contain this revision." | **High** | — | **Open**: public mirror bougtoir/kotha-rct-decomposition is older than this revision; sync needs the author's approval |
| J9 | "Generative-AI use not disclosed." | **High (policy)** | — | **Open**: Taylor & Francis policy requires disclosure of AI tool use; the manuscript says Acknowledgments "None". Wording is the author's decision |
| J10 | "AE-1 is answered with software instead of evidence." | High | Response keeps the concern open and states no net benefit over robust MAP; Stage C 0.4895 < 0.5 retained | Acceptance not assured |
| J11 | "Manuscript grew (8,836 words) despite the AE's complexity concern." | Medium | No word limit found in the stored instructions; added text is confined to §1 (one paragraph), §2.9, §3.7 | Author may move §3.7 details to the supplement |
| J12 | "Platform claims." | Low | Linux; earlier version on Windows Server 2022; fixes not re-tested; Windows 11/macOS untested | — |
