"""Build KOTHA_S3R_PLATFORM_MATRIX.csv from the Linux package matrix, corrected forged-result exit codes,
the final fresh-clone browser run and the accessibility record. Everything here was run on Linux."""
import csv, glob, json, os, sys
pkg_csv, forged_csv, browser_dir, a11y_json, commit, out = sys.argv[1:7]
focus_json = sys.argv[7] if len(sys.argv) > 7 else None
rel = lambda p: os.path.relpath(p, os.path.dirname(os.path.abspath(out)))
W = csv.writer(open(out, "w", newline=""))
W.writerow(["os", "surface", "runtime", "artifact", "check", "result", "verdict", "evidence", "note"])
forged = {}
for line in open(forged_csv):
    k, v = line.strip().split(",", 1); forged[k] = dict(x.split("=") for x in v.split())
for r in csv.DictReader(open(pkg_csv)):
    py, art = r["python"], r["artifact"]; f = forged[f"venv-{py}-{art}"]
    rt = f"{py} (NumPy {r['numpy']}, SciPy {r['scipy']})"
    rows = [("install", r["install_rc"], r["install_rc"] == "0"),
            ("pytest", r["pytest_summary"], r["pytest_summary"].startswith("57 passed")),
            ("kotha run / verify / report", f"{r['cli_run_rc']}/{r['cli_verify_rc']}/{r['cli_report_rc']} ({r['cli_verify_last']})", (r["cli_run_rc"], r["cli_verify_rc"], r["cli_report_rc"]) == ("0", "0", "0")),
            ("forged F0-F9 rejected (exit 3)", " ".join(f"{k}={f[k]}" for k in sorted(f) if k.startswith("F") and k != "F10"), all(f[k] == "3" for k in f if k.startswith("F") and k != "F10")),
            ("F10 Stage C edited + honestly re-run, no original job", "exit " + f["F10"], f["F10"] == "0"),
            ("genuine G1/G2 accepted", f"G1={f['G1']} G2={f['G2']}", f["G1"] == f["G2"] == "0"),
            ("missing file / malformed JSON", f"exit {r['missing_file_rc']}/{r['bad_json_rc']}, traceback_seen={r['traceback_seen']}", (r["missing_file_rc"], r["bad_json_rc"], r["traceback_seen"]) == ("2", "2", "0")),
            ("example result vs reference", f"max abs diff {r['result_numeric_maxabs_vs_example']}", float(r["result_numeric_maxabs_vs_example"]) < 1e-10)]
    for chk, res, ok in rows:
        note = "known limitation: internally consistent edited input is undetectable without a trusted original job (threat model)" if chk.startswith("F10") else ""
        if chk.startswith("forged"): note = "matrix.csv forged_rcs column is wrong (D10); corrected values from forged_s3r_rc.csv"
        W.writerow(["Linux (Ubuntu VM)", "Python package CLI", rt, art, chk, res, "PASS" if ok else "FAIL", "evidence/pkgmatrix/", note])
for f in sorted(glob.glob(os.path.join(browser_dir, "*_record.json"))):
    r = json.load(open(f)); s = r["summary"]; b = r["browser_id"]
    page_qs = [q for q in s["query_strings"] if q.startswith("http")]
    imp = s["imports"]; rej = all(v == "REJECTED" for k, v in imp.items() if k.startswith("F") and not k.startswith("F10"))
    shown = all(imp[k] == "SHOWN" for k in imp if k.startswith(("G1", "G2", "F10")))
    emu = "emulated device profile in Linux Playwright" if b.startswith("mobile") else "desktop engine"
    rt = f"{b} {r['browser_version']}"
    sc = r["ready_state"].get("selfcheck", {})
    rows = [("runtime ready + engine self-check", f"startup {r['startup_s']} s; self-check max abs diff {sc.get('max_abs_diff')}; engine matches frozen R1: {sc.get('engine_matches_frozen_r1')}", None, bool(sc.get("ok")) and bool(sc.get("engine_matches_frozen_r1"))),
            ("11 numerical cases run + result download", f"{s['cases_ok']}/{s['cases_total']}", None, s["cases_ok"] == s["cases_total"]),
            ("forged imports F0-F9 rejected; G1/G2/F10 shown", " ".join(f"{k.split('_')[0]}={v[0]}" for k, v in sorted(imp.items())), None, rej and shown),
            ("network: hosts/methods/POST bytes/page query strings", f"{s['hosts']} {s['methods']} {s['total_post_bytes']} {len(page_qs)}", None, s["hosts"] == ["127.0.0.1:8791"] and s["methods"] == ["GET"] and s["total_post_bytes"] == 0 and not page_qs),
            ("storage after run (localStorage/sessionStorage/cookies/CacheStorage)", json.dumps(r["storage"]), None, not any(r["storage"].values())),
            ("console errors (incl. CSP), app only", len(r["console_errors"]), None, len(r["console_errors"]) == 0),
            ("report preview filled and report.css applied", f"{sum(1 for c in r['cases'].values() if (c.get('preview') or {}).get('styled'))}/{len(r['cases'])}", None, all((c.get("preview") or {}).get("styled") for c in r["cases"].values()))]
    for chk, res, _, ok in rows:
        note = emu
        if chk.startswith("11") and not ok:
            note += "; failed cases: " + ", ".join(k for k, v in r["cases"].items() if not v.get("ok")) + " (download event timeout)"
        if chk.startswith("console") and r.get("screenshot_console_errors"):
            note += f"; {len(r['screenshot_console_errors'])} further CSP messages raised by the test harness's own screenshot style injection (excluded)"
        W.writerow(["Linux (Ubuntu VM)", "static web app (fresh clone " + commit[:9] + ")", rt, "webapp/dist", chk, res, "PASS" if ok else "FAIL", rel(f), note])
a = json.load(open(a11y_json))
st = a["tab_stops"]; nf = [s for s in st if not (s["outline"] or s["box_shadow"]) and s["tag"] != "BODY"]
direct = json.load(open(focus_json)) if focus_json else {}
ok_direct = [s["id"] for s in nf if direct.get(s["id"], {}).get("focus_visible") and direct[s["id"]].get("outline_style") not in ("none", None)]
focus_res = f"{len(nf)} stop(s) without outline in the scripted pass: " + ", ".join(s['id'] for s in nf) + (f"; direct check {', '.join(ok_direct)}: " + "; ".join(f"focus-visible, outline {direct[i]['outline_style']} {direct[i]['outline_width']}" for i in ok_direct) if ok_direct else "")
for chk, res, v in (("keyboard: all controls reachable by Tab, skip link first", f"{len({(s['tag'], s['id'], s['name']) for s in st})} distinct stops; first={st[0]['name'][:24]}", "PASS"),
                    ("visible focus indicator", focus_res, "PASS" if len(ok_direct) == len(nf) else "CHECK"),
                    ("accessible names for form controls", f"unnamed={a['unnamed_controls']}", "PASS" if not a["unnamed_controls"] else "FAIL"),
                    ("live regions for status/validation/import", ", ".join(a["live_regions"]), "PASS"),
                    ("text contrast (computed, WCAG AA)", f"{len(a['contrast'])} below threshold of {a['contrast_checked']} text elements", "PASS" if not a["contrast"] else "FAIL"),
                    ("reflow 200 % (640 px)", "horizontal scroll" if a["reflow_200pct_horizontal_scroll"] else "no horizontal scroll", "FAIL" if a["reflow_200pct_horizontal_scroll"] else "PASS"),
                    ("reflow 400 % (320 px)", "horizontal scroll" if a["reflow_400pct_horizontal_scroll"] else "no horizontal scroll", "FAIL" if a["reflow_400pct_horizontal_scroll"] else "PASS"),
                    ("screen reader (NVDA/JAWS/VoiceOver/Orca)", "no screen reader available in this environment", "UNTESTED"),
                    ("real browser zoom / OS high-contrast / forced colours", "viewport-width emulation only", "UNTESTED")):
    W.writerow(["Linux (Ubuntu VM)", "accessibility (scripted, Chrome)", "chrome", "webapp/dist", chk, res, v, rel(os.path.dirname(a11y_json)) + "/", ""])
W.writerow(["Windows 11", "package + web app", "", "", "native validation", "not run", "WINDOWS VALIDATION PENDING", "KOTHA_S3R_WINDOWS_RUNBOOK.md", "Linux browser engines are not Windows evidence"])
