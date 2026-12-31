"""PT019-Q138-A02 (Opus): self-check for the ZR centre denominator D0 and for ext_unit (PT019-Q138-A02 sec. 1-3).
Frozen sources are imported read-only from FROZEN (q058 tree) and checked against their SHA-256.  Every instrumented copy is
compared with the frozen function (equal output); every bound of sec. 1-3 is asserted on every call; rc != 0 on any failure.

usage:  python3 -I selfcheck138.py FROZEN direct SEED N      Lemma MAX on random value sets (n = 5: <= 4 values; n = 6: 5 values)
                                                             and ext_unit on random / Fibonacci / zero-padded x (r = 2..6, <= 10^30)
        python3 -I selfcheck138.py FROZEN natural SEED PER   frozen chains zrd4 chain (CL6) and g2 chain (CL7): every umn_r /
                                                             umn_r7 centre, every lrc_time and every ext_unit call is recorded and
                                                             replayed through the checks; inputs written to JSONL
        python3 -I selfcheck138.py FROZEN file PATH.jsonl    replay: {"fn":"lrc","vals":[..],"n":5} {"fn":"ext_unit","x":[..]}
                                                             {"fn":"centre6","A":[[..],..]} {"fn":"centre7","A":[[..],..]}"""
import sys, os, io, json, math, random, hashlib, itertools, contextlib, time
from fractions import Fraction as F
from math import gcd

FROZEN_SHA = {
    'm2_first.py': 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39',
    'zrd4.py': '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011',
    'chain6.py': '53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53',
    'g2.py': '9be409f3a91ccbb2574ce6dfc8b89f3b055405f9f852fd89c400518e2083bc80',
    'umn.py': 'e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0',
    'g7.py': 'da32a0a335ac85c0a1edcb359d5aa8f790ea88025c9e4086da124216fd2730fa',
    'g1.py': 'e6ade9a2fe7009ccfb70054376abde31dbfc1444083295915b824ebe49340b17',
}
ST = {}


def bump(k, v=1): ST[k] = ST.get(k, 0) + v
def top(k, v): ST[k] = max(ST.get(k, v), v)
def dot(a, b): return sum(p * q for p, q in zip(a, b))
def nrm(x): x = x - math.floor(x); return min(x, 1 - x)


def load(frozen):
    for f, h in FROZEN_SHA.items():
        got = hashlib.sha256(open(os.path.join(frozen, f), 'rb').read()).hexdigest(); assert got == h, (f, got)
    sys.path.insert(0, frozen)
    import m2_first, chain6, g2, umn, zrd4
    return dict(M=m2_first, C6=chain6, G2=g2, umn=umn, Z=zrd4)


# ------------------------------------------------------------------ sec 1: lrc_time and Lemma MAX
def lrc_inst(vals, n):
    """verbatim umn.lrc_time (umn.py L28-35) with a test counter; returns (c, D, tests)"""
    vals = sorted(set(abs(x) for x in vals))
    D = 1; tests = 0
    while True:
        D += 1
        for c in range(1, D):
            tests += 1
            if all(n * min(c * x % D, D - c * x % D) >= D for x in vals):
                return c, D, tests


def check_lrc(mods, vals, n, tag):
    c, D, tests = lrc_inst(vals, n)
    assert (c, D) == mods['umn'].lrc_time(vals, n), 'lrc output differs'
    S = sorted(set(abs(x) for x in vals)); V = max(S)
    # Lemma MAX (sec 1.2): some maximiser of min_k ||t v_k|| is a / (v_i + v_j), i <= j; it is closed 1/n (existence: sec 1.1)
    Dstar = None
    for vi, vj in itertools.combinations_with_replacement(S, 2):
        Ds = vi + vj
        if Dstar is not None and Ds >= Dstar: continue
        if any(all(n * min(a * x % Ds, Ds - a * x % Ds) >= Ds for x in S) for a in range(1, Ds)): Dstar = Ds
    assert Dstar is not None, ('MAX: no pair-sum time', S, n)
    assert D <= Dstar <= 2 * V, ('MAX: D bound', S, n, D, Dstar)
    assert tests == (D - 1) * (D - 2) // 2 + c <= D * (D - 1) // 2, 'MAX: test count'
    bump('lrc_calls_' + tag); top('lrc_maxD_' + tag, D); top('lrc_maxV_' + tag, V); top('lrc_maxtests_' + tag, tests)
    top('lrc_max_D_over_2V_' + tag + '_x1000', (1000 * D) // (2 * V))
    return c, D


# ------------------------------------------------------------------ sec 2: the ZR centre (umn_r / umn_r7) and D0
def centre_inst(mods, A, cl):
    """verbatim body of chain6.umn_r (CL6: n = 5 rows, tau <= 5(r-2), selector f5_time) or g2.umn_r7 (CL7: 6 rows, tau <= 6(r-2),
    selector w6), returning the intermediate quantities of sec 2.2"""
    M, C6, G2 = mods['M'], mods['C6'], mods['G2']
    n = 5 if cl == 6 else 6; r = len(A[0]); rk = M.rank_exact
    i, j = next((i, j) for i, j in itertools.combinations(range(n), 2) if rk([A[i], A[j]]) == 2)
    inP = [k for k in range(n) if rk([A[i], A[j], A[k]]) == 2]
    def coords(l):
        for c1, c2 in itertools.combinations(range(r), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: return (F(l[c1] * A[j][c2] - l[c2] * A[j][c1], D), F(A[i][c1] * l[c2] - A[i][c2] * l[c1], D))
    reps = []
    for k in inP:
        a, b = coords(A[k]); s = 1 if (b > 0 or (b == 0 and a > 0)) else -1
        reps.append((math.atan2(float(s * b), float(s * a)), k, s, (s * a, s * b)))
    reps.sort(); lines = []
    for ang, k, s, ab in reps:
        if not lines or lines[-1][3][0] * ab[1] - lines[-1][3][1] * ab[0] != 0: lines.append((ang, k, s, ab))
    (_, k1, s1, _), (_, k2, s2, _) = lines[0], lines[1]
    m = [s1 * A[k1][c] + s2 * A[k2][c] for c in range(r)]
    E = M.int_kernel([m], r)
    tmax = (5 if cl == 6 else 6) * (r - 2)
    for tau in range(0, tmax + 1):
        w = [sum(tau ** q * E[q][c] for q in range(len(E))) for c in range(r)]
        if all(dot(A[k], w) != 0 for k in range(n)): break
    else: raise AssertionError('tau loop failed')
    v = [dot(A[k], w) for k in range(n)]
    t = C6.f5_time(v) if cl == 6 else G2.w6(v)
    th = [t * c for c in w]
    return dict(m=m, E=E, tau=tau, tmax=tmax, w=w, v=v, t=t, th=th, n=n, r=r)


def check_centre(mods, A, cl):
    q = centre_inst(mods, A, cl)
    ref = mods['C6'].umn_r(A) if cl == 6 else mods['G2'].umn_r7(A)
    assert q['th'] == list(ref[0]), 'centre output differs'
    r, n = q['r'], q['n']
    Amax = max(abs(x) for row in A for x in row); L = max(sum(map(abs, A[k])) for k in range(n))
    a = max(abs(x) for x in q['m']); p1 = min(abs(x) for x in q['m'] if x); beta = p1.bit_length()
    mu1 = max(abs(x) for e in q['E'] for x in e)
    W = max(abs(x) for x in q['w']); V = max(abs(x) for x in q['v']); D0 = q['t'].denominator
    sig = sum(q['tmax'] ** k for k in range(r - 1))                      # sum_{q=0}^{r-2} tau_max^q
    # (C1) tau <= tau_max ; (C2) a <= 2 Amax ; (C3) mu1 <= 2 a 3^beta (Q133 Lemma G, R = 1) ; (C4) W <= mu1 * sum tau^q
    assert q['tau'] <= q['tmax'] and a <= 2 * Amax and mu1 <= 2 * a * 3 ** beta, 'C1-C3'
    assert W <= mu1 * sum(q['tau'] ** k for k in range(r - 1)) <= mu1 * sig, 'C4'
    # (C5) V <= L W ; (C6) every th denominator divides D0
    assert V <= L * W, 'C5'
    assert all((x * D0).denominator == 1 for x in q['th']), 'C6'
    # (C7) D0 bound: CL6 D0 <= 2V ; CL7 D0 <= 2 max(V, 5g), g = gcd of the |v|
    if cl == 6:
        assert D0 <= 2 * V, 'C7-CL6'; Dbound = 2 * V; closed = 2 * L * (2 * a * 3 ** beta) * sig
    else:
        g = 0
        for x in q['v']: g = gcd(g, abs(x))
        assert D0 <= 2 * max(V, 5 * g), 'C7-CL7'; Dbound = 2 * max(V, 5 * g); closed = 10 * L * (2 * a * 3 ** beta) * sig
    # (C8) closed form in the family data: D0 <= 2 L mu1_bound sum tau_max^q   (CL7: x 5)
    assert D0 <= closed, 'C8'
    tag = 'CL%d_r%d' % (cl, r)
    bump('centre_' + tag); top('D0bits_' + tag, D0.bit_length()); top('Vbits_' + tag, V.bit_length())
    top('Wbits_' + tag, W.bit_length()); top('D0_over_bound_x1000_' + tag, (1000 * D0) // Dbound)
    top('closed_bits_' + tag, closed.bit_length()); top('tau_' + tag, q['tau'])
    return q


# ------------------------------------------------------------------ sec 3: ext_unit
def ext_unit_inst(x):
    """verbatim chain6.ext_unit (L150-160) with the per-coordinate checks of sec 3"""
    y = [0] * len(x); g = 0; X = max(abs(v) for v in x); Ybound = 1; started = False
    for i, xi in enumerate(x):
        if g == 0:
            g = abs(xi); y = [0] * len(x); y[i] = 1 if xi >= 0 else -1; continue
        a, b = g, xi; s0, s1, t0, t1 = 1, 0, 0, 1; it = 0; gold = g
        while b:
            qq = a // b; a, b = b, a - qq * b; s0, s1 = s1, s0 - qq * s1; t0, t1 = t1, t0 - qq * t1; it += 1
        if a < 0: a, s0, t0 = -a, -s0, -t0
        gnew = a
        assert gnew == gcd(gold, xi) and s0 * gold + t0 * xi == gnew, 'E0'
        # (E1) |s| <= |x_i| / g_new (s = 1 when x_i = 0) ; (E2) |t| <= 1 + g_old / g_new ; (E3) iterations <= 2 bitlen|x_i| + 1
        if xi: assert abs(s0) * gnew <= abs(xi), ('E1', gold, xi, s0)
        else: assert (s0, t0) == (1, 0), 'E1-0'
        assert abs(t0) * gnew <= gnew + gold, ('E2', gold, xi, t0)
        assert it <= 2 * abs(xi).bit_length() + 1, ('E3', gold, xi, it)
        top('ext_iter_max', it)
        Yold = max(abs(c) for c in y)
        y = [s0 * c for c in y]; y[i] += t0; g = a
        # (E4) per-coordinate recurrence: Y_i <= max(|s| Y_{i-1}, |t|)  and  Y_i <= (1 + X)^k after k nontrivial coordinates
        assert max(abs(c) for c in y) <= max(abs(s0) * Yold, abs(t0)), 'E4'
    assert g == 1 and dot(y, x) == 1
    k = sum(1 for v in x if v) - 1
    assert max(abs(c) for c in y) <= (1 + X) ** max(k, 0), 'E5'
    return y


def check_ext(mods, x, tag):
    y = ext_unit_inst(x); assert y == mods['C6'].ext_unit(x), 'ext_unit output differs'
    X = max(abs(v) for v in x); Y = max(abs(c) for c in y); r = len(x)
    bump('ext_calls_' + tag); top('ext_Xbits_' + tag, X.bit_length()); top('ext_Ybits_' + tag, Y.bit_length())
    k = sum(1 for v in x if v) - 1
    if X > 1: top('ext_Ybits_over_closed_x1000_' + tag, (1000 * Y.bit_length()) // max(1, ((1 + X) ** max(k, 0)).bit_length()))
    return y


# ------------------------------------------------------------------ modes
def fib(k):
    a, b = 0, 1
    for _ in range(k): a, b = b, a + b
    return a


def mode_direct(mods, seed, N):
    rng = random.Random(seed)
    for _ in range(N):
        k = rng.randint(1, 4); vals = [rng.choice([-1, 1]) * rng.randint(1, rng.choice([12, 60, 200])) for _ in range(k)]
        check_lrc(mods, vals, 5, 'n5')
        S = set()
        while len(S) < 5: S.add(rng.randint(1, rng.choice([15, 60, 120])))
        check_lrc(mods, sorted(S), 6, 'n6')
        r = rng.randint(2, 6); e = 10 ** rng.randint(1, 30)
        while True:
            x = [rng.randint(-e, e) if rng.random() < 0.85 else 0 for _ in range(r)]
            g = 0
            for v in x: g = gcd(g, v)
            if g == 1: break
        check_ext(mods, x, 'dir')
        f = rng.randint(3, 140); xf = [fib(f + 1), -fib(f)] + [0] * rng.randint(0, 3); rng.shuffle(xf)
        check_ext(mods, xf, 'fib')


def mode_natural(mods, seed, per, jsonl):
    C6, G2, umn, Z = mods['C6'], mods['G2'], mods['umn'], mods['Z']
    rec = []; o_r, o_r7, o_lrc, o_ext = C6.umn_r, G2.umn_r7, umn.lrc_time, C6.ext_unit
    def w_r(A): rec.append(('centre6', dict(A=[list(r) for r in A]))); return o_r(A)
    def w_r7(A): rec.append(('centre7', dict(A=[list(r) for r in A]))); return o_r7(A)
    def w_lrc(vals, n): rec.append(('lrc', dict(vals=list(vals), n=n))); return o_lrc(vals, n)
    def w_ext(x): rec.append(('ext_unit', dict(x=list(x)))); return o_ext(x)
    C6.umn_r, G2.umn_r7, umn.lrc_time, C6.ext_unit = w_r, w_r7, w_lrc, w_ext
    buf = io.StringIO(); t0 = time.time()
    try:
        with contextlib.redirect_stdout(buf):
            Z.mode_chain(seed, per); G2.mode_chain(seed, per)
    finally:
        C6.umn_r, G2.umn_r7, umn.lrc_time, C6.ext_unit = o_r, o_r7, o_lrc, o_ext
    with open(jsonl, 'w') as fh:
        for fn, d in rec: fh.write(json.dumps(dict(fn=fn, **d)) + '\n')
    for ln in buf.getvalue().splitlines():
        if ln.startswith(('NOSCAN-CHAIN', 'CHAIN7')): print('frozen chain: ' + ln)
    print('recorded %d frozen calls (chains %.0f s) -> %s' % (len(rec), time.time() - t0, jsonl))
    replay(mods, rec, 'nat')


def replay(mods, items, tag):
    for fn, d in items:
        if fn == 'lrc': check_lrc(mods, d['vals'], d['n'], '%s_n%d' % (tag, d['n']))
        elif fn == 'ext_unit': check_ext(mods, d['x'], tag)
        elif fn == 'centre6': check_centre(mods, d['A'], 6)
        elif fn == 'centre7': check_centre(mods, d['A'], 7)


def report(title):
    print('== %s ==' % title)
    for k in sorted(ST): print('  %-40s %s' % (k, ST[k]))
    print('VIOLATIONS 0 (every bound of sec 1-3 asserted on every call; instrumented output == frozen output on every call)')


if __name__ == '__main__':
    a = sys.argv[1:]; mods = load(a[0])
    if a[1] == 'direct': mode_direct(mods, int(a[2]), int(a[3])); report('DIRECT seed=%s N=%s' % (a[2], a[3]))
    elif a[1] == 'natural':
        mode_natural(mods, int(a[2]), int(a[3]), a[4] if len(a) > 4 else 'natural138.jsonl'); report('NATURAL seed=%s per=%s' % (a[2], a[3]))
    elif a[1] == 'file':
        items = [(d.pop('fn'), d) for d in (json.loads(ln) for ln in open(a[2]))]; replay(mods, items, 'file'); report('FILE %s' % a[2])
