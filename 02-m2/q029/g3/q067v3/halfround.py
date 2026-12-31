"""PT019-Q078-A03 ±1/2 rounding regression (Hesper; Q075-A00 §4 last paragraph). TEST ONLY.
Frozen code (A49 lattice.py L126 `c = round(mu[k][j])`, C45 q4.py L46 `q = round(mu[k][j])`) is loaded unchanged through
cl7load v3. In THIS test process only, the package's restricted builtins mapping gets a wrapped `round` that looks at the
caller's (file, line):
  * at every round() site of the frozen packages it records ties (argument a Fraction with denominator 2) -- record only;
  * mode 'floor': at the two target sites only, a tie returns floor(mu + 1/2) instead of round()'s ties-to-even.
    (For a non-tie, floor(mu + 1/2) == round(mu), so replacing ties only IS the reference rule floor(mu + 1/2).)
  * mode 'frozen': returns round() everywhere (the frozen behaviour); this must reproduce the plain loader output.
Part A: constructed direct calls of lattice.lll / q4.lll_pairs with mu = +1/2 and -1/2 (and +-3/2).
Part B: pipeline search: A49 select on random 5-tuples (geometric branch) and C45 read on random 6-tuples; every input whose
frozen run hits a tie at a target site is rerun in 'floor' mode; outputs compared (final time, branch/route), integer
certificate N*min(a u mod D, D - a u mod D) >= D checked for both.
usage: python3 -I -B halfround.py PART [args]
  A                      constructed cases
  B49 SEED COUNT MAXV    A49 search
  B45 SEED COUNT MAXV    C45 search"""
import sys, os, math, random, builtins, collections
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cl7load as L

A49R, C45R = L.MANIFEST['a49']['root'], L.MANIFEST['c45']['root']
TARGET = {(A49R + '/lattice.py', 126): 'A49 lattice.py L126', (C45R + '/q4.py', 46): 'C45 q4.py L46'}
J = L.CL7(ns='half'); J0 = L.CL7(ns='plain')        # J0: untouched loader instance, control for 'frozen' mode
REAL_ROUND = builtins.round
ST = dict(mode='frozen', ties=collections.Counter(), tie_vals=collections.Counter(), first=None, swapped=0, sites=collections.Counter())


def hooked(x, *nd):
    if not nd and isinstance(x, F) and x.denominator == 2:
        f = sys._getframe(1); key = (f.f_code.co_filename, f.f_lineno)
        ST['sites'][key] += 1
        if key in TARGET:
            ST['ties'][TARGET[key]] += 1; ST['tie_vals'][(TARGET[key], str(x))] += 1
            if ST['first'] is None: ST['first'] = (TARGET[key], str(x))
            alt = math.floor(x + F(1, 2))
            if ST['mode'] == 'floor':
                if alt != REAL_ROUND(x): ST['swapped'] += 1
                return alt
    return REAL_ROUND(x, *nd)


for p in J.p.values():                      # dict.__setitem__: the mapping object stays the one verify_caps checks
    dict.__setitem__(p.builtins, 'round', hooked)


def reset(mode):
    ST.update(mode=mode, ties=collections.Counter(), tie_vals=collections.Counter(), first=None, swapped=0)


def run(fn, mode):
    reset(mode)
    try:
        out = fn(); err = None
    except Exception as e:
        out, err = None, '%s: %s' % (type(e).__name__, str(e)[:120])
    return out, err, dict(ST['ties']), ST['first'], ST['swapped']


def cert(u, t, N):
    if not isinstance(t, F): return 'no time'
    try:
        L._cert([abs(x) for x in u], t, N); return 'PASS'
    except L.CL7Gap as e:
        return 'FAIL(%s)' % str(e)[:60]


def part_a():
    lat = J.p['a49'].mods['lattice']; q4 = J.p['c45'].mods['q4']
    cases = [('mu=+1/2', [[2, 0], [1, 3]]), ('mu=-1/2', [[2, 0], [-1, 3]]), ('mu=+3/2', [[2, 0], [3, 5]]),
             ('mu=-3/2', [[2, 0], [-3, 5]]), ('mu=+1/2 3D', [[2, 0, 0], [1, 2, 0], [1, 1, 3]]),
             ('mu=+1/2 then swap', [[4, 0], [2, 1]])]
    print('# Part A: constructed direct calls; rows = lifts = identity-tracked; round() vs floor(mu+1/2) at the target line')
    for name, rows in cases:
        lifts = [[int(i == j) for j in range(len(rows))] for i in range(len(rows))]
        fr = [[F(x) for x in r] for r in rows]
        for site, call in (('A49 lattice.lll', lambda: lat.lll([list(r) for r in fr], [list(l) for l in lifts])),
                           ('C45 q4.lll_pairs d=3/4', lambda: q4.lll_pairs([list(r) for r in fr], [list(l) for l in lifts], F(3, 4)))):
            o1, e1, t1, f1, _ = run(call, 'frozen'); o2, e2, t2, f2, s2 = run(call, 'floor')
            fmt = lambda o: None if o is None else [[str(x) for x in r] for r in o[0]] + ['lifts'] + [list(map(int, r)) for r in o[1]]
            print('A %-18s %-22s first tie %s | frozen round(): %s | floor(mu+1/2): %s (alt differs at %d tie(s)) | output %s%s'
                  % (name, site, f1, fmt(o1), fmt(o2), s2, 'SAME' if o1 == o2 else 'DIFFERS', '' if not (e1 or e2) else ' ERR %s %s' % (e1, e2)))


def part_b(pkg, seed, count, maxv):
    rng = random.Random(seed); n_in = tied = differ_time = differ_other = 0; certs = collections.Counter(); shown = 0
    agg = collections.Counter(); vals = collections.Counter(); errs = collections.Counter(); first_mm = None; ctl_ok = 0; pm = collections.Counter(); exact_half = 0
    while n_in < count:
        if pkg == 'a49':
            u = tuple(rng.randint(1, maxv) * rng.choice((1, -1)) for _ in range(5))
            if len({abs(x) for x in u}) < 5 or sum(x * x for x in u) < 21609: continue
            call = lambda: J.a49.select(u); plain = lambda: J0.a49.select(u); N = 6; key = lambda r: (r.branch, r.shortest_relation_squared, r.plane_determinant)
        else:
            u = tuple(sorted(rng.sample(range(1, maxv + 1), 6)))
            if math.gcd(*u) != 1: continue
            call = lambda: J.c45.read(u); plain = lambda: J0.c45.read(u); N = 7; key = lambda r: (r.route, r.minimum)
        n_in += 1
        o1, e1, t1, f1, _ = run(call, 'frozen')
        if not t1: continue
        tied += 1; agg.update(t1); vals.update(ST['tie_vals'])
        pm.update(v for (s_, v) in ST['tie_vals'] if v in ('1/2', '-1/2')); exact_half += any(v in ('1/2', '-1/2') for (s_, v) in ST['tie_vals'])
        try: p0 = plain()
        except Exception as e: p0 = 'ERR %s' % type(e).__name__
        ctl_ok += ((o1.time, key(o1)) == (p0.time, key(p0))) if o1 is not None and not isinstance(p0, str) else (o1 is None and isinstance(p0, str))
        o2, e2, t2, f2, s2 = run(call, 'floor')
        if e1 or e2: errs[(e1, e2)] += 1
        c1 = cert(u, o1.time, N) if o1 else 'ERR'; c2 = cert(u, o2.time, N) if o2 else 'ERR'
        certs[('frozen', c1)] += 1; certs[('floor', c2)] += 1
        dt = (o1 is None) != (o2 is None) or (o1 is not None and o1.time != o2.time)
        dk = o1 is not None and o2 is not None and key(o1) != key(o2)
        differ_time += dt; differ_other += dk
        if (dt or dk) and first_mm is None:
            first_mm = (u, o1.time if o1 else e1, key(o1) if o1 else None, o2.time if o2 else e2, key(o2) if o2 else None)
        if shown < 6 or dt:
            shown += 1
            print('B %s u=%s ties@target=%s first=%s | frozen t=%s %s cert %s | floor t=%s %s cert %s (alt changed %d rounding(s)) | time %s'
                  % (pkg, u, t1, f1, o1.time if o1 else e1, key(o1) if o1 else '', c1, o2.time if o2 else e2,
                     key(o2) if o2 else '', c2, s2, 'DIFFERS' if dt else 'same'))
    print('SUMMARY %s seed=%d inputs=%d maxv=%d: inputs with a half-integer tie at the target site=%d (of which with mu exactly +-1/2: %d, +-1/2 values %s); tie events=%s; tie values=%s; '
          'frozen-mode output == untouched loader %d/%d; final time differs (floor vs frozen)=%d; other output fields differ=%d; integer check %s; errors %s; first mismatch %s; RESULT TEST'
          % (pkg, seed, count, maxv, tied, exact_half, dict(pm), dict(agg), dict(sorted((v, c) for (s, v), c in vals.items())) if vals else {},
             ctl_ok, tied, differ_time, differ_other, dict(sorted(certs.items())), dict(errs) or 'none', first_mm))
    other = {('%s L%d' % (os.path.basename(f), l)): c for (f, l), c in ST['sites'].items() if (f, l) not in TARGET}
    print('# ties at the other (non-target) round() sites, frozen + floor runs, record only: %s' % (other or 'none'))


if __name__ == '__main__':
    print('# PT019-Q078 halfround TEST | %s | loader v3 %s | python %s' % (' '.join(sys.argv[1:]), L._h(open(L.__file__, 'rb').read())[:16], sys.version.split()[0]))
    # control: with the hook in 'frozen' mode the outputs equal the plain v3 loader outputs on the preprint examples
    reset('frozen')
    assert J.a49_select((14, -67, -87, 112, -70)).time == F(73, 84) and J.c45_read((1, 2, 3, 4, 6, 7)).time == F(17, 84)
    if sys.argv[1] == 'A': part_a()
    elif sys.argv[1] == 'B49': part_b('a49', *map(int, sys.argv[2:5]))
    else: part_b('c45', *map(int, sys.argv[2:5]))
    assert J.recheck()
