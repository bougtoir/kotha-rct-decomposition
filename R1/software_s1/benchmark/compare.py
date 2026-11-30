import json, os, sys
H = os.path.dirname(os.path.abspath(__file__))
a = json.load(open(os.path.join(H, 'reference_cpython.json')))['results']; b = json.load(open(os.path.join(H, sys.argv[1])))['results']
mx = 0; worst = None
def walk(x, y, p):
    global mx, worst
    if isinstance(x, dict):
        for k in x:
            if k != 'seconds': walk(x[k], y[k], p + '/' + k)
    elif isinstance(x, (int, float)) and x is not None:
        d = abs(x - y)
        if d > mx: mx, worst = d, p
    else:
        assert x == y, (p, x, y)
walk(a, b, '')
print('max_abs_diff', mx, worst)
