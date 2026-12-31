"""PT019-Q161 intenv161.py -- pure-integer replacement of the Q141 ik141.py Decimal guard (cf_up / bounds_bits), TEST.
Original condition (O) (Q141 docstring, Q139-A00 closed form, exact reals):
   bitsU <= floor(CF) + 1   and   bitsA <= floor(l + CF) + 1,
   CF = d (c^R - 1)/(c - 1) = d * sum_{i<R} c^i (R >= 1; CF = 0 if R = 0),  c = 2 + lam,  d = (1 + lam)(1 + l),
   lam = log2 3,  l = log2 N,  N = m (2^B - 1)       [log2 6 = 1 + lam; d = log2 6 + (1 + lam) l]
Integer enclosure: for integer X >= 2 and q >= 1, k = bitlen(X^q) - 1 gives 2^k <= X^q < 2^(k+1), so k/q <= log2 X < (k+1)/q,
with k/q = log2 X only when X is a power of 2 (then exact).  CF and l + CF are increasing in lam and l (all terms >= 0), so with
lo = (k3, kN) and hi = (k3 + 1, kN + 1 [or kN if N is a power of 2]):  CF(lo) <= CF < CF(hi) (strict where an endpoint is open).
Everything is evaluated over the common denominator q^(R+1) with Python int only (no Decimal, no float, no Fraction):
   q^(R+1) CF(a, b) = (q + a)(q + b) * sum_{i<R} (2q + a)^i q^(R-1-i).
If floor(CF(lo)) == floor(CF(hi)) [hi side: largest integer < CF(hi) when CF(hi) is open], then floor(CF) is that integer exactly;
same for l + CF.  Refine q = 2^12 -> 2^16 -> 2^20 (at most two refinements); unresolved -> OPEN for that record.
Integer check:  bitsU <= bU* := floor(CF) + 1  and  bitsA <= bA* := floor(l + CF) + 1   <=>  (O)   (exact integers).
usage: python3 -I -B intenv161.py FILE.ik.jsonl.gz ..."""
import sys, gzip, json, collections
QS = (1 << 12, 1 << 16, 1 << 20)
_cache = {}
def enc_log2(X, q):
    """(k, exact): k = floor(q log2 X); exact iff X is a power of two (then log2 X = k/q)"""
    key = (X, q)
    if key not in _cache:
        if X & (X - 1) == 0: _cache[key] = ((X.bit_length() - 1) * q, True)
        else: _cache[key] = ((X ** q).bit_length() - 1, False)
    return _cache[key]
def num_cf(a, b, q, R):
    """q^(R+1) * CF for lam = a/q, l = b/q (integer)"""
    if R == 0: return 0
    return (q + a) * (q + b) * sum((2 * q + a) ** i * q ** (R - 1 - i) for i in range(R))
def floors(m, B, R):
    N = m * (2 ** B - 1)
    for q in QS:
        k3, _ = enc_log2(3, q); kN, exN = enc_log2(N, q)
        aL, aH = k3, k3 + 1; bL, bH = kN, kN + (0 if exN else 1)
        den = q ** (R + 1)
        cl, ch = num_cf(aL, bL, q, R), num_cf(aH, bH, q, R)         # CF in [cl/den, ch/den), ch side open unless R == 0
        fl_lo = cl // den; fl_hi = (ch - 1) // den if R else ch // den   # largest integer floor compatible with CF < ch/den
        # l + CF: l in [bL/q, bH/q) (closed if exact): scale l by q^R
        ll, lh = bL * q ** R + cl, bH * q ** R + ch
        open_hi = (R > 0) or (not exN)
        gl_lo = ll // den; gl_hi = (lh - 1) // den if open_hi else lh // den
        if fl_lo == fl_hi and gl_lo == gl_hi: return fl_lo + 1, gl_lo + 1, q
    return None, None, None
C = collections.Counter(); keyset = {}
for fn in sys.argv[1:]:
    for line in gzip.open(fn, 'rt'):
        r = json.loads(line); C['records'] += 1
        k = (r['m'], r['B'], r['R'])
        if k not in keyset: keyset[k] = floors(*k)
        bU, bA, q = keyset[k]
        dec = (r['bitsU'] <= r['bU']) and (r['bitsA'] <= r['bA'])
        if bU is None: C['OPEN_unresolved'] += 1; continue
        itg = (r['bitsU'] <= bU) and (r['bitsA'] <= bA)
        C['int_pass'] += itg; C['dec_pass'] += dec; C['agree'] += (itg == dec)
        C['bU_eq'] += (bU == r['bU']); C['bA_eq'] += (bA == r['bA'])
        C['q=%d' % q] += 1
        C['minslackU'] = min(C.get('minslackU', 10 ** 9), bU - r['bitsU']); C['minslackA'] = min(C.get('minslackA', 10 ** 9), bA - r['bitsA'])
print(json.dumps(dict(C), sort_keys=True))
print('distinct (m,B,R) keys %d: %s' % (len(keyset), ' '.join('%s->bU*%s,bA*%s' % (k, v[0], v[1]) for k, v in sorted(keyset.items()))))
