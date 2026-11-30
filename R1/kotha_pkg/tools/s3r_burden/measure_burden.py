"""S3-R burden benchmark driver (protocol: docs/software_s3/KOTHA_S3_BURDEN_PROTOCOL_PRESPECIFIED.md, Part 2).
Engineering measures only. Usage: python measure_burden.py <workdir> <kotha_cli> <webapp_dist> <out_csv>"""
import asyncio, csv, functools, http.server, json, os, re, socketserver, statistics, subprocess, sys, threading, time
WD, CLI, DIST, OUT = sys.argv[1:5]; HERE = os.path.dirname(os.path.abspath(__file__)); PORT = 8793
JOB = os.path.join(HERE, "..", "..", "examples", "statins_job.json")

def code_lines(p):
    n = 0
    for ln in open(p, encoding="utf-8"):
        s = ln.strip()
        if s and not s.startswith("#"): n += 1
    return n

def timed(cmd, cwd):
    p = subprocess.run(["/usr/bin/time", "-v"] + cmd, cwd=cwd, capture_output=True, text=True)
    rss = int(re.search(r"Maximum resident set size \(kbytes\): (\d+)", p.stderr).group(1))
    wall = re.search(r"Elapsed \(wall clock\) time \(h:mm:ss or m:ss\): ([\d:.]+)", p.stderr).group(1).split(":")
    return p.returncode, float(wall[-1]) + 60 * float(wall[-2]), rss, p

def repeat(cmd, cwd, n=5):
    timed(cmd, cwd)  # warm-up
    rs = [timed(cmd, cwd) for _ in range(n)]
    return {"rc": [r[0] for r in rs], "wall_median_s": round(statistics.median(r[1] for r in rs), 3),
            "rss_peak_mb": round(max(r[2] for r in rs) / 1024, 1)}

def leaves(x):
    if isinstance(x, dict): return sum(leaves(v) for v in x.values())
    if isinstance(x, list): return sum(leaves(v) for v in x)
    return 0 if x is None else 1

rows = []
job = json.load(open(JOB))
n_csv_fields = sum(1 for e in job["estimates"] for k in ("label", "role", "effect_measure", "estimate", "ci_lower", "ci_upper", "ci_level", "source_doi", "source_locator", "verification_level") if e.get(k) is not None)
n_meta = leaves({"target_estimand": job["target_estimand"], "stage_c": job["stage_c"]})
n_job = leaves({k: v for k, v in job.items() if k not in ("schema", "schema_version", "settings")})

# W1 / W2: R scripts
for w, script, outputs_native, outputs_manual, notes in (
        ("W1", "W1_existing_tools.R", "O1,O2,O6", "", "O6 robust MAP uses tau=0 RCT likelihood and MCMC (gMAP); O3,O4,O5,O7-O15 not produced natively"),
        ("W2", "W2_manual_equivalent.R", "O1,O2", "O3,O4,O5,O6,O7,O8,O9,O10,O11,O12,O13,O14,O15", "all O-items by hand-written code; Stage C/estimand typed into a JSON file")):
    r = repeat(["Rscript", script], WD)
    rows.append(dict(workflow=w, phase="repeat_use", code_lines_written=code_lines(os.path.join(WD, script)), commands=1,
                     user_entered_fields=n_csv_fields + (n_meta if w == "W2" else 0), ui_actions=0, file_handoffs=1 if w == "W1" else 2,
                     outputs_produced=len([o for o in (outputs_native + "," + outputs_manual).split(",") if o]),
                     outputs_native=outputs_native, outputs_by_manual_code=outputs_manual, **r, notes=notes))
# W4: CLI
r = repeat([CLI, "run", JOB, "--output", "W4_result.json", "--report", "W4_report.html"], WD)
rows.append(dict(workflow="W4", phase="repeat_use", code_lines_written=0, commands=1, user_entered_fields=n_job, ui_actions=0, file_handoffs=1,
                 outputs_produced=15, outputs_native="O1-O15", outputs_by_manual_code="", **r,
                 notes="job JSON (or CSV + form) holds the same inputs as W2's CSV+JSON; validate is optional"))

async def wf(pg, expr, timeout=120000):
    # string predicates via evaluate (the page CSP forbids eval, so Page.wait_for_function cannot be used)
    end = time.time() + timeout / 1000
    while time.time() < end:
        if await pg.evaluate("() => !!(" + expr + ")"): return
        await asyncio.sleep(0.05)
    raise TimeoutError(expr)

# W3 / W5: browser (Chrome headed via Playwright); scripted UI actions are counted
async def browser():
    from playwright.async_api import async_playwright
    socketserver.TCPServer.allow_reuse_address = True
    class H(http.server.SimpleHTTPRequestHandler):
        extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, ".wasm": "application/wasm", ".js": "text/javascript"}
        def log_message(self, *a): pass
    srv = socketserver.ThreadingTCPServer(("127.0.0.1", PORT), functools.partial(H, directory=DIST)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    res = {}
    async with async_playwright() as p:
        br = await p.chromium.launch(executable_path=os.path.expanduser("~/.local/bin/google-chrome"), headless=False)
        ctx = await br.new_context(accept_downloads=True); pg = await ctx.new_page(); nbytes = [0]
        async def on_resp(r):
            try: nbytes[0] += int((await r.all_headers()).get("content-length", 0))
            except Exception: pass
        pg.on("response", lambda r: asyncio.ensure_future(on_resp(r)))
        t0 = time.time(); await pg.goto(f"http://127.0.0.1:{PORT}/index.html")
        await wf(pg, "window.__kotha !== undefined", 240000); startup = time.time() - t0
        heap = await pg.evaluate("performance.memory ? performance.memory.usedJSHeapSize : null")
        async def w3_once():
            acts = 0; t = time.time()
            await pg.click("#btn-clear"); acts += 1
            await pg.set_input_files("#file-job", JOB); acts += 1
            await wf(pg, f"document.querySelector('#analysis_id').value === {json.dumps(job['analysis_id'])}")
            await pg.click("#btn-run"); acts += 1
            await wf(pg, "document.querySelector('#run-out iframe')", 180000); comp = time.time() - t
            async with pg.expect_download() as d: await pg.click("#run-out >> text=Download result JSON"); acts += 1
            await (await d.value).save_as(os.path.join(WD, "W3_result.json"))
            async with pg.expect_download() as d: await pg.click("#run-out >> text=Download HTML report"); acts += 1
            await (await d.value).save_as(os.path.join(WD, "W3_report.html"))
            return acts, comp
        await w3_once(); w3 = [await w3_once() for _ in range(5)]
        res["W3"] = dict(ui_actions=w3[0][0], wall_median_s=round(statistics.median(x[1] for x in w3), 3), startup_s=round(startup, 2),
                         js_heap_mb=round(heap / 2**20, 1) if heap else None, transfer_bytes_content_length=nbytes[0])
        async def w5_once():
            acts = 0; t = time.time()
            await pg.click("#btn-clear"); acts += 1
            await pg.set_input_files("#file-job", JOB); acts += 1
            await wf(pg, f"document.querySelector('#analysis_id').value === {json.dumps(job['analysis_id'])}")
            async with pg.expect_download() as d: await pg.click("#btn-job-out"); acts += 1
            jp = os.path.join(WD, "W5_job.json"); await (await d.value).save_as(jp)
            rp = os.path.join(WD, "W5_result.json")
            subprocess.run([CLI, "run", jp, "--output", rp], check=True, capture_output=True); cmds = 1
            await pg.evaluate("document.querySelector('#import-out').textContent = ''")
            await pg.set_input_files("#file-result", rp); acts += 1
            await wf(pg, "document.querySelector('#import-out').textContent.length > 20 && !document.querySelector('#import-out').textContent.startsWith('Verifying')", 120000)
            txt = await pg.inner_text("#import-out")
            return acts, cmds, time.time() - t, "VERIFIED by recomputation and matched to the job in this form" in txt
        await w5_once(); w5 = [await w5_once() for _ in range(5)]
        res["W5"] = dict(ui_actions=w5[0][0], commands=w5[0][1], wall_median_s=round(statistics.median(x[2] for x in w5), 3), verified_all=all(x[3] for x in w5))
        await br.close()
    srv.shutdown(); return res
b = asyncio.run(browser())
rows.append(dict(workflow="W3", phase="repeat_use", code_lines_written=0, commands=0, user_entered_fields=n_job, ui_actions=b["W3"]["ui_actions"], file_handoffs=1,
                 outputs_produced=15, outputs_native="O1-O15", outputs_by_manual_code="", rc="", wall_median_s=b["W3"]["wall_median_s"], rss_peak_mb="",
                 notes=f"startup {b['W3']['startup_s']} s; main-thread JS heap {b['W3']['js_heap_mb']} MB (worker not measurable); content-length sum {b['W3']['transfer_bytes_content_length']} B; wall = file select to report shown"))
rows.append(dict(workflow="W5", phase="repeat_use", code_lines_written=0, commands=b["W5"]["commands"], user_entered_fields=n_job, ui_actions=b["W5"]["ui_actions"], file_handoffs=2,
                 outputs_produced=15, outputs_native="O1-O15", outputs_by_manual_code="", rc="", wall_median_s=b["W5"]["wall_median_s"], rss_peak_mb="",
                 notes=f"browser job -> kotha run -> browser import with recomputation; all 5 repeats verified: {b['W5']['verified_all']}"))
# initial setup (counted from the documented install steps on this Linux VM; R package installs are not timed here)
setup = {"W1": (3, "R 4.x; install.packages(c('bayesmeta','RBesT')) (RBesT needs a C++ toolchain / rstan)", 2),
         "W2": (4, "R 4.x; install.packages(c('bayesmeta','RBesT','jsonlite','digest'))", 4),
         "W3": (1, "open the URL in a desktop browser; first load downloads the runtime", 0),
         "W4": (2, "python -m venv; pip install kotha-<ver>.whl (NumPy, SciPy pulled in)", 1),
         "W5": (3, "W3 + W4", 1)}
for w, (steps, what, sw) in setup.items():
    rows.append(dict(workflow=w, phase="initial_setup", code_lines_written="", commands=steps, user_entered_fields="", ui_actions="", file_handoffs="",
                     outputs_produced="", outputs_native="", outputs_by_manual_code="", rc="", wall_median_s="", rss_peak_mb="", notes=f"{steps} setup steps; software to install: {sw}; {what}"))
keys = ["workflow", "phase", "code_lines_written", "commands", "user_entered_fields", "ui_actions", "file_handoffs", "outputs_produced", "outputs_native",
        "outputs_by_manual_code", "rc", "wall_median_s", "rss_peak_mb", "notes"]
with open(OUT, "w", newline="") as fh:
    wr = csv.DictWriter(fh, fieldnames=keys); wr.writeheader(); [wr.writerow({k: r.get(k, "") for k in keys}) for r in rows]
print(open(OUT).read())
