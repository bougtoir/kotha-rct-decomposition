import { loadPyodide } from 'pyodide';
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const H = path.dirname(fileURLToPath(import.meta.url));
const t0 = performance.now();
const py = await loadPyodide();
const tLoad = performance.now();
await py.loadPackage(['numpy', 'scipy']);
const tPkg = performance.now();
py.FS.writeFile('/home/pyodide/kotha_borrow.py', fs.readFileSync(path.join(H, '../../code/kotha_borrow.py'), 'utf8'));
py.FS.writeFile('/home/pyodide/engine_cases.py', fs.readFileSync(path.join(H, 'engine_cases.py'), 'utf8'));
py.globals.set('cases_json', fs.readFileSync(path.join(H, 'inputs_s1.json'), 'utf8'));
const tRun0 = performance.now();
const res = py.runPython(`
import sys, json, numpy, scipy, platform; sys.path.insert(0,'/home/pyodide')
import engine_cases
r = engine_cases.run(json.loads(cases_json))
json.dumps({'runtime': f'Pyodide {sys.version.split()[0]} numpy {numpy.__version__} scipy {scipy.__version__}', 'results': r})`);
const tRun1 = performance.now();
const out = JSON.parse(res);
out.timing_ms = { pyodide_core_load: tLoad - t0, numpy_scipy_load: tPkg - tLoad, cases_run: tRun1 - tRun0, total: tRun1 - t0 };
out.node = process.version; out.pyodide_npm = JSON.parse(fs.readFileSync(path.join(H, 'node_modules/pyodide/package.json'))).version;
fs.writeFileSync(path.join(H, 'result_pyodide.json'), JSON.stringify(out, null, 1));
console.log(JSON.stringify(out.timing_ms), out.runtime);
