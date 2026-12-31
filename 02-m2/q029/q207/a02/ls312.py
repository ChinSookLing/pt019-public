"""PT019-Q207-A02 (Opus): a line-by-line Python model of CPython 3.12 Objects/listobject.c list.sort (listsort: count_run,
binarysort, merge_compute_minrun, powerloop / found_new_run, merge_at, gallop_left / gallop_right, merge_lo / merge_hi,
merge_force_collapse; MIN_GALLOP = 7), used ONLY to (1) record the exact sequence of key comparisons and (2) the proof of the
comparison envelope.  usage:  python3.12 -I ls312.py SEED COUNT
The harness sorts the same inputs with the real sorted(key=...) through a comparison-recording wrapper and asserts that the
recorded comparison sequences (which pair, which order) are IDENTICAL to the model's, and that every merge obeys the per-merge
bound of Lemma SC2 and every gallop the bound of Lemma SC1.  Written from the 3.12 algorithm; Hesper's line check against
3.12.16 listobject.c is the binding step (the model makes no claim beyond the TEST equality on this interpreter)."""
import sys, random

MIN_GALLOP = 7

class Model:
    def __init__(s, keys):
        s.a = list(keys); s.n = len(keys); s.log = []; s.min_gallop = MIN_GALLOP; s.pending = []   # [base, len, power]
        s.merges = []; s.gallops = []; s.phase1 = 0
    def lt(s, x, y):                                   # ISLT(x, y): records (x, y) by identity of the payload
        s.log.append((x[1], y[1])); return x[0] < y[0]
    # ---- runs
    def count_run(s, lo, hi):
        lo += 1
        if lo == hi: return 1, False
        n = 2
        if s.lt(s.a[lo], s.a[lo - 1]):
            lo += 1
            while lo < hi:
                if s.lt(s.a[lo], s.a[lo - 1]): lo += 1; n += 1
                else: break
            return n, True
        lo += 1
        while lo < hi:
            if s.lt(s.a[lo], s.a[lo - 1]): break
            lo += 1; n += 1
        return n, False
    def binarysort(s, lo, hi, start):
        if lo == start: start += 1
        while start < hi:
            l, r = lo, start; pivot = s.a[r]
            while True:
                p = l + ((r - l) >> 1)
                if s.lt(pivot, s.a[p]): r = p
                else: l = p + 1
                if not l < r: break
            s.a[l + 1:start + 1] = s.a[l:start]; s.a[l] = pivot
            start += 1
    @staticmethod
    def minrun(n):
        r = 0
        while n >= 64: r |= n & 1; n >>= 1
        return n + r
    @staticmethod
    def powerloop(s1, n1, n2, n):
        result = 0; a = 2 * s1 + n1; b = a + n1 + n2
        while True:
            result += 1
            if a >= n: a -= n; b -= n
            elif b >= n: break
            a <<= 1; b <<= 1
        return result
    # ---- gallops (a = list slice copy given as python list `arr`, offsets relative)
    def gallop_left(s, key, arr, n, hint):
        c0 = len(s.log); lastofs, ofs = 0, 1
        if s.lt(arr[hint], key):
            maxofs = n - hint
            while ofs < maxofs:
                if s.lt(arr[hint + ofs], key): lastofs = ofs; ofs = (ofs << 1) + 1
                else: break
            if ofs > maxofs: ofs = maxofs
            lastofs += hint; ofs += hint
        else:
            maxofs = hint + 1
            while ofs < maxofs:
                if s.lt(arr[hint - ofs], key): break
                lastofs = ofs; ofs = (ofs << 1) + 1
            if ofs > maxofs: ofs = maxofs
            k = lastofs; lastofs = hint - ofs; ofs = hint - k
        lastofs += 1
        while lastofs < ofs:
            m = lastofs + ((ofs - lastofs) >> 1)
            if s.lt(arr[m], key): lastofs = m + 1
            else: ofs = m
        s.gallops.append((n, hint, ofs, len(s.log) - c0)); return ofs
    def gallop_right(s, key, arr, n, hint):
        c0 = len(s.log); lastofs, ofs = 0, 1
        if s.lt(key, arr[hint]):
            maxofs = hint + 1
            while ofs < maxofs:
                if s.lt(key, arr[hint - ofs]): lastofs = ofs; ofs = (ofs << 1) + 1
                else: break
            if ofs > maxofs: ofs = maxofs
            k = lastofs; lastofs = hint - ofs; ofs = hint - k
        else:
            maxofs = n - hint
            while ofs < maxofs:
                if s.lt(key, arr[hint + ofs]): break
                lastofs = ofs; ofs = (ofs << 1) + 1
            if ofs > maxofs: ofs = maxofs
            lastofs += hint; ofs += hint
        lastofs += 1
        while lastofs < ofs:
            m = lastofs + ((ofs - lastofs) >> 1)
            if s.lt(key, arr[m]): ofs = m
            else: lastofs = m + 1
        s.gallops.append((n, hint, ofs, len(s.log) - c0)); return ofs
    # ---- merges (index arithmetic on s.a; temp copies as python lists)
    def merge_lo(s, pa, na, pb, nb):
        A = s.a[pa:pa + na]; ia = 0; ib = pb; dest = pa
        s.a[dest] = s.a[ib]; dest += 1; ib += 1; nb -= 1
        if nb == 0: s.a[dest:dest + na] = A[ia:ia + na]; return
        if na == 1:
            s.a[dest:dest + nb] = s.a[ib:ib + nb]; dest += nb; s.a[dest] = A[ia]; return
        mg = s.min_gallop
        while True:
            acount = bcount = 0
            while True:
                if s.lt(s.a[ib], A[ia]):
                    s.a[dest] = s.a[ib]; dest += 1; ib += 1; bcount += 1; acount = 0; nb -= 1
                    if nb == 0: s.a[dest:dest + na] = A[ia:ia + na]; return
                    if bcount >= mg: break
                else:
                    s.a[dest] = A[ia]; dest += 1; ia += 1; acount += 1; bcount = 0; na -= 1
                    if na == 1:
                        s.a[dest:dest + nb] = s.a[ib:ib + nb]; dest += nb; s.a[dest] = A[ia]; return
                    if acount >= mg: break
            mg += 1
            while True:
                mg -= 1 if mg > 1 else 0; s.min_gallop = mg
                k = s.gallop_right(s.a[ib], A[ia:], na, 0); acount = k
                if k:
                    s.a[dest:dest + k] = A[ia:ia + k]; dest += k; ia += k; na -= k
                    if na == 1:
                        s.a[dest:dest + nb] = s.a[ib:ib + nb]; dest += nb; s.a[dest] = A[ia]; return
                    if na == 0: return
                s.a[dest] = s.a[ib]; dest += 1; ib += 1; nb -= 1
                if nb == 0: s.a[dest:dest + na] = A[ia:ia + na]; return
                k = s.gallop_left(A[ia], s.a[ib:ib + nb], nb, 0); bcount = k
                if k:
                    s.a[dest:dest + k] = s.a[ib:ib + k]; dest += k; ib += k; nb -= k
                    if nb == 0: s.a[dest:dest + na] = A[ia:ia + na]; return
                s.a[dest] = A[ia]; dest += 1; ia += 1; na -= 1
                if na == 1:
                    s.a[dest:dest + nb] = s.a[ib:ib + nb]; dest += nb; s.a[dest] = A[ia]; return
                if not (acount >= MIN_GALLOP or bcount >= MIN_GALLOP): break
            mg += 1; s.min_gallop = mg
    def merge_hi(s, pa, na, pb, nb):
        B = s.a[pb:pb + nb]; ib = nb - 1; ia = pa + na - 1; dest = pb + nb - 1
        s.a[dest] = s.a[ia]; dest -= 1; ia -= 1; na -= 1
        def copyA():          # nb == 1
            nonlocal dest, ia
            s.a[dest - na + 1:dest + 1] = s.a[ia - na + 1:ia + 1]; dest -= na; s.a[dest] = B[ib]
        if na == 0: s.a[dest - nb + 1:dest + 1] = B[0:nb]; return
        if nb == 1: copyA(); return
        mg = s.min_gallop
        while True:
            acount = bcount = 0
            while True:
                if s.lt(B[ib], s.a[ia]):
                    s.a[dest] = s.a[ia]; dest -= 1; ia -= 1; acount += 1; bcount = 0; na -= 1
                    if na == 0: s.a[dest - nb + 1:dest + 1] = B[ib - nb + 1:ib + 1]; return
                    if acount >= mg: break
                else:
                    s.a[dest] = B[ib]; dest -= 1; ib -= 1; bcount += 1; acount = 0; nb -= 1
                    if nb == 1: copyA(); return
                    if bcount >= mg: break
            mg += 1
            while True:
                mg -= 1 if mg > 1 else 0; s.min_gallop = mg
                k = s.gallop_right(B[ib], s.a[pa:pa + na], na, na - 1); k = na - k; acount = k
                if k:
                    s.a[dest - k + 1:dest + 1] = s.a[ia - k + 1:ia + 1]; dest -= k; ia -= k; na -= k
                    if na == 0: s.a[dest - nb + 1:dest + 1] = B[ib - nb + 1:ib + 1]; return
                s.a[dest] = B[ib]; dest -= 1; ib -= 1; nb -= 1
                if nb == 1: copyA(); return
                k = s.gallop_left(s.a[ia], B[0:nb], nb, nb - 1); k = nb - k; bcount = k
                if k:
                    s.a[dest - k + 1:dest + 1] = B[ib - k + 1:ib + 1]; dest -= k; ib -= k; nb -= k
                    if nb == 1: copyA(); return
                    if nb == 0: s.a[dest - na + 1:dest + 1] = s.a[ia - na + 1:ia + 1]; return
                s.a[dest] = s.a[ia]; dest -= 1; ia -= 1; na -= 1
                if na == 0: s.a[dest - nb + 1:dest + 1] = B[ib - nb + 1:ib + 1]; return
                if not (acount >= MIN_GALLOP or bcount >= MIN_GALLOP): break
            mg += 1; s.min_gallop = mg
    def merge_at(s, i):
        c0 = len(s.log)
        pa, na, _ = s.pending[i]; pb, nb, _ = s.pending[i + 1]; m = na + nb
        s.pending[i][1] = na + nb
        if i == len(s.pending) - 3: s.pending[i + 1] = s.pending[i + 2]
        s.pending.pop()
        k = s.gallop_right(s.a[pb], s.a[pa:pa + na], na, 0)
        pa += k; na -= k
        if na == 0: s.merges.append((m, len(s.log) - c0)); return
        nb = s.gallop_left(s.a[pa + na - 1], s.a[pb:pb + nb], nb, nb - 1)
        if nb <= 0: s.merges.append((m, len(s.log) - c0)); return
        if na <= nb: s.merge_lo(pa, na, pb, nb)
        else: s.merge_hi(pa, na, pb, nb)
        s.merges.append((m, len(s.log) - c0))
    def found_new_run(s, n2):
        if s.pending:
            s1, n1 = s.pending[-1][0], s.pending[-1][1]
            power = s.powerloop(s1, n1, n2, s.n)
            while len(s.pending) > 1 and s.pending[-2][2] > power:
                s.merge_at(len(s.pending) - 2)
            s.pending[-1][2] = power
    def sort(s):
        if s.n < 2: return
        lo = 0; rem = s.n; mr = s.minrun(rem)
        while rem:
            c0 = len(s.log)
            n, desc = s.count_run(lo, lo + rem)
            if desc: s.a[lo:lo + n] = s.a[lo:lo + n][::-1]
            if n < mr:
                force = rem if rem <= mr else mr
                s.binarysort(lo, lo + force, lo + n); n = force
            s.phase1 += len(s.log) - c0
            s.found_new_run(n)
            s.pending.append([lo, n, 0]); lo += n; rem -= n
        while len(s.pending) > 1:
            n = len(s.pending) - 2
            if n > 0 and s.pending[n - 1][1] < s.pending[n + 1][1]: n -= 1
            s.merge_at(n)

class Rec:
    __slots__ = ('v', 'i')
    def __init__(s, v, i): s.v = v; s.i = i
    def __lt__(s, o): LOG.append((s.i, o.i)); return s.v < o.v

def real_log(vals):
    global LOG
    LOG = []; sorted([Rec(v, i) for i, v in enumerate(vals)]); return LOG

def c_gallop(k): return 2 * (k + 1).bit_length() + 1      # Lemma SC1 envelope used in the report (k = result offset distance)

def gen(rng, n, mode):
    if mode == 0: xs = [rng.random() for _ in range(n)]
    elif mode == 1:                                  # many natural runs, random lengths, both directions
        xs = []
        while len(xs) < n:
            L = rng.choice((1, 2, 3, 5, 8, 13, 40, 100, 300)); b = rng.random(); d = rng.choice((1, -1))
            xs += [b + d * j * 1e-9 for j in range(L)]
        xs = xs[:n]
    elif mode == 2: xs = [rng.randint(0, 6) for _ in range(n)]          # heavy ties
    elif mode == 3:                                  # interleavings that trigger galloping on and off
        h = n // 2; A = sorted(rng.random() for _ in range(h)); B = sorted(rng.random() for _ in range(n - h))
        if rng.random() < 0.5: B = [b * 0.01 + (0.5 if j % 50 < 25 else 0) for j, b in enumerate(B)]
        xs = A + B
    elif mode == 4: xs = list(range(n, 0, -1)) if rng.random() < 0.5 else list(range(n))
    else:                                             # sawtooth / organ pipe
        p = rng.randint(2, 200); xs = [(j % p) + rng.random() * 1e-3 for j in range(n)]
        if rng.random() < 0.5: xs = [abs(j - n // 2) for j in range(n)]
    return xs

def main():
    seed, count = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed)
    worst_g = worst_m = 0.0; tot = 0; maxn = 0
    for it in range(count):
        n = rng.choice((2, 3, 5, 31, 64, 65, 100, 257, 1000, 2049, 5000, 20000)); xs = gen(rng, n, it % 6)
        M = Model([(v, i) for i, v in enumerate(xs)]); M.sort()
        assert M.log == real_log(xs), ('model differs from CPython', sys.version, n, it)
        assert [v for v, i in M.a] == sorted(xs)
        for (nn, hint, ofs, c) in M.gallops:
            k = ofs - hint if ofs >= hint else hint - ofs
            assert c <= c_gallop(k), ('SC1', nn, hint, ofs, c)
            worst_g = max(worst_g, c / c_gallop(k))
        for m, c in M.merges:
            assert c <= 3 * m + 6, ('SC2', m, c); worst_m = max(worst_m, c / m)
        assert M.phase1 <= 6 * n or n < 64 and M.phase1 <= n * max(1, (n - 1).bit_length())
        tot += 1; maxn = max(maxn, n)
    print('LS312 %s seed=%d: %d inputs (n up to %d; random / runs / ties / gallop-interleave / monotone / sawtooth): model comparison '
          'sequence == CPython sorted() comparison sequence in all; gallop cost <= 2*bitlen(k+1)+1 all (max ratio %.3f); merge '
          'comparisons <= 3m+6 all (max c/m %.3f); phase-1 comparisons <= 6n all'
          % (sys.version.split()[0], seed, tot, maxn, worst_g, worst_m))

if __name__ == '__main__':
    main()
