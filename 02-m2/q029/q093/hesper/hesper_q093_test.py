"""PT019-Q093 Hesper (A03) independent TEST of poly45 v2 (iterative egcd).
Independent of Opus's q093.py harness (written from scratch). Frozen files are never edited:
pkg_frozen/ = copies of frozen poly45 22fa8940..., selector 43310791..., lattice da729a71... (+ finite.json ac9e2b95...)
pkg_v2/     = same selector/lattice/finite.json + poly45 v2 a9ce1a4c...
usage: python3 -I hesper_q093_test.py MODE [args]
  eq                      T1 frozen==v2 egcd (all |a|,|b|<=300 + 50k random up to 1e60)
  eq2 SEED N              T2 v2==lattice.egcd on N random pairs (+ zeros, signs, Fibonacci); run with several seeds, total >= 100k
  rule SEED N             T3 rule()/polygons() frozen==v2 on N random planes
  sel SEED N              T3b select() frozen package == v2 package on N random 5-speed inputs
  long PKG n1 n2 ...      T4 under recursion limit 1000: rule (Q087 plane, (F_n,-F_(n-1))) and select(U=F_n p - F_(n-1) q) in package PKG
"""
import sys, os, hashlib, random, math, importlib.util
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__))
PIN = {('pkg_frozen', 'poly45.py'): '22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0',
       ('pkg_v2', 'poly45.py'): 'a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e',
       ('pkg_frozen', 'selector.py'): '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad',
       ('pkg_v2', 'selector.py'): '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad',
       ('pkg_frozen', 'lattice.py'): 'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb',
       ('pkg_v2', 'lattice.py'): 'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb'}
for (d, f), h in PIN.items():
    assert hashlib.sha256(open(os.path.join(HERE, d, f), 'rb').read()).hexdigest() == h, (d, f)
assert sys.getrecursionlimit() == 1000, sys.getrecursionlimit()

def load(d, f, name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, d, f))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

PP, QQ = (0, -1, 0, 1, 0), (-1, -5, -5, -6, -8)   # Q087 plane

def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a          # standard F_0 = 0, F_1 = 1

def closed_ok(U, t):
    n, d = t.numerator, t.denominator
    return all(6 * min(u * n % d, d - u * n % d) >= d for u in U)

def check_triple(a, b, r):
    g, x, y = r
    assert g == math.gcd(a, b) and x * a + y * b == g, (a, b, r)

def mode_eq():
    P1 = load('pkg_frozen', 'poly45.py', 'p45_frozen'); P2 = load('pkg_v2', 'poly45.py', 'p45_v2')
    LT = load('pkg_frozen', 'lattice.py', 'lat_frozen')
    n1 = 0
    for a in range(-300, 301):
        for b in range(-300, 301):
            x = P1.egcd(a, b); y = P2.egcd(a, b)
            assert x == y, (a, b, x, y); check_triple(a, b, y); n1 += 1
    rng = random.Random(93)
    for _ in range(50000):
        a = rng.randint(-10 ** 60, 10 ** 60) // 10 ** rng.randint(0, 59)
        b = rng.randint(-10 ** 60, 10 ** 60) // 10 ** rng.randint(0, 59)
        assert P1.egcd(a, b) == P2.egcd(a, b); n1 += 1
    print('T1 EQ frozen-vs-v2: %d pairs (all |a|,|b|<=300 incl. zeros/signs + 50,000 random up to 1e60): identical triples, g=math.gcd, Bezout OK' % n1)

def mode_eq2(seed, count):
    P1 = load('pkg_frozen', 'poly45.py', 'p45_frozen'); P2 = load('pkg_v2', 'poly45.py', 'p45_v2')
    LT = load('pkg_frozen', 'lattice.py', 'lat_frozen')
    rng = random.Random(seed)
    n2 = 0; zeros = 0
    def both(a, b):
        y = P2.egcd(a, b); z = LT.egcd(a, b); assert y == z, (a, b, y, z); check_triple(a, b, y)
    for a in range(-100, 101):
        for b in (0,):
            both(a, b); both(b, a); n2 += 2; zeros += 2
    for i in range(count):
        k = 3000 if i % 400 == 0 else rng.choice([3, 20, 60, 150])
        a = rng.randint(-10 ** k, 10 ** k) // 10 ** rng.randint(0, k - 1)
        b = rng.randint(-10 ** k, 10 ** k) // 10 ** rng.randint(0, k - 1)
        if rng.random() < 0.03: a = 0
        if rng.random() < 0.03: b = 0
        zeros += (a == 0) + (b == 0)
        both(a, b); n2 += 1
    for n in list(range(2, 200)) + list(range(999, 5001, 250)):
        for s1 in (1, -1):
            for s2 in (1, -1):
                both(s1 * fib(n), s2 * fib(n - 1)); both(s1 * fib(n - 1), s2 * fib(n)); n2 += 2
    for (a, b), want in {(0, 0): (0, 1, 0), (5, 0): (5, 1, 0), (-5, 0): (5, -1, 0), (0, 7): (7, 0, 1), (0, -7): (7, 0, -1)}.items():
        assert P2.egcd(a, b) == want == LT.egcd(a, b) == P1.egcd(a, b), (a, b)
    print('T2 EQ v2-vs-lattice.egcd seed=%d: %d pairs (%d random, digits up to 150 and every 400th up to 3000, with %d zero entries, both signs; 402 zero-axis pairs; '
          'signed Fibonacci pairs n=2..199 and 999..4749 step 250): identical triples, g=math.gcd, Bezout OK; '
          'explicit (0,0)=(0,1,0),(5,0)=(5,1,0),(-5,0)=(5,-1,0),(0,7)=(7,0,1),(0,-7)=(7,0,-1) in all three' % (seed, n2, count, zeros))

def rand_case(rng, big):
    while True:
        p = tuple(rng.randint(-6, 6) for _ in range(5)); q = tuple(rng.randint(-6, 6) for _ in range(5))
        if any(x == 0 and y == 0 for x, y in zip(p, q)): continue
        if all(x * q[0] == y * p[0] for x, y in zip(p, q)) and (p[0] or q[0]): continue
        for _ in range(200):
            a = rng.randint(-big, big); b = rng.randint(-big, big)
            if math.gcd(a, b) == 1 and all(a * x + b * y > 0 for x, y in zip(p, q)): return p, q, a, b

def mode_rule(seed, count):
    P1 = load('pkg_frozen', 'poly45.py', 'p45_frozen'); P2 = load('pkg_v2', 'poly45.py', 'p45_v2')
    rng = random.Random(seed); hits = 0
    for i in range(count):
        p, q, a, b = rand_case(rng, rng.choice([10, 10 ** 5, 10 ** 30]))
        pl1 = P1.polygons(p, q); pl2 = P2.polygons(p, q); assert pl1 == pl2
        r1 = P1.rule(p, q, a, b); r2 = P2.rule(p, q, a, b); r3 = P2.rule(p, q, a, b, polys=pl1)
        assert r1 == r2 == r3, (p, q, a, b); hits += r1 is not None
        if r1 is not None:
            U = [a * x + b * y for x, y in zip(p, q)]; assert closed_ok(U, r1[0])
    print('T3 RULE seed=%d: %d random planes (|p_i|,|q_i|<=6), primitive positive (a,b) up to 1e30: polygons and rule output identical '
          'frozen vs v2 (with/without prebuilt list); %d returned a time, each closed certificate OK' % (seed, count, hits))

def mode_sel(seed, count):
    import subprocess, json
    rng = random.Random(seed); inputs = []
    for _ in range(count):
        k = rng.choice([1, 2, 4, 8, 20, 60])
        U = [rng.randint(1, 10 ** k) * rng.choice([1, -1]) for _ in range(5)]
        inputs.append(U)
    outs = {}
    for pkg in ('pkg_frozen', 'pkg_v2'):
        code = ('import sys,json;sys.path.insert(0,%r);import selector as S;out=[]\n'
                'for U in json.load(sys.stdin):\n'
                ' try:\n  r=S.select(U);out.append([str(r.time),r.branch,r.shortest_relation_squared,r.plane_determinant])\n'
                ' except Exception as e:\n  out.append(["EXC",type(e).__name__,str(e)[:80],None])\n'
                'print(json.dumps(out))') % os.path.join(HERE, pkg)
        res = subprocess.run([sys.executable, '-I', '-c', code], input=json.dumps(inputs), capture_output=True, text=True, check=True)
        outs[pkg] = json.loads(res.stdout)
    assert outs['pkg_frozen'] == outs['pkg_v2']
    br = {}
    for o in outs['pkg_v2']: br[o[1]] = br.get(o[1], 0) + 1
    exc = sum(o[0] == 'EXC' for o in outs['pkg_v2'])
    print('T3b SELECT seed=%d: %d random signed 5-speed inputs (up to 1e60): frozen package and v2 package return identical '
          '(time, branch, Z, D) on every input; exceptions %d; branches %s' % (seed, count, exc, dict(sorted(br.items()))))

def mode_long(pkg, ns):
    sys.path.insert(0, os.path.join(HERE, pkg))
    import poly45, selector
    assert hashlib.sha256(open(poly45.__file__, 'rb').read()).hexdigest() == PIN[(pkg, 'poly45.py')]
    assert hashlib.sha256(open(selector.__file__, 'rb').read()).hexdigest() == PIN[(pkg, 'selector.py')]
    print('recursion limit %d; package %s; poly45 %s' % (sys.getrecursionlimit(), pkg, PIN[(pkg, 'poly45.py')][:8]))
    for n in ns:
        a, b = fib(n), -fib(n - 1)
        U = [a * x + b * y for x, y in zip(PP, QQ)]; assert all(u > 0 for u in U)
        try:
            r = poly45.rule(PP, QQ, a, b); ok = r is not None and closed_ok(U, r[0])
            rr = 'returned, t den %d bits, closed cert %s' % (r[0].denominator.bit_length(), 'OK' if ok else 'FAIL') if r else 'None'
        except RecursionError:
            rr = 'RecursionError'
        try:
            s = selector.select(U); ok = closed_ok(U, s.time)
            sr = 'returned branch=%s Z=%s D=%s, t den %d bits, closed cert %s' % (s.branch, s.shortest_relation_squared, s.plane_determinant,
                                                                         s.time.denominator.bit_length(), 'OK' if ok else 'FAIL')
        except RecursionError:
            sr = 'RecursionError'
        print('n=%d (U max %d bits): rule %s | select %s' % (n, max(U).bit_length(), rr, sr), flush=True)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'eq': mode_eq()
    elif a[0] == 'eq2': mode_eq2(int(a[1]), int(a[2]))
    elif a[0] == 'rule': mode_rule(int(a[1]), int(a[2]))
    elif a[0] == 'sel': mode_sel(int(a[1]), int(a[2]))
    elif a[0] == 'long': mode_long(a[1], [int(x) for x in a[2:]])
