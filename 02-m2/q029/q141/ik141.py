"""PT019-Q141 (Hesper, A03) ik141.py -- instrumented copy of the frozen int_kernel (m2_first.py L127 ef21a943... /
g7.py L83 da32a0a3..., same algorithm; Q133 ikcheck.py instrumentation ideas reused) bound to the CURRENT chains' real
int_kernel entry points by attribute wrapping (frozen files never edited; chain6_v6 / cl7chain_v4 never edited).

Every call: (1) frozen function runs, (2) instrumented copy runs, outputs asserted identical, (3) Q133 sec 1 bounds as
signed PROOF in Q139-A00 (a) asserted:
  - per row (nonzero active part only; zero active rows skipped, mu unchanged):  K1 T <= max(1, 2 beta);
    quotients |q| <= a_r + 1;  Gamma_r (per-pass product prod(1+max|q|)) <= 2 a_r 3^beta_r;  mu_r <= Gamma_r mu_{r-1};
    a_r <= alpha_r mu_{r-1};  recurrence log2 mu_r <= log2 6 + (1+log2 3) log2 alpha_r + (2+log2 3) log2 mu_{r-1}, mu_0 = 1
  - closed form, R = actual nonzero processed rows, B = max input bit length:
      log2 mu_R <= CF = d (c^R - 1)/(c - 1),  c = 2 + log2 3,  d = log2 6 + (1 + log2 3) log2(m (2^B - 1))
    U (transform matrix) bit bound   bU = floor(CF_up) + 1
    A (transformed matrix A0 U, every intermediate value) bit bound  bA = floor(log2(m(2^B-1)) + CF_up) + 1
      (|A| <= alpha mu_R <= m(2^B-1) mu_R ; alpha = max row l1 norm)
    CF_up: the full expression evaluated in Decimal (60 digits) plus 1e-40, i.e. rounded UP; no table value is used.
    bitlen(v) <= floor(log2|v|) + 1, so |v| <= 2^CF_up  =>  bitlen(v) <= floor(CF_up) + 1.
Observed maxima are over every intermediate value (after every column update), U and A recorded separately."""
import sys, os, json, decimal
from math import log2

D = decimal.Context(prec=60, rounding=decimal.ROUND_CEILING)
LN2 = D.ln(decimal.Decimal(2)); LN3 = D.ln(decimal.Decimal(3)); LN6 = D.ln(decimal.Decimal(6))
LAM = D.divide(LN3, LN2)
C = D.add(decimal.Decimal(2), LAM)
EPS = decimal.Decimal('1e-40')
LAMf = log2(3)


def dlog2(x):
    return D.divide(D.ln(decimal.Decimal(x)), LN2)


def bl(v):
    return abs(v).bit_length()


def cf_up(R, m, B):
    """closed form log2 mu_R bound, rounded up (Decimal, ROUND_CEILING context, + EPS)"""
    if R == 0:
        return decimal.Decimal(0)
    d = D.add(D.divide(LN6, LN2), D.multiply(D.add(1, LAM), dlog2(m * (2 ** B - 1))))
    cR = D.power(C, R)
    return D.add(D.divide(D.multiply(d, D.subtract(cR, 1)), D.subtract(C, 1)), EPS)


def bounds_bits(R, m, B):
    cf = cf_up(R, m, B)
    bU = int(cf.to_integral_value(rounding=decimal.ROUND_FLOOR)) + 1
    la = D.add(dlog2(m * (2 ** B - 1)), cf)
    bA = int(la.to_integral_value(rounding=decimal.ROUND_FLOOR)) + 1
    return float(cf), bU, bA


def int_kernel_inst(rows, m):
    A = [list(r) for r in rows]
    U = [[int(i == j) for j in range(m)] for i in range(m)]
    alpha = [sum(abs(v) for v in r) for r in rows]
    mu = 1; lmu = 0.0; pc = 0
    bitsU = 1 if m else 0
    bitsA = max([bl(v) for r in A for v in r] + [0])
    qbits = 0; rrecs = []; passes_tot = 0
    for r in range(len(A)):
        if pc >= m:
            rrecs.append(dict(row=r, skip='pc>=m'))
            break
        act = [A[r][c] for c in range(pc, m)]
        nzv = [abs(v) for v in act if v]
        a = max(nzv) if nzv else 0
        p1 = min(nzv) if nzv else 0
        mu0 = mu
        piv = []; qs = []
        while True:
            nz = [c for c in range(pc, m) if A[r][c] != 0]
            if not nz:
                break
            c0 = min(nz, key=lambda c: abs(A[r][c]))
            for M_ in (A, U):
                for row in M_:
                    row[pc], row[c0] = row[c0], row[pc]
            piv.append(A[r][pc]); qp = []
            done = True
            for c in range(pc + 1, m):
                if A[r][c] != 0:
                    q = A[r][c] // A[r][pc]
                    qp.append(q); qbits = max(qbits, bl(q))
                    for M_ in (A, U):
                        for row in M_:
                            row[c] -= q * row[pc]
                    bitsA = max(bitsA, max(bl(A[i][c]) for i in range(len(A))))
                    bitsU = max(bitsU, max(bl(U[i][c]) for i in range(m)))
                    if A[r][c] != 0:
                        done = False
            qs.append(qp)
            if done:
                break
        T = len(piv); passes_tot += T
        mu = max(abs(v) for row in U for v in row) if m else 1
        rec = dict(row=r, active=bool(T), a=a, p1=(piv[0] if T else 0), T=T, pivots=piv, q=qs,
                   mu0_bits=bl(mu0), mu1_bits=bl(mu))
        if T:
            beta = p1.bit_length()
            assert T <= max(1, 2 * beta), ('K1', rec)
            assert all(abs(q) <= a + 1 for qp in qs for q in qp), ('qbound', rec)
            prod = 1
            for qp in qs:
                prod *= 1 + max([abs(q) for q in qp] + [0])
            Gam = 2 * a * 3 ** beta
            assert prod <= Gam, ('G-lemma', rec)
            assert mu <= Gam * mu0, ('G-U', rec)
            assert a <= alpha[r] * mu0, ('R', rec)
            lmu = log2(6) + (1 + LAMf) * log2(alpha[r]) + (2 + LAMf) * lmu
            assert log2(mu) <= lmu + 1e-9, ('recurrence', rec)
            rec.update(beta=beta, prod_bits=bl(prod), Gam_bits=bl(Gam))
        else:
            assert mu == mu0, ('zero-row-mu', rec)
        rrecs.append(rec)
        if any(A[r][c] != 0 for c in range(pc, m)):
            pc += 1
    ker = [[U[i][c] for i in range(m)] for c in range(pc, m)]
    for z in ker:
        for rr in rows:
            assert sum(x * y for x, y in zip(rr, z)) == 0
    return ker, dict(rows=rrecs, bitsU=bitsU, bitsA=bitsA, qbits=qbits, lmu_inst=lmu, passes=passes_tot,
                     alpha=max(alpha) if alpha else 0, rank=pc)


def check_call(rows, m, frozen_out, entry, site, label):
    out, st = int_kernel_inst(rows, m)
    assert out == frozen_out, ('output differs from frozen', entry, site)
    B = max([bl(v) for r in rows for v in r] + [1])
    R = sum(1 for x in st['rows'] if x.get('active'))
    cf, bU, bA = bounds_bits(R, m, B)
    assert st['bitsU'] <= bU, ('U-bits', st['bitsU'], bU)
    assert st['bitsA'] <= bA, ('A-bits', st['bitsA'], bA)
    assert st['lmu_inst'] <= cf + 1e-6, ('inst>cf', st['lmu_inst'], cf)
    return dict(label=label, entry=entry, site=site, m=m, k=len(rows), B=B, R=R, rank=st['rank'], kerdim=len(out),
                rowrec=st['rows'], bitsU=st['bitsU'], bitsA=st['bitsA'], qbits=st['qbits'], passes=st['passes'],
                inst=round(st['lmu_inst'], 3), cf=round(cf, 3), bU=bU, bA=bA, slackU=bU - st['bitsU'], slackA=bA - st['bitsA'],
                rows_in=[list(r) for r in rows])


class Recorder:
    def __init__(self, path, label):
        self.fh = open(path, 'w'); self.label = label; self.n = 0

    def wrap(self, mod, entry):
        orig = mod.int_kernel
        rec = self

        def int_kernel(rows, m):
            out = orig(rows, m)
            f1 = sys._getframe(1); f2 = f1.f_back
            site = '%s:%d:%s' % (os.path.basename(f1.f_code.co_filename), f1.f_lineno, f1.f_code.co_name)
            up = '%s:%d:%s' % (os.path.basename(f2.f_code.co_filename), f2.f_lineno, f2.f_code.co_name) if f2 else ''
            d = check_call([list(r) for r in rows], m, out, entry, site, rec.label)
            d['up'] = up
            rec.fh.write(json.dumps(d) + '\n'); rec.n += 1
            return out
        int_kernel.__wrapped_frozen__ = orig
        mod.int_kernel = int_kernel
        return orig

    def close(self):
        self.fh.close()
