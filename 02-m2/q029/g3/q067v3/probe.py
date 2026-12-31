"""PT019-Q067 per-loop probe (Hesper A03). TEST ONLY: observed loop counts, never a bound.
Frozen code is loaded through cl7load (same process, verified bytes) and observed with sys.settrace line events on the
listed (file, line) sites only; the frozen code is not modified.
usage: python3 -I -B probe.py OUT.tsv"""
import sys, os, random, collections, hashlib
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); REG = os.path.join(os.path.dirname(HERE), 'reg')
for f, h in {'common.py': 'a92d794290aa90fb41ccdf5c135fe814cec9ee05e9ddd53c4cc48fa8f103bd7f',
             'wcentre.py': '2fbc355ae45541d0e2426b266ea2b42aae2e567cec3a7800581fde142c35fa1d'}.items():
    assert hashlib.sha256(open(os.path.join(REG, f), 'rb').read()).hexdigest() == h
sys.path.insert(0, HERE); sys.path.insert(1, REG)
import cl7load, wcentre
from common import dot
from math import gcd
J = cl7load.CL7(ns='probe', with_f5=True)
A49 = cl7load.MANIFEST['a49']['root']; C45 = cl7load.MANIFEST['c45']['root']
F5D = cl7load.MANIFEST['f5int']['root']
# site id -> (file, function name, line)  ; counted per call of that function (max over calls) and in total
SITES = {
    'A-lll-swap':      (A49 + '/lattice.py', 'lll', 133),
    'A-lll-iter':      (A49 + '/lattice.py', 'lll', 130),
    'A-lll-sizered':   (A49 + '/lattice.py', 'lll', 128),
    'A-svp-node':      (A49 + '/lattice.py', 'visit', 149),
    'A-svp-leafimpr':  (A49 + '/lattice.py', 'visit', 153),
    'A-grid-coeff':    (A49 + '/selector.py', 'centre_grid', 93),
    'A-rule-poly':     (A49 + '/poly45.py', 'rule', 45),
    'A-polygons-clip': (A49 + '/poly45.py', 'polygons', 36),
    'A-finite-and':    (A49 + '/selector.py', 'short_input', 48),
    'C-lll1-swap':     (C45 + '/q4.py', 'lll_pairs', 50),
    'C-lll1-iter':     (C45 + '/q4.py', 'lll_pairs', 44),
    'C-lll1-mutest':   (C45 + '/q4.py', 'lll_pairs', 46),
    'C-cbasis-whiletest': (C45 + '/q4.py', 'complete_basis', 11),
    'C-torank3-round': (C45 + '/q41_layers.py', 'to_rank3', 29),
    'C-layer-key':     (C45 + '/q41_layers.py', 'layered', 52),
    'C-layer-read':    (C45 + '/q41_layers.py', 'layered', 60),
    'C-line-check':    (C45 + '/q41_layers.py', 'layered', 64),
    'C-smallrun-try':  (C45 + '/selector7.py', 'small_runner_time', 71),
    'C-primdir-subset':(C45 + '/selector7.py', 'primitive_direction', 50),
    'C-phasemask-miss':(C45 + '/t7.py', 'phase_mask', 23),
    'F-alpha-try':     (F5D + '/f5int.py', 'alpha_step', 26),
    'F-U3alpha-try':   (F5D + '/f5int.py', 'U3', 79),
    'F-v5-iter':       (F5D + '/f5int.py', 'v5', 16),
}
BYFN = collections.defaultdict(dict)
for sid, (f, fn, ln) in SITES.items(): BYFN[(f, fn)][ln] = sid
tot = collections.Counter(); permax = collections.Counter(); calls = collections.Counter(); stack = []
TOP = collections.Counter(); topmax = collections.Counter()


def tracer(frame, event, arg):
    key = (frame.f_code.co_filename, frame.f_code.co_name)
    if key not in BYFN: return None
    lines = BYFN[key]; cnt = collections.Counter(); calls[key] += 1
    def local(fr, ev, a):
        if ev == 'line' and fr.f_lineno in lines:
            s = lines[fr.f_lineno]; cnt[s] += 1; tot[s] += 1; TOP[s] += 1
        elif ev == 'return':
            for s, c in cnt.items(): permax[s] = max(permax[s], c)
        return local
    return local


def top(fn, *a):
    TOP.clear(); r = fn(*a)
    for s, c in TOP.items(): topmax[s] = max(topmax[s], c)
    return r


rng = random.Random(6703); inputs5 = []; inputs6 = []; fam6 = []; fam5 = []
r63 = random.Random(63)
for r in (2, 3, 4, 5):
    for _ in range(250): fam6.append(wcentre.random_family(r63, 6, r))
for bits in (20, 40, 64):
    for _ in range(100): inputs5.append(tuple(rng.randint(1, 2 ** bits) * rng.choice((1, -1)) for _ in range(5)))
for bits in (12, 20, 30):
    for _ in range(60):
        while True:
            u = tuple(sorted(rng.sample(range(1, 2 ** bits), 6)))
            if len(set(u)) == 6: break
        inputs6.append(u)
prof = [tuple(map(int, l.split()[1:])) for l in open('/tmp/g3/PT019-Q043-A02/prof1.out') if l.startswith('U ')][:600]
r64 = random.Random(64)
for r in (2, 3, 4):
    for _ in range(300): fam5.append(wcentre.random_family(r64, 5, r))
sys.settrace(tracer)
rows = []
def stage(name, fn, items):
    global tot, permax, topmax
    tot, permax, topmax = collections.Counter(), collections.Counter(), collections.Counter()
    for x in items: top(fn, x)
    for sid in SITES:
        if tot[sid]: rows.append((name, sid, len(items), tot[sid], permax[sid], topmax[sid]))
def w6(A):
    w, tau = wcentre.direction(A); S = sorted(set(abs(dot(l, w)) for l in A)); g = 0
    for x in S: g = gcd(g, x)
    S1 = [x // g for x in S]; f = 1
    while len(S1) < 5:
        if f not in S1: S1.append(f)
        f += 1
    return J.a49_select(tuple(sorted(S1)))
def f5(A):
    w, tau = wcentre.direction(A); return J.f5_centre([dot(l, w) for l in A])
stage('A49 via W6 centre (1000 fam r=2..5 seed 63)', w6, fam6)
stage('A49 direct random 5-tuples 2^20/2^40/2^64 (seed 6703)', J.a49_select, inputs5)
stage('C45 prof1.out entries 1..600 (R12 inputs)', J.c45_read, prof)
stage('C45 random 6-tuples <2^12/2^20/2^30 (seed 6703)', J.c45_read, inputs6)
stage('F5-INT centre (900 fam r=2..4 seed 64)', f5, fam5)
import itertools
m3 = [c for c in itertools.combinations(range(1, 61), 4) if sum(x % 5 == 0 for x in c) == 3]
stage('F5-INT all 4-sets in 1..60 with three multiples of 5 (%d)' % len(m3), J.f5_centre, m3)
sys.settrace(None)
assert J.recheck()
with open(sys.argv[1], 'w') as o:
    o.write('stage\tsite\tfile:function:line\tcalls_top\ttotal_hits\tmax_per_function_call\tmax_per_top_call\tstatus\n')
    for st, sid, n, t, pm, tm in rows:
        f, fn, ln = SITES[sid]
        o.write('%s\t%s\t%s:%s:%d\t%d\t%d\t%d\t%d\tTEST(observed)\n' % (st, sid, os.path.relpath(f, '/workspace/work'), fn, ln, n, t, pm, tm))
print('probe rows=%d written to %s; RESULT TEST' % (len(rows), sys.argv[1]))
