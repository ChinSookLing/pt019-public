# PT019-T6 Hesper directed tests: umn_v2.construct (60cd0040...) exact angle order on rank-2 near-parallel inputs
# (entries Q, Q+1), analogue of the high-rank g2cl7 umn_r7 float atan2 counterexample (Q209 item 4). Frozen umn.py for contrast.
# Independent oracle: half-plane normal form + cross-product comparison only (no Fraction key, no float).
import sys, os, hashlib, importlib.util, random, math, functools
H = os.path.dirname(os.path.abspath(__file__))
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def ld(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
assert sha(os.path.join(H, 'umn_v2.py')) == '60cd0040e8d1a97d8aa75a18e0341fa818f6c3f9b90189d20591649c5abc7824'
assert sha(os.path.join(H, 'umn_frozen.py')) == 'e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0'
U2 = ld('umn_v2', os.path.join(H, 'umn_v2.py')); U0 = ld('umn_frozen', os.path.join(H, 'umn_frozen.py'))
det = lambda a, b: a[0] * b[1] - a[1] * b[0]
nf = lambda l: (l[0], l[1]) if (l[1] > 0 or (l[1] == 0 and l[0] > 0)) else (-l[0], -l[1])
def before(a, b):            # angle(a) < angle(b) on [0, pi) for normal forms: a on x-axis first, else det(a, b) > 0
    if a[1] == 0 and b[1] == 0: return False
    if a[1] == 0: return True
    if b[1] == 0: return False
    return det(a, b) > 0
def oracle(S):
    reps = [nf(l) for l in S]; lines = []
    for a in reps:
        if all(det(a, b) != 0 for b in lines): lines.append(a)
    lines.sort(key=functools.cmp_to_key(lambda a, b: -1 if before(a, b) else (1 if before(b, a) else 0)))
    return lines
def check(S):
    """returns (ok, detail) for umn_v2 on S against the oracle"""
    try: w, v = U2.construct(S)
    except Exception as e: return False, 'v2 raised %s %s' % (type(e).__name__, e)
    L = oracle(S); a, b = L[0], L[1]
    m = (a[0] + b[0], a[1] + b[1]); g = math.gcd(*map(abs, m)); wo = (-m[1] // g, m[0] // g)
    if tuple(w) != wo: return False, 'w %s != oracle %s' % (w, wo)
    if any(x == 0 for x in v): return False, 'zero v'
    if math.gcd(*map(abs, w)) != 1: return False, 'w not primitive'
    ia = next(k for k, l in enumerate(S) if det(nf(l), a) == 0); ib = next(k for k, l in enumerate(S) if det(nf(l), b) == 0)
    if abs(v[ia]) != abs(v[ib]): return False, '|v_a| != |v_b|'
    if any(det(m, l) == 0 for l in S): return False, 'm parallel to a row'
    if any(before(a, nf(l)) and before(nf(l), b) for l in S): return False, 'a row strictly between the chosen lines'
    return True, 'w=%s |v|max~2^%.1f' % (w, math.log2(max(map(abs, v))))
def frozen(S):
    try: U0.construct(S); return 'ok'
    except Exception as e: return '%s: %s' % (type(e).__name__, str(e)[:40])
QS = [('2^30', 2**30), ('2^52', 2**52), ('2^53', 2**53), ('2^55', 2**55), ('2^60', 2**60), ('2^100', 2**100), ('2^1100', 2**1100)]
FAM = {   # rank-2 analogues of g2cl7 A=[[1,0,0],[0,1,0],[Q,1,0],[Q+1,1,0],...]: in-plane rows (1,0),(0,1),(Q,1),(Q+1,1)
 'F1 (1,0),(0,1),(Q,1),(Q+1,1),(1,1)':        lambda Q: [(1, 0), (0, 1), (Q, 1), (Q + 1, 1), (1, 1)],
 'F2 (Q,1),(Q+1,1),(0,1),(1,2),(2,1)':        lambda Q: [(Q, 1), (Q + 1, 1), (0, 1), (1, 2), (2, 1)],
 'F3 (Q,Q+1),(Q+1,Q+2),(1,0),(0,1),(1,-1)':   lambda Q: [(Q, Q + 1), (Q + 1, Q + 2), (1, 0), (0, 1), (1, -1)],
 'F4 (1,Q),(1,Q+1),(-1,0),(1,1),(1,-1)':      lambda Q: [(1, Q), (1, Q + 1), (-1, 0), (1, 1), (1, -1)],
 'F5 (-Q,1),(-Q-1,1),(1,0),(0,-1),(-1,1)':    lambda Q: [(-Q, 1), (-Q - 1, 1), (1, 0), (0, -1), (-1, 1)],
 'F6 S=(Q,1),(Q+1,1),(2Q+1,2) (Q172)':        lambda Q: [(Q, 1), (Q + 1, 1), (2 * Q + 1, 2)],
 'F7 (1,0),(Q,1),(Q+1,1),(2Q,2),(-Q-1,-1)':   lambda Q: [(1, 0), (Q, 1), (Q + 1, 1), (2 * Q, 2), (-Q - 1, -1)],
 'F8 (Q,1),(Q+1,1),(Q+2,1),(Q+3,1),(1,0)':    lambda Q: [(Q, 1), (Q + 1, 1), (Q + 2, 1), (Q + 3, 1), (1, 0)],
}
rng = random.Random(20261211); fails = 0; nperm = 0
print('family | Q | v2 vs oracle | invariance (40 perm+sign+list) | frozen umn.py')
for fn, f in FAM.items():
    for qn, Q in QS:
        S = f(Q); ok, d = check(S); fails += not ok
        w0 = U2.construct(S)[0] if ok else None; inv = 'n/a'
        if ok:
            bad = 0
            for _ in range(40):
                T = [(lambda e: (e * l[0], e * l[1]))(rng.choice((1, -1))) for l in S]; rng.shuffle(T)   # whole-row sign flip + permutation
                if rng.random() < 0.5: T = [list(l) for l in T]
                ok2, _d = check(T); nperm += 1
                if not ok2 or tuple(U2.construct(T)[0]) != tuple(w0): bad += 1
            inv = 'same w %d/40' % (40 - bad); fails += bad
        print('%s | %s | %s %s | %s | %s' % (fn, qn, 'PASS' if ok else 'FAIL', d, inv, frozen(S)))
print('TOTAL directed cases %d, permuted %d, failures %d' % (len(FAM) * len(QS), nperm, fails))
sys.exit(1 if fails else 0)
