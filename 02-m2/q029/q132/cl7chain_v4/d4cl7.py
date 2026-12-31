"""PT019-Q126 (Hesper) d4cl7.py v2 = Q111 d4cl7.py (efeb979a...) with witness = R7 (plane7.r7_read, Q129-A02 v3 6f9d792d...,
signed limited domain Q123-A00 sec. 1); the pair scan is kept only as witness_scan_reference (not called) and the C45 runtime
fallback (Q111 L25) is removed: None -> R7NoClosedTime, outside the domain -> plane7.R7DomainError (both hard fail, logged apart).
TEST harness.  --- Q111 docstring follows ---
PT019-Q111 (Hesper) d4cl7.py = Q058 d4.py (38de71e0...) with the witness D-scan (L22-26) replaced by the REAL
CL7.c45_read (cl7bind.c45_fallback); the pair phase (L16-21) is kept unchanged. TEST harness.  --- original docstring follows ---
4d on-demand finite certificate rule, TEST on keys from sample7.out (first K lines).
Per key: A (HNF rows), L = max |l_k|_1, UMN center theta = t*w (t: closed-1/6 time for the <= 5 distinct |v|, found by exhaustive
search as a stand-in for the signed six-runner selector A49-T01), rho = 1/(42 L), box condition checked exactly.
Finite domain F_A = { x primitive : 0 < (Ax)_1 < ... < (Ax)_6, |s| + |p| <= 21 L } enumerated completely; each member gets an
integer witness a/D (pair denominators first, then D = 2, 3, ...) accepted by 7*min(a u mod D, D - a u mod D) >= D.
Above the threshold: LR2-SQ readout (S91 sec 2) on random primitive x with 2 rho |x|_1 > 1, integer acceptance.
usage: d4.py sample7.out K"""
import sys, os, ast, random
from fractions import Fraction as F
from math import gcd, floor, ceil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, '/workspace/work/pt019/q029/q099/frozen/q058')   # Q111: frozen Q058 modules (read-only)
import umn, cl7bind as CLB
import plane7 as P7                        # PT019-Q129-A02 plane7.py v3 (sha 6f9d792d...11034c1c)
def nrm(x):
    x = x - floor(x); return min(x, 1 - x)
def ok(u, a, D): return 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in u)
class R7NoClosedTime(RuntimeError):
    """R7 returned None on the signed domain: u = A x has no closed 1/7-safe time (R7-EX); fail closed, report."""
def witness(u, A, x):
    """7.12 = R7 (PT019-Q123-A00): family stage cached in plane7, per-x readout; no pair scan, no C45 fallback."""
    r = P7.r7_read(A, x, u)               # raises P7.R7DomainError outside the signed domain (logged apart from None)
    if r is None:
        raise R7NoClosedTime((u, A, x))
    a, D = r
    assert ok(u, a, D)                    # 7.14 closed integer acceptance, recomputed independently
    return a, D
def witness_scan_reference(u):           # Q126: the old pair loop, comparison runs only (never called by the chain); no C45 line
    for i in range(6):
        for j in range(i + 1, 6):
            D = u[i] + u[j]
            for a in range(1, D):
                if ok(u, a, D): return a, D
    return None
def sgn(x): return (x > 0) - (x < 0)
def lr2sq(theta, rho, s, p):
    L1 = abs(s) + abs(p); f0 = p * theta[0] - s * theta[1]; k = ceil(f0 - rho * L1); assert k <= f0 + rho * L1
    tau = (k - f0) / L1; th = (theta[0] + tau * sgn(p), theta[1] - tau * sgn(s))
    if s != 0:
        S = abs(s); m = 0 if S == 1 else ((-k) * pow(p % S, -1, S)) % S; t = (th[0] + m) / s
    else:
        t = th[1] / p
    return t - floor(t)
def main():
    lines = [l for l in open(sys.argv[1]) if l.startswith('u=')][:int(sys.argv[2])]
    rng = random.Random(4040)
    for ln in lines:
        Hb = ast.literal_eval(ln.split('HNF=')[1].split(' key=')[0]); A = [(Hb[0][k], Hb[1][k]) for k in range(6)]
        w, v = umn.construct(A); c, D = umn.lrc_time(v, 6); t = F(c, D); theta = (t * w[0], t * w[1])
        L = max(abs(a) + abs(b) for a, b in A); rho = F(1, 42 * L)
        assert all(rho * (abs(a) + abs(b)) <= nrm(a * theta[0] + b * theta[1]) - F(1, 7) for a, b in A)
        X = 21 * L; mem = dup = 0
        for s in range(-X, X + 1):
            for p in range(-(X - abs(s)), X - abs(s) + 1):
                if gcd(s, p) != 1: continue
                u = [a * s + b * p for a, b in A]
                if u[0] <= 0 or any(u[k] >= u[k + 1] for k in range(5)): continue
                a_, D_ = witness(u, A, (s, p)); assert ok(u, a_, D_); mem += 1
        st = 0
        while st < 500:
            s, p = rng.randint(-10 ** 6, 10 ** 6), rng.randint(-10 ** 6, 10 ** 6)
            if gcd(s, p) != 1 or 2 * rho * (abs(s) + abs(p)) <= 1: continue
            u = [abs(a * s + b * p) for a, b in A]
            if 0 in u: continue
            tt = lr2sq(theta, rho, s, p); assert ok(u, tt.numerator, tt.denominator); st += 1
        print('key HNF=%s L=%d w=%s t=%s theta=(%s,%s) rho=1/%d threshold 21L=%d : finite members=%d all witnessed; LR2-SQ above threshold 500/500' % (
            Hb, L, w, t, theta[0], theta[1], 42 * L, X, mem), flush=True)

if __name__ == '__main__':
    main()
