"""PT019-Q170-A02: run chain6_v8.py or chain6_v9.py (any of its modes) with the cl7load block replaced by the Q165 stub CL
(f5_centre = frozen f5int.F5int + 5*min >= d check; a49_select = closed 1/6 time from frozen umn.lrc_time(u, 6), branch 'stub').
The block is located by content: from the line starting "CL7DIR = os.path.join(HERE, 'cl7')" through the line starting
"sys.stderr.write('Q109 A49 BIND".  Everything else in the source runs verbatim; stdout is the module's own stdout.
With --obs: observer on the frozen umn.construct (rank-2 centre, P5): compares the frozen float line choice with the exact
choice (same key as v9 V1) and records rank-2 entry heights and the minimal angular gap; summary to stderr.  Observer only:
the frozen function is still the one called and its return value is passed through unchanged.
usage: python3 -I stubrun.py ENVDIR SRC MODE ARG1 ARG2 [--obs]"""
import sys, os, hashlib, math, itertools
from fractions import Fraction as F

F5_SHA = '8ac56bce72e1151779df728d997fd1f52f35d5ad4627ba0949db459ed1a2f186'
STUB = '''
class _StubSel:
    def __init__(self, t, branch): self.time = t; self.branch = branch
class _StubCL:
    def __init__(self, f5): self.f5 = f5
    def f5_centre(self, v):
        br, d, a, strict, qs = self.f5.F5int(v)
        assert 0 < a < d and all(5 * min(a * abs(x) % d, d - a * abs(x) % d) >= d for x in v), 'stub _cert 5'
        return br, d, a, strict, qs
    def a49_select(self, u):
        c, D = umn.lrc_time([abs(x) for x in u], 6)
        assert all(6 * min(c * abs(x) % D, D - c * abs(x) % D) >= D for x in u), 'stub _cert 6'
        return _StubSel(F(c, D), 'stub')
CL = _StubCL(_F5)
'''


def load(envdir, path):
    lines = open(path, encoding='utf-8').read().split('\n')
    i = next(k for k, l in enumerate(lines) if l.startswith("CL7DIR = os.path.join(HERE, 'cl7')"))
    j = next(k for k, l in enumerate(lines) if l.startswith("sys.stderr.write('Q109 A49 BIND"))
    body = '\n'.join(lines[:i] + [STUB] + lines[j + 1:])
    f5p = os.path.join(envdir, 'f5int.py'); assert hashlib.sha256(open(f5p, 'rb').read()).hexdigest() == F5_SHA
    import importlib.util
    sp = importlib.util.spec_from_file_location('f5int', f5p); f5 = importlib.util.module_from_spec(sp); sp.loader.exec_module(f5)
    ns = {'__name__': 'chain6_stub', '__file__': os.path.join(envdir, os.path.basename(path)), '_F5': f5}
    exec(compile(body, os.path.basename(path), 'exec'), ns)
    return ns


OBS = dict(calls=0, same=0, diff=0, maxH=0, maxP=0, minsin=9.0)


def exact_choice(S):
    reps = []
    for l in S:
        a = l if (l[1] > 0 or (l[1] == 0 and l[0] > 0)) else (-l[0], -l[1])
        reps.append(((0, F(0)) if a[1] == 0 else (1, -F(a[0], a[1])), a))
    lines = []
    for key, a in sorted(reps):
        if not lines or lines[-1][0] * a[1] - lines[-1][1] * a[0] != 0: lines.append(a)
    return lines


def float_choice(S):
    reps = []
    for l in S:
        a = l if (l[1] > 0 or (l[1] == 0 and l[0] > 0)) else (-l[0], -l[1])
        reps.append((math.atan2(a[1], a[0]), a))
    lines = []
    for ang, a in sorted(reps):
        if not lines or lines[-1][0] * a[1] - lines[-1][1] * a[0] != 0: lines.append(a)
    return lines


def install_obs(ns):
    umn = ns['umn']; orig = umn.construct

    def obs(S):
        OBS['calls'] += 1
        e = exact_choice(S); f = float_choice(S)
        OBS['same' if e[:2] == f[:2] else 'diff'] += 1
        OBS['maxH'] = max(OBS['maxH'], max(abs(z) for l in S for z in l))
        for p, q in zip(e, e[1:]):
            OBS['minsin'] = min(OBS['minsin'], abs(p[0] * q[1] - p[1] * q[0]) / (math.hypot(*p) * math.hypot(*q)))
        return orig(S)
    umn.construct = obs


if __name__ == '__main__':
    a = sys.argv[1:]; obs = '--obs' in a; a = [z for z in a if z != '--obs']
    ns = load(a[0], a[1])
    if obs: install_obs(ns)
    mode = a[2]
    if mode == 'sample-signed': ns['USE_ZR'] = False; mode = 'sample'
    fn = {'sample': ns['sample'], 'e0': ns['e0'], 'edge': ns['edge'], 'zr': ns['zr_stress']}[mode]
    fn(int(a[3]), int(a[4]))
    sys.stdout.flush()
    if obs:
        sys.stderr.write('OBS umn.construct (rank 2, frozen float order vs exact order): calls %d, same two lines %d, differ %d; '
                         'max |entry| %d; min sin gap between consecutive exact lines %.4f\n'
                         % (OBS['calls'], OBS['same'], OBS['diff'], OBS['maxH'], OBS['minsin']))
