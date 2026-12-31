"""A03 (Hesper) KEY-14 check (c), numpy version of hv_c.py (same rule, own code, no author file):
level-wise closure of distinct pass-bitsets (3 x uint64 per bitset, k = 1..floor(7q/2) <= 150),
last level checked in chunks without storing.  Exhaustive over all multisets of outer classes."""
import sys, time
import numpy as np
def passbits(c, q):
    M = 7*q; b = 0
    for k in range(1, M//2+1):
        r = (k*c) % M
        if 7*min(r, M-r) >= M: b |= 1 << k
    return b
def toarr(b): return np.array([(b >> (64*i)) & (2**64-1) for i in range(3)], dtype=np.uint64)
def popc(A):
    return np.bitwise_count(A).sum(axis=1).astype(np.int64)
def expand(lev, P):
    """next level = distinct nonzero (B & p); returns None if some AND is zero. Chunked to bound memory."""
    CH = max(1, 1_500_000 // P.shape[0]); acc = None; buf = []; bufrows = 0
    for i in range(0, lev.shape[0], CH):
        x = (lev[i:i+CH, None, :] & P[None, :, :]).reshape(-1, 3)
        if (~x.any(axis=1)).any(): return None
        buf.append(np.unique(x, axis=0)); bufrows += buf[-1].shape[0]
        if bufrows > 6_000_000:
            acc = np.unique(np.concatenate(([acc] if acc is not None else []) + buf), axis=0); buf = []; bufrows = 0
    return np.unique(np.concatenate(([acc] if acc is not None else []) + buf), axis=0)
def closure(start, P, levels):
    lev = start[None, :]; sizes = []
    if not start.any(): return False, sizes, 0
    for L in range(levels - 1):
        lev = expand(lev, P)
        if lev is None: return False, sizes, L+1
        sizes.append(lev.shape[0])
    minb = 10**9; CH = max(1, 1_500_000 // P.shape[0])
    for i in range(0, lev.shape[0], CH):
        x = (lev[i:i+CH, None, :] & P[None, :, :]).reshape(-1, 3)
        if (~x.any(axis=1)).any(): return False, sizes, levels
        minb = min(minb, int(popc(x).min()))
    return True, sizes, minb
mode = sys.argv[1]
for q in map(int, sys.argv[2:]):
    t0 = time.time(); M = 7*q
    O = sorted({min(c, M-c) for c in range(1, M) if c % 7}); assert len(O) == 3*q
    P = np.stack([toarr(passbits(c, q)) for c in O])
    if mode == 'one':
        ok, sizes, mb = closure(toarr(passbits(7, q)), P, 5)
        print('single q=%d classes=%d positions k=1..%d: every 5-multiset of outer classes keeps a common k: %s  distinct sizes %s  min common bits %s  %.1fs' % (q, len(O), M//2, ok, sizes, mb, time.time()-t0), flush=True)
    else:
        allok = True; worst = 10**9; fails = []
        for y in range(1, q//2+1):
            ok, sizes, mb = closure(toarr(passbits(7, q) & passbits(7*y, q)), P, 4)
            if ok: worst = min(worst, mb)
            else: allok = False; fails.append((y, mb))
        print('two q=%d classes=%d y=1..%d: every 4-multiset keeps a common k: %s  fails %s  min common bits %s  %.1fs' % (q, len(O), q//2, allok, fails, worst, time.time()-t0), flush=True)
