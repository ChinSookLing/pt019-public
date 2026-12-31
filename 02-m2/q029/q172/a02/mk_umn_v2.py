"""PT019-Q172-A02: build umn_v2.py from the frozen umn.py (e1e0daeb...) by asserted text replacements (each must match once).
The frozen file is read only; run twice, the outputs must have the same SHA-256.
usage: python3 -I mk_umn_v2.py FROZEN_UMN_PY OUT_PY"""
import sys, hashlib
FROZEN_SHA = 'e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0'
raw = open(sys.argv[1], 'rb').read(); assert hashlib.sha256(raw).hexdigest() == FROZEN_SHA, 'frozen umn.py changed'
s = raw.decode('utf-8')


def rep(old, new):
    global s
    assert s.count(old) == 1, ('match count', s.count(old), old[:70])
    s = s.replace(old, new)


rep('"""TEST of Theorem UMN (UM(N) <= LRC(N-1)) on random and boxed row sets.',
    '''"""PT019-Q172 (Opus, A02) umn_v2.py = frozen umn.py (e1e0daeb...) with ONE function changed: construct() orders the row
directions by an exact integer key instead of math.atan2 on floats (PT019-Q171-A00 sec 2; Q165-A02 sec 3.6 FP-ORDER).
 (U1) half-plane normal form (unchanged rule, as chain6_v9 L299): a = l if b > 0 or (b == 0 and a > 0) else -l; the
      representative is now a tuple, so ties compare tuple with tuple (frozen: a list row could meet a tuple in a tie).
 (U2) key (0, 0) if b == 0 else (1, F(-a, b)): exact angle order on [0, pi), the same key as chain6_v9 L299; no int -> float
      conversion anywhere on the ordering path (frozen L14: OverflowError for |entry| >= 2^1024, ties/misorder above 2^53).
 (U3) tie rule: rows on one line (multiples of each other) get equal keys and are ordered by the normalised tuple
      (lexicographic); the first of the group is that line's representative.  Any positive multiple is legal (Q172-A02 sec 1.3).
lrc_time, run and the command line are unchanged.
--- frozen umn.py docstring follows ---
TEST of Theorem UMN (UM(N) <= LRC(N-1)) on random and boxed row sets.''')

rep('''        a = l if (l[1] > 0 or (l[1] == 0 and l[0] > 0)) else (-l[0], -l[1])
        reps.append((math.atan2(a[1], a[0]), a))''',
    '''        a = (l[0], l[1]) if (l[1] > 0 or (l[1] == 0 and l[0] > 0)) else (-l[0], -l[1])   # Q172 (U1): tuple normal form
        reps.append(((0, F(0)) if a[1] == 0 else (1, F(-a[0], a[1])), a))   # Q172 (U2): exact key; was math.atan2(a[1], a[0])''')

rep('''    # distinct lines, exact comparison by cross product''',
    '''    # distinct lines, exact comparison by cross product (Q172 U3: equal keys = same line; tuple order picks the representative)''')

open(sys.argv[2], 'w').write(s)
print('umn_v2 written:', sys.argv[2], hashlib.sha256(s.encode('utf-8')).hexdigest())
