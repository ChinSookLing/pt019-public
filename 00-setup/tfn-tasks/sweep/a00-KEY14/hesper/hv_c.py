"""A03 (Hesper) KEY-14 check (c): independent re-derivation of the §3 finite claim.
Own code, no author file used. Time t=k/(7q), k folded to 1..floor(7q/2).
A row with residue c (mod 7q) passes k iff 7*min(kc mod 7q, 7q - kc mod 7q) >= 7q (equality legal).
Single branch: multiple row scaled to 7; every multiset of 5 outer classes (non-multiples of 7 mod 7q,
folded to half, 3q classes) must keep a common passing k.  Two branch: rows 7 and 7y (y=1..q//2),
every multiset of 4 outer classes.  Exhaustive by level-wise closure of distinct bitsets
(a multiset of j classes leads to AND of j pass-sets; a zero AND at any level = counterexample)."""
import sys, time
def passset(c, q):
    M = 7*q; b = 0
    for k in range(1, M//2+1):
        r = (k*c) % M
        if 7*min(r, M-r) >= M: b |= 1 << k
    return b
def outer(q):
    M = 7*q
    return sorted({min(c, M-c) for c in range(1, M) if c % 7})
def closure(start, P, levels):
    level = {start}; sizes = []
    if start == 0: return False, sizes, None
    for L in range(levels):
        nxt = set()
        for B in level:
            for p in P:
                x = B & p
                if x == 0: return False, sizes, (L+1)
                nxt.add(x)
        level = nxt; sizes.append(len(level))
    minbits = min(bin(B).count('1') for B in level)
    return True, sizes, minbits
mode = sys.argv[1]
qs = [int(x) for x in sys.argv[2:]]
for q in qs:
    t0 = time.time(); O = outer(q); assert len(O) == 3*q
    P = [passset(c, q) for c in O]
    if mode == 'one':
        ok, sizes, mb = closure(passset(7, q), P, 5)
        print('single q=%d classes=%d  all 5-multisets common pass: %s  distinct-bitset sizes %s  min common bits %s  %.1fs' % (q, len(O), ok, sizes, mb, time.time()-t0), flush=True)
    else:
        allok = True; worst = None
        for y in range(1, q//2+1):
            ok, sizes, mb = closure(passset(7, q) & passset(7*y, q), P, 4)
            allok &= ok
            if not ok: print('  FAIL q=%d y=%d level %s' % (q, y, mb))
            elif worst is None or mb < worst: worst = mb
        print('two q=%d classes=%d y=1..%d all 4-multisets common pass: %s  min common bits %s  %.1fs' % (q, len(O), q//2, allok, worst, time.time()-t0), flush=True)
