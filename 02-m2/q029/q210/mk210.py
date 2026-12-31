"""PT019-Q210 (Hesper, A03) mk210.py: build g2cl7_v4.py from the frozen cl7chain_v4/g2cl7.py (9c0c4d1b...) by asserted text
edits (each must match exactly once).  FP-ORDER-R7 fix: umn_r7 L61 float math.atan2 ordering -> exact half-plane key.
The frozen file is only read; run twice, the output SHA-256 must be identical.  WEB OFF, stdlib only.
usage: python3 -I mk210.py FROZEN_G2CL7_PY OUT_PY"""
import sys, hashlib
FROZEN_SHA = '9c0c4d1b6487846772f5df5936d14fdffd059c5df365e1183c36f42b7a0f58fe'
raw = open(sys.argv[1], 'rb').read(); assert hashlib.sha256(raw).hexdigest() == FROZEN_SHA, 'frozen g2cl7.py changed'
s = raw.decode('utf-8')


def rep(old, new):
    global s
    assert s.count(old) == 1, ('match count', s.count(old), old[:70])
    s = s.replace(old, new)


# (E1) header comment inserted after the frozen docstring (docstring lines 1-15 stay byte-identical)
rep('''modes: chain SEED PER_DIM | stress SEED COUNT | edge SEED FAMILIES | w6 SEED COUNT"""
''', '''modes: chain SEED PER_DIM | stress SEED COUNT | edge SEED FAMILIES | w6 SEED COUNT"""
# PT019-Q210 (Hesper, A03) g2cl7_v4.py = frozen cl7chain_v4/g2cl7.py (9c0c4d1b...) with ONE line changed (umn_r7, frozen L61):
#  (V1) half-plane normal form unchanged: (s a, s b) with s = 1 iff b > 0 or (b == 0 and a > 0)  -> angle in [0, pi).
#  (V2) order key (0, 0) if b == 0 else (1, -(s a)/(s b)) in exact Fractions = the rational cross-product order
#       (n1 before n2 iff cross(n1, n2) > 0 on the half-plane); no float on the ordering path (frozen: atan2 ties for
#       |coords| >~ 2^53, Q209-A00 counterexamples Q = 2^55, 2^60, 2^100 -> AssertionError at L67).
#  (V3) tie rule for the same direction (equal key): row index k (unchanged secondary key).  All other lines byte-identical.
''')
# (E2) the ordering key
rep('''        reps.append((math.atan2(float(s * b), float(s * a)), k, s, (s * a, s * b)))
''', '''        reps.append((((0, F(0)) if b == 0 else (1, F(-s * a) / (s * b))), k, s, (s * a, s * b)))   # Q210 (V2): exact key; was math.atan2(float(s * b), float(s * a))
''')
open(sys.argv[2], 'w').write(s)
print('g2cl7_v4 written:', sys.argv[2], hashlib.sha256(s.encode('utf-8')).hexdigest())
