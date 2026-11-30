import os, sys, json, time, platform
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', '..', 'code')); sys.path.insert(0, H)
import numpy, scipy, engine_cases
cases = json.load(open(os.path.join(H, 'inputs_s1.json')))
t = time.perf_counter(); r = engine_cases.run(cases); tot = time.perf_counter() - t
json.dump({'runtime': f'CPython {platform.python_version()} numpy {numpy.__version__} scipy {scipy.__version__}', 'total_seconds': tot, 'results': r},
          open(os.path.join(H, 'reference_cpython.json'), 'w'), indent=1)
print('total', round(tot, 3), {k: round(v['robust_map_w05']['mean'], 6) for k, v in r.items()})
