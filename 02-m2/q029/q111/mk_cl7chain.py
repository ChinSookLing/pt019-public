# PT019-Q111 (Hesper): builds the CL7 real-A49/C45 chain from the frozen Q058 sources (read-only) by exact text replacements.
#   cl7chain/g2cl7.py     <- g2.py     9be409f3...  (W6 L36: umn.lrc_time(S2, 6) -> cl7bind.a49_w6 = CL7.a49_select, v2)
#   cl7chain/threefcl7.py <- threef.py 71737f81...  (certify L27: umn.lrc_time(v, 6) -> cl7bind.w6_time = W6 adapter + CL7.a49_select)
#   cl7chain/d4cl7.py     <- d4.py     38de71e0...  (witness L22-26 D-scan -> cl7bind.c45_fallback = CL7.c45_read; pair phase kept)
# Every other line unchanged; imports re-pointed (g2cl7 -> threefcl7, d4cl7; threefcl7 -> d4cl7). Frozen files never written.
import hashlib, os, difflib
FROZ = '/workspace/work/pt019/q029/q099/frozen/q058'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cl7chain')
PIN = {'g2.py': '9be409f3a91ccbb2574ce6dfc8b89f3b055405f9f852fd89c400518e2083bc80',
       'threef.py': '71737f817b20de2854823f33b455f033c3a75c2b152b8e4d8fb57b102a48eb04',
       'd4.py': '38de71e04362583a5ea08d66bfdbeb979b8989af47e557d516c7f3262505023e'}
PATHLINE = "sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
PATHNEW = ("sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))\n"
           "sys.path.insert(1, '/workspace/work/pt019/q029/q099/frozen/q058')   # Q111: frozen Q058 modules (read-only)\n")
EDITS = {
 'g2.py': ('g2cl7.py', [
   ('"""PT019-Q058 (Opus, A02): G2', '"""PT019-Q111 (Hesper) g2cl7.py = Q058 g2.py (9be409f3...) with the W6 centre on the REAL CL7.a49_select\n'
    '(cl7load v3.1, A49 package = Q109 poly45-v2 zip a67b381d..., poly45 a9ce1a4c...; see cl7bind.py); rank 2 via threefcl7 (W6 adapter\n'
    '+ CL7.a49_select) and d4cl7 (pair phase, then CL7.c45_read). TEST harness.  --- Q058 docstring follows ---\nPT019-Q058 (Opus, A02): G2'),
   (PATHLINE, PATHNEW),
   ('import g7, umn, d4, threef\n', 'import g7, umn, cl7bind as CLB\nimport d4cl7 as d4, threefcl7 as threef   # Q111: rebound copies\n'),
   ('    a, D = umn.lrc_time(S2, 6)                       # stand-in for A49-T01 on the five values S2\n',
    '    _s = CLB.a49_w6(S2, \'w6\'); a, D = _s.time.numerator, _s.time.denominator   # Q111: real CL7.a49_select (A49-T01, poly45 v2)\n'),
 ]),
 'threef.py': ('threefcl7.py', [
   ('"""PT019-Q043 (Opus):', '"""PT019-Q111 (Hesper) threefcl7.py = Q058 threef.py (71737f81...) with the rank-2 UMN centre on the REAL CL7.a49_select\n'
    'through the W6 adapter (cl7bind.w6_time: |v|, dedupe, /gcd, pad, sort; t = t\'/g; out of domain -> A49Domain, fail closed);\n'
    'd4 -> d4cl7 (C45 fallback). TEST harness.  --- original docstring follows ---\nPT019-Q043 (Opus):'),
   (PATHLINE, PATHNEW),
   ('import g7, umn, d4\n', 'import g7, umn, cl7bind as CLB\nimport d4cl7 as d4   # Q111: rebound copy\n'),
   ('    w, v = umn.construct(A); c, D = umn.lrc_time(v, 6); t = F(c, D); th = (t * w[0], t * w[1])\n',
    '    w, v = umn.construct(A); t = CLB.w6_time(v, \'certify\'); th = (t * w[0], t * w[1])   # Q111: W6 adapter + real CL7.a49_select\n'),
 ]),
 'd4.py': ('d4cl7.py', [
   ('"""4d on-demand finite', '"""PT019-Q111 (Hesper) d4cl7.py = Q058 d4.py (38de71e0...) with the witness D-scan (L22-26) replaced by the REAL\n'
    'CL7.c45_read (cl7bind.c45_fallback); the pair phase (L16-21) is kept unchanged. TEST harness.  --- original docstring follows ---\n4d on-demand finite'),
   (PATHLINE, PATHNEW),
   ('import umn\n', 'import umn, cl7bind as CLB\n'),
   ('''                if ok(u, a, D): return a, D
    D = 1
    while True:
        D += 1
        for a in range(1, D):
            if ok(u, a, D): return a, D
''', '''                if ok(u, a, D): return a, D
    return CLB.c45_fallback(u)                       # Q111: real CL7.c45_read replaces the unbounded D-scan stand-in
'''),
 ]),
}
diffs = []
for src, (dst, reps) in EDITS.items():
    b = open(os.path.join(FROZ, src), 'rb').read(); assert hashlib.sha256(b).hexdigest() == PIN[src], src
    s = b.decode()
    for old, new in reps:
        assert s.count(old) == 1, (src, old[:50], s.count(old)); s = s.replace(old, new)
    open(os.path.join(OUT, dst), 'w').write(s)
    diffs += difflib.unified_diff(b.decode().splitlines(True), s.splitlines(True), 'frozen/q058/' + src, 'cl7chain/' + dst)
    print(hashlib.sha256(s.encode()).hexdigest(), dst)
open(os.path.join(os.path.dirname(OUT), 'cl7chain_q111.diff'), 'w').write(''.join(diffs))
