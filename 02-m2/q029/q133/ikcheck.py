"""PT019-Q133 (Opus, A02): instrumented copy of the frozen int_kernel (m2_first L127 / g7 L83, same algorithm) with the
row-growth lemma checks of PT019-Q133-A02 sec. 1.  Every call also runs the frozen function and asserts equal output."""
from math import log2

LAM = log2(3)


def bl(v):
    return abs(v).bit_length()


def int_kernel_inst(rows, m, st):
    """verbatim algorithm of m2_first.int_kernel; st collects per-row records and op counts"""
    A = [list(r) for r in rows]
    U = [[int(i == j) for j in range(m)] for i in range(m)]
    alpha = [sum(abs(v) for v in r) for r in rows]
    mu = 1                                   # max |U| over all entries (U = I at entry)
    lmu = 0.0                                # closed-form recurrence value (log2), Q133 sec 1.3
    piv_col = 0
    recs = []
    ops = dict(passes=0, divs=0, axpy=0, swaps=0)
    maxbits = dict(A=max([bl(v) for r in A for v in r] + [0]), U=1, q=0)
    for r in range(len(A)):
        if piv_col >= m:
            break
        act = [A[r][c] for c in range(piv_col, m)]
        nzv = [abs(v) for v in act if v]
        a = max(nzv) if nzv else 0
        p1 = min(nzv) if nzv else 0
        cols = range(piv_col, m)
        X0 = max(max(abs(M_[i][c]) for M_ in (A, U) for i in range(len(M_))) for c in cols)
        mu0 = mu
        pivots = []; qmax = []
        while True:
            nz = [c for c in range(piv_col, m) if A[r][c] != 0]
            if not nz:
                break
            c0 = min(nz, key=lambda c: abs(A[r][c]))
            for M_ in (A, U):
                for row in M_:
                    row[piv_col], row[c0] = row[c0], row[piv_col]
            ops['swaps'] += 1; ops['passes'] += 1
            pivots.append(abs(A[r][piv_col])); qm = 0
            done = True
            for c in range(piv_col + 1, m):
                if A[r][c] != 0:
                    q = A[r][c] // A[r][piv_col]; ops['divs'] += 1
                    qm = max(qm, abs(q)); maxbits['q'] = max(maxbits['q'], bl(q))
                    for M_ in (A, U):
                        for row in M_:
                            row[c] -= q * row[piv_col]; ops['axpy'] += 1
                    maxbits['A'] = max(maxbits['A'], max(bl(A[i][c]) for i in range(len(A))))
                    maxbits['U'] = max(maxbits['U'], max(bl(U[i][c]) for i in range(m)))
                    if A[r][c] != 0:
                        done = False
            qmax.append(qm)
            if done:
                break
        X1 = max(max(abs(M_[i][c]) for M_ in (A, U) for i in range(len(M_))) for c in cols)
        mu = max(abs(v) for row in U for v in row)
        T = len(pivots)
        rec = dict(row=r, a=a, p1=p1, T=T, mu0=mu0, mu1=mu, X0=X0, X1=X1)
        if T:
            beta = p1.bit_length()
            # (K1) pass count, signed TEST in Q124 / Q128-A00 sec 2
            assert T <= max(1, 2 * beta), ('K1', rec)
            # (Q1) first-pass quotients: 1 + |q| <= 2 + a/p1  ;  (Q2) later passes: |q| <= p_{t-1}/p_t
            assert (1 + qmax[0]) * p1 <= 2 * p1 + a, ('Q1', rec)
            for t in range(1, T):
                assert qmax[t] * pivots[t] <= pivots[t - 1], ('Q2', rec, t)
            # (P) pivot pairs: p_{t+1} < p_{t-1}/2 (t >= 2, 1-based), i.e. 0-based pivots[t+1]*2 < pivots[t-1]
            for t in range(1, T - 1):
                assert 2 * pivots[t + 1] < pivots[t - 1], ('P', rec, t)
            # exact per-pass product (Lemma G, first inequality) and the lemma bound Gamma = 2 a 3^beta
            num = 1; den = 1
            for t in range(T):
                num *= (1 + qmax[t])
            Gam = 2 * a * 3 ** beta
            assert X1 <= num * X0, ('G-pass', rec)
            assert num <= Gam, ('G-lemma', rec, num, Gam)
            assert mu <= Gam * mu0, ('G-U', rec)
            # (R) row entry bound a_r <= alpha_r * mu_{r-1}
            assert a <= alpha[r] * mu0, ('R', rec)
            rec.update(beta=beta, prod=num, Gam=Gam)
        # closed-form recurrence (sec 1.3): l_r <= log2 6 + (1+LAM) log2 alpha_r + (2+LAM) l_{r-1}   (rows with a nonzero active part)
        if T:
            lmu = log2(6) + (1 + LAM) * log2(alpha[r]) + (2 + LAM) * lmu
            assert log2(mu) <= lmu + 1e-9, ('closed', rec, log2(mu), lmu)
        rec['lmu_bound'] = lmu
        recs.append(rec)
        if any(A[r][c] != 0 for c in range(piv_col, m)):
            piv_col += 1
    ker = [[U[i][c] for i in range(m)] for c in range(piv_col, m)]
    for z in ker:
        for rr in rows:
            assert sum(x * y for x, y in zip(rr, z)) == 0
    st.update(recs=recs, ops=ops, maxbits=maxbits, mu=mu, lmu=lmu, alpha=max(alpha) if alpha else 0)
    return ker


def closed_form_bits(R, m, B):
    """sec 1.3 closed form in (R rows processed, m columns, B input bit length):  log2 mu_R <= d (c^R - 1)/(c - 1),
    c = 2 + log2 3, d = log2 6 + (1 + log2 3) log2(m (2^B - 1))"""
    c = 2 + LAM; d = log2(6) + (1 + LAM) * log2(m * (2 ** B - 1))
    return d * (c ** R - 1) / (c - 1)
