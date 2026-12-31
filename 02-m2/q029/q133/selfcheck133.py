"""PT019-Q133-A02 (Opus): self-check for the int_kernel row-growth bound (sec 1) and the Fraction size bounds of Lagrange /
LLL / ZR (sec 2-4).  Frozen sources are imported read-only from FROZEN (q058 tree; m2_first / zrd4 / chain6 byte-identical to
q052) and checked against their SHA256SUMS.  Every instrumented call is compared with the frozen function (equal output).

usage:  python3 -I selfcheck133.py FROZEN direct SEED N        generated directed inputs (Q124-A03 sec 2 categories)
        python3 -I selfcheck133.py FROZEN natural SEED PER      frozen chains zrd4 chain (CL6 ranks 4,3) and g2 chain (CL7 ranks
                                                                5,4,3): every int_kernel / lll / lagrange / zr_readout call is
                                                                recorded, replayed through the checks, and written to JSONL
        python3 -I selfcheck133.py FROZEN file PATH.jsonl       replay recorded inputs (e.g. Q124 dir124 inputs converted to JSONL):
          {"fn":"int_kernel","rows":[[..],..],"m":6}  {"fn":"lagrange","b1":[..],"b2":[..]}  {"fn":"lll","B":[[..],..]}
          {"fn":"zr","x":[..],"th0":[[num,den],..],"rho":[num,den],"Mrel":[[..],..]}
exit code 0 = all checks passed (VIOLATIONS 0)."""
import sys, os, io, json, random, hashlib, contextlib, time
from fractions import Fraction as F
from math import gcd

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import ikcheck as K, fraccheck as FC

FROZEN_SHA = {   # q058 SHA256SUMS (Q058-A02), = q052 for m2_first / zrd4 / chain6
    'm2_first.py': 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39',
    'g7.py': 'da32a0a335ac85c0a1edcb359d5aa8f790ea88025c9e4086da124216fd2730fa',
    'zrd4.py': '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011',
    'chain6.py': '53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53',
    'g1.py': 'e6ade9a2fe7009ccfb70054376abde31dbfc1444083295915b824ebe49340b17',
    'g2.py': '9be409f3a91ccbb2574ce6dfc8b89f3b055405f9f852fd89c400518e2083bc80',
    'umn.py': 'e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0',
}


def load(frozen):
    for f, h in FROZEN_SHA.items():
        got = hashlib.sha256(open(os.path.join(frozen, f), 'rb').read()).hexdigest()
        assert got == h, (f, got)
    sys.path.insert(0, frozen)
    import m2_first, g7, zrd4, chain6, g1, g2
    return dict(M=m2_first, g7=g7, Z=zrd4, C6=chain6, G1=g1, G2=g2)


class Tally:
    def __init__(self):
        self.st = {}; self.n = {}; self.ik = []

    def add(self, fn):
        self.n[fn] = self.n.get(fn, 0) + 1


# ------------------------------------------------------------------ checkers (instrumented copy == frozen)
def chk_ik(T, mods, rows, m, src):
    st = {}
    out = K.int_kernel_inst(rows, m, st)
    assert out == mods['M'].int_kernel(rows, m) == mods['g7'].int_kernel(rows, m), 'int_kernel output differs'
    B = max([K.bl(v) for r in rows for v in r] + [1])
    R = sum(1 for rc in st['recs'] if rc['T'])
    obs = max(st['maxbits']['A'], st['maxbits']['U'])
    cf = K.closed_form_bits(R, m, B) if R else 0.0
    # sec 1.3: U entries <= mu_R, A entries <= alpha mu_R ; closed form in (R, m, B)
    assert st['maxbits']['U'] <= st['lmu'] + 1 + 1e-9 and (not R or st['lmu'] <= cf + 1e-6), 'closed-form'
    assert st['maxbits']['A'] <= K.bl(st['alpha']) + st['lmu'] + 1 + 1e-9, 'A-bits'
    T.ik.append(dict(src=src, k=len(rows), m=m, R=R, B=B, obs=obs, growth=obs - B, inst=st['lmu'], cf=cf,
                     passes=st['ops']['passes'], divs=st['ops']['divs'], axpy=st['ops']['axpy'], qbits=st['maxbits']['q']))
    T.add('int_kernel'); return out


def chk_lag(T, mods, b1, b2):
    out = FC.lagrange_inst(b1, b2, T.st)
    assert out == mods['Z'].lagrange(b1, b2), 'lagrange output differs'
    T.add('lagrange'); return out


def chk_lll(T, mods, B):
    out = FC.lll_inst(B, T.st)
    ref = mods['Z'].lll(B)
    assert out[0] == ref[0] and out[1] == ref[1] and out[2] == ref[2], 'lll output differs'
    T.add('lll'); return out


def chk_zr(T, mods, x, th0, rho, Mrel):
    out = FC.zr_inst(x, th0, rho, Mrel, T.st, mods['M'].rank_exact, mods['C6'].ext_unit)
    assert out == mods['C6'].zr_readout(x, th0, rho, Mrel), 'zr_readout output differs'
    T.add('zr'); return out


# ------------------------------------------------------------------ directed inputs (Q124-A03 sec 2 categories, regenerated)
def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a


def primitive(rng, r, e):
    while True:
        x = [rng.randint(-e, e) for _ in range(r)]
        g = 0
        for v in x: g = gcd(g, v)
        if g == 1: return x


def mode_direct(mods, seed, N):
    rng = random.Random(seed); T = Tally()
    for it in range(N):
        # single-row kernels: mixed sign, zeros, Fibonacci
        m = rng.randint(2, 6); Bb = rng.choice([3, 8, 21])
        row = [rng.choice([-1, 1]) * rng.randint(0, 2 ** Bb - 1) for _ in range(m)]
        if rng.random() < 0.3: row[rng.randrange(m)] = 0
        if any(row): chk_ik(T, mods, [row], m, 'dir-1row')
        n = rng.randint(5, 30)
        fr =[fib(n), -fib(n + 1)] + [rng.randint(-9, 9) for _ in range(rng.randint(0, 4))]
        chk_ik(T, mods, [fr], len(fr), 'dir-fib')
        # multi-row kernels: k <= 5 rows, m <= 6 columns, entries <= 21 bits, dependent / zero rows, Fibonacci rows
        k = rng.randint(2, 5); m = rng.randint(k + 1, 6); Bb = rng.choice([3, 6, 12, 21])
        rows = [[rng.randint(-(2 ** Bb - 1), 2 ** Bb - 1) if rng.random() < 0.85 else 0 for _ in range(m)] for _ in range(k)]
        if rng.random() < 0.2: rows[-1] = [a + b for a, b in zip(rows[0], rows[1])]
        if rng.random() < 0.1: rows[rng.randrange(k)] = [0] * m
        if rng.random() < 0.15:
            n = rng.randint(10, 28); rows[0] = [fib(n + c) * (-1) ** c for c in range(m)]
        chk_ik(T, mods, rows, m, 'dir-krow')
        # Lagrange: Fibonacci near-parallel pairs and random pairs in Z^3
        n = rng.randint(5, 60)
        b1 = [fib(n), fib(n + 1), rng.randint(-3, 3)]; b2 = [fib(n + 1), fib(n + 2), rng.randint(-3, 3)]
        if any(b1) and any(b2) and b1[0] * b2[1] - b1[1] * b2[0] != 0: chk_lag(T, mods, b1, b2)
        e = 10 ** rng.randint(1, 9); x = primitive(rng, 3, e)
        if all(x):
            E = chk_ik(T, mods, [x], 3, 'dir-rel3'); chk_lag(T, mods, *E)
        # LLL on relation lattices x^perp, r = 4 and 5 (rank 3 / 4 bases from the saturated kernel)
        r = rng.choice([4, 5]); e = 10 ** rng.randint(1, 9); x = primitive(rng, r, e)
        if all(x):
            E = chk_ik(T, mods, [x], r, 'dir-rel%d' % r); chk_lll(T, mods, E)
    return T


# ------------------------------------------------------------------ natural chains (record frozen calls, replay)
def mode_natural(mods, seed, per, jsonl):
    rec = []; M, g7, Z, C6, G2 = mods['M'], mods['g7'], mods['Z'], mods['C6'], mods['G2']
    o_ik_M, o_ik_g7, o_lll, o_lag, o_zr = M.int_kernel, g7.int_kernel, Z.lll, Z.lagrange, C6.zr_readout

    def w_ikM(rows, m): rec.append(('int_kernel', dict(rows=[list(r) for r in rows], m=m))); return o_ik_M(rows, m)
    def w_ikg7(rows, m): rec.append(('int_kernel', dict(rows=[list(r) for r in rows], m=m))); return o_ik_g7(rows, m)
    def w_lll(B): rec.append(('lll', dict(B=[list(b) for b in B]))); return o_lll(B)
    def w_lag(b1, b2): rec.append(('lagrange', dict(b1=list(b1), b2=list(b2)))); return o_lag(b1, b2)
    def w_zr(x, th0, rho, Mrel):
        rec.append(('zr', dict(x=list(x), th0=[F(v) for v in th0], rho=F(rho), Mrel=[list(v) for v in Mrel]))); return o_zr(x, th0, rho, Mrel)
    M.int_kernel, g7.int_kernel, Z.lll, Z.lagrange, C6.zr_readout = w_ikM, w_ikg7, w_lll, w_lag, w_zr
    buf = io.StringIO(); t0 = time.time()
    try:
        with contextlib.redirect_stdout(buf):
            Z.mode_chain(seed, per)            # CL6 no-scan chain: rank 4 (LLL) / rank 3 (Lagrange) + C3 kernels
            G2.mode_chain(seed, per)           # CL7 chain: rank 5 / 4 (LLL) / 3 (Lagrange) + multi-row g7 kernels
    finally:
        M.int_kernel, g7.int_kernel, Z.lll, Z.lagrange, C6.zr_readout = o_ik_M, o_ik_g7, o_lll, o_lag, o_zr
    chain_s = time.time() - t0
    tail = [ln for ln in buf.getvalue().splitlines() if ln.startswith(('NOSCAN-CHAIN', 'G2', 'CHAIN'))]
    with open(jsonl, 'w') as fh:
        for fn, d in rec:
            dd = dict(d)
            if fn == 'zr':
                dd['th0'] = [[v.numerator, v.denominator] for v in d['th0']]; dd['rho'] = [d['rho'].numerator, d['rho'].denominator]
            fh.write(json.dumps(dict(fn=fn, **dd)) + '\n')
    T = replay(mods, [(fn, d) for fn, d in rec], 'nat')
    return T, chain_s, tail, len(rec)


def replay(mods, items, tag):
    T = Tally()
    for fn, d in items:
        if fn == 'int_kernel': chk_ik(T, mods, d['rows'], d['m'], tag + ('-1row' if len(d['rows']) == 1 else '-krow'))
        elif fn == 'lagrange': chk_lag(T, mods, d['b1'], d['b2'])
        elif fn == 'lll': chk_lll(T, mods, d['B'])
        elif fn == 'zr': chk_zr(T, mods, d['x'], d['th0'], d['rho'], d['Mrel'])
    return T


def mode_file(mods, path):
    items = []
    for ln in open(path):
        d = json.loads(ln); fn = d.pop('fn')
        if fn == 'zr':
            d['th0'] = [F(a, b) for a, b in d['th0']]; d['rho'] = F(*d['rho'])
        items.append((fn, d))
    return replay(mods, items, 'file')


# ------------------------------------------------------------------ report
def report(T, title):
    print('== %s ==' % title)
    print('calls: %s' % ', '.join('%s %d' % kv for kv in sorted(T.n.items())))
    if T.ik:
        groups = {}
        for r in T.ik: groups.setdefault((r['src'], r['R']), []).append(r)
        print('int_kernel  src          R  calls  maxB  max_growth_bits  max_obs_bits  max_inst_bound  closed_form(R,m,B)max  max_passes  max_qbits')
        for (src, R), L in sorted(groups.items()):
            print('            %-12s %d %6d %5d %16d %13d %15.1f %21.1f %11d %10d' % (
                src, R, len(L), max(x['B'] for x in L), max(x['growth'] for x in L), max(x['obs'] for x in L),
                max(x['inst'] for x in L), max(x['cf'] for x in L), max(x['passes'] for x in L), max(x['qbits'] for x in L)))
    keys = sorted(k for k in T.st if isinstance(T.st[k], list))
    if keys:
        print('Fraction sizes (max numerator bits / max denominator bits):')
        for k in keys: print('            %-14s %5d / %d' % (k, T.st[k][0], T.st[k][1]))
    other = sorted(k for k in T.st if not isinstance(T.st[k], list))
    if other: print('counters: ' + ', '.join('%s %s' % (k, T.st[k]) for k in other))
    print('VIOLATIONS 0 (every bound of sec 1-4 asserted on every call; instrumented output == frozen output on every call)')


if __name__ == '__main__':
    a = sys.argv[1:]; mods = load(a[0]); mode = a[1]
    if mode == 'direct':
        T = mode_direct(mods, int(a[2]), int(a[3])); report(T, 'DIRECT seed=%s N=%s' % (a[2], a[3]))
    elif mode == 'natural':
        out = a[4] if len(a) > 4 else 'natural_inputs.jsonl'
        T, cs, tail, nrec = mode_natural(mods, int(a[2]), int(a[3]), out)
        for ln in tail: print('frozen chain: ' + ln)
        print('recorded %d frozen calls (chains %.0f s) -> %s' % (nrec, cs, out))
        report(T, 'NATURAL seed=%s per=%s' % (a[2], a[3]))
    elif mode == 'file':
        T = mode_file(mods, a[2]); report(T, 'FILE %s' % a[2])
