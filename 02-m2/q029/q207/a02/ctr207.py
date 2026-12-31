"""PT019-Q207-A02 (Opus) item 3: container runtime sites 373 / 376 (plane7.py:60 / :62, constant index -1) and 389
(plane7.py:144, list(u) != uu).   usage: python3 -I ctr207.py PLANE7_DIR SEED
  D  bytecode of the running interpreter: on lines 60 / 62 the -1 is LOAD_CONST -1 feeding BINARY_SUBSCR (no UNARY_NEGATIVE,
     no arithmetic op on the line other than the comparisons); line 144 is LOAD_GLOBAL list, CALL, COMPARE_OP !=;
  C  counts on random inputs, through an exec'd copy of plane7.clip whose only change is `ded = []` -> `ded = _CL()` (a list
     subclass counting subscripts); output asserted equal to the frozen clip: per clip, L60 subscripts = |out| - 1 (0 if out
     is empty), L62 subscripts ded[-1] = ded[0] = [len >= 2] + pops <= 2;
  E  list(u) != uu: integer equality comparisons = (index of first difference) + 1, at most 6; 0 if the lengths differ."""
import sys, random, dis, inspect
from fractions import Fraction as F
sys.path.insert(0, sys.argv[1])
import plane7 as P

def lines_ops(fn, lines):
    out = {}
    for ins in dis.get_instructions(fn):
        if ins.positions and ins.positions.lineno in lines: out.setdefault(ins.positions.lineno, []).append((ins.opname, ins.argrepr))
    return out

def check_bytecode():
    ops = lines_ops(P.clip, (60, 62)); ops.update(lines_ops(P.r7_read, (144,)))
    for ln in (60, 62):
        names = [o for o, a in ops[ln]]
        assert 'UNARY_NEGATIVE' not in names and not any(o.startswith('BINARY_OP') for o in names)
        idx = [i for i, (o, a) in enumerate(ops[ln]) if o == 'LOAD_CONST' and a == '-1']
        assert idx and all(ops[ln][i + 1][0] == 'BINARY_SUBSCR' for i in idx)
    names144 = [o for o, a in ops[144]]
    assert 'CALL' in names144 and any(a == '!=' or a == 'bool(!=)' for o, a in ops[144] if o == 'COMPARE_OP')
    assert not any(o.startswith('BINARY_') for o in names144)
    return {ln: sum(1 for o, a in ops[ln] if o == 'BINARY_SUBSCR') for ln in (60, 62)}

class _CL(list):
    __slots__ = ()
    def __getitem__(s, i):
        CNT[i] = CNT.get(i, 0) + 1; return list.__getitem__(s, i)
CNT = {}
class _OUT(list):
    __slots__ = ()
    def __init__(s, *a): list.__init__(s, *a); OUTS.append(s)
OUTS = []

src = inspect.getsource(P.clip)
assert src.count('ded = []') == 1 and src.count('out = []') == 1
ns = dict(P.__dict__); ns['_CL'] = _CL; ns['_OUT'] = _OUT
exec(compile(src.replace('ded = []', 'ded = _CL()').replace('out = []', 'out = _OUT()'), 'clip_counted', 'exec'), ns)
clip_c = ns['clip']

def hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 2: return pts
    cr = lambda o, a, b: (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

def rand_poly(rng):
    D = rng.choice((1, 2, 3, 7, 12))
    if rng.random() < 0.5:                                              # arbitrary point lists (exact count identity only)
        n = rng.randint(1, 15); return [(F(rng.randint(-6, 6), D), F(rng.randint(-6, 6), D)) for _ in range(n)], False
    while True:
        h = hull([(F(rng.randint(-40, 40), D), F(rng.randint(-40, 40), D)) for _ in range(rng.randint(3, 40))])
        if 1 <= len(h) <= 15: return h, True

class CI(int):
    __slots__ = ()
    def __eq__(s, o): EQ[0] += 1; return int.__eq__(s, o)
    __hash__ = int.__hash__
EQ = [0]

def main():
    rng = random.Random(int(sys.argv[2]))
    sub = check_bytecode()
    clips = 0; m60 = m62 = m60c = 0
    for _ in range(20000):
        poly, convex = rand_poly(rng); A, B, C = rng.randint(-3, 3), rng.randint(-3, 3), F(rng.randint(-9, 9), rng.choice((1, 2, 5)))
        CNT.clear(); OUTS.clear(); got = clip_c(poly, A, B, C); want = P.clip(poly, A, B, C)
        assert list(got) == want
        n62 = CNT.get(0, 0); n60 = CNT.get(-1, 0) - n62; lo = len(OUTS[0]) if OUTS else 0
        assert n60 == max(lo - 1, 0) and n62 <= 2                  # exact: L60 subscripts = |out| - 1; DUP1: L62 <= 2
        if convex: assert lo <= len(poly) + 1 <= 16 and n60 <= 15; m60c = max(m60c, n60)   # Lemma VC on convex input (chain case)
        m60 = max(m60, n60); m62 = max(m62, n62); clips += 1
    worst = 0
    for _ in range(20000):
        u = [rng.randint(1, 10 ** 6) for _ in range(6)]; uu = list(u); j = rng.randint(0, 6)
        if j < 6: uu[j] += 1
        uc = [CI(v) for v in u]; EQ[0] = 0; res = list(uc) != uu
        assert res == (j < 6) and EQ[0] == (j + 1 if j < 6 else 6); worst = max(worst, EQ[0])
    EQ[0] = 0; assert (list([CI(1)] * 5) != [1] * 6) and EQ[0] == 0                       # length shortcut
    print('CTR207 %s: bytecode lines 60/62: -1 is LOAD_CONST feeding BINARY_SUBSCR, no UNARY_NEGATIVE / BINARY_OP '
          '(BINARY_SUBSCR sites per line %s); line 144: list() CALL + one COMPARE_OP !=, no arithmetic op'
          % (sys.version.split()[0], sub))
    print('  %d random clips (n <= 15; half convex, half arbitrary point lists): counted copy == frozen clip; L60 subscripts '
          '== |out| - 1 exactly in all (max %d on arbitrary lists, max %d <= 15 on convex input); L62 ded[-1] subscripts <= 2 '
          '(max %d)' % (clips, m60, m60c, m62))
    print('  list(u) != uu: integer == comparisons = first-difference index + 1 (max %d <= 6), 0 when lengths differ' % worst)

main()
