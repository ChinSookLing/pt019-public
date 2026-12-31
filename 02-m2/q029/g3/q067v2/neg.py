"""PT019-Q067 loader negative cases v2 (Hesper A03-v2). ALL RESULTS TEST. One process, cases in order.
N1-N10 as in A03 (18 cases); N11 (v2, Q070 §2): data swapped after the initial check -> the verified bytes are still the
ones parsed (or fail closed before consumption); N12: package code has no file access; N13: v1 contrast (TOCTOU reproduced).
usage: python3 -I -B neg.py"""
import sys, os, io, copy, shutil, zipfile, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import cl7load as L
from fractions import Fraction as F
C45R = L.MANIFEST['c45']['root']; A49R = L.MANIFEST['a49']['root']
res = []


def case(name, fn, expect_gap):
    try:
        out = fn(); ok = not expect_gap; msg = out
    except L.CL7Gap as e:
        ok = expect_gap; msg = 'CL7Gap: %s' % e
    res.append(ok); print('%s %s | %s' % ('PASS' if ok else 'FAIL', name, msg))


def leaked(ns): return sorted(n for n in sys.modules if n.startswith('pt019cl7.%s.' % ns))


# N1 the Q063 T0 hazard, reproduced with the naive import, then the loader in the SAME process
sys.path.insert(0, C45R); import selector as naive; sys.path.pop(0)
PKGNAMES = set(L.MANIFEST['a49']['modules']) | set(L.MANIFEST['c45']['modules']) | {'f5int'}
NAIVE = sorted(n for n in PKGNAMES if n in sys.modules)
print('N1a naive "import selector" with c45/reader first on sys.path -> %s ; select((1,3,4,5,9)) -> %r'
      % (naive.__file__, naive.select((1, 3, 4, 5, 9))))
def n1():
    j = L.CL7(order=('a49', 'c45'), ns='n1'); r = j.a49_select((1, 3, 4, 5, 9))
    assert type(r).__name__ == 'Selection' and r.branch == 'finite' and j.a49 is not naive and sys.modules['selector'] is naive
    assert j.p['c45'].mods['selector'] is not naive        # C45-internal selector is a fresh verified copy, not the pre-imported one
    return 'loader ignores pre-occupied sys.modules["selector"] (%s); A49 select -> %r' % (naive.__file__, r)
case('N1 pre-occupied bare name "selector" (T0-shadow) -> loads correctly', n1, False)

# N2 same-name modules planted in front of sys.path
rogue = '/tmp/q067rogue'; os.makedirs(rogue, exist_ok=True)
for m in ('selector', 'q4', 'lattice', 't7', 'rank3', 'poly45', 'q41_layers', 'f5int'):
    open(os.path.join(rogue, m + '.py'), 'w').write('raise RuntimeError("ROGUE %s")\n' % m)
sys.path.insert(0, rogue)
def n2():
    j = L.CL7(order=('c45', 'a49'), ns='n2', with_f5=True)
    r1 = j.a49_select((14, -67, -87, 112, -70)); r2 = j.c45_read((1, 2, 3, 4, 6, 7)); r3 = j.f5_centre([3, 7, 11, 20])
    assert r1.time == F(73, 84) and r1.branch == 'plane-middle' and r2.time == F(17, 84)   # preprint worked examples (L272-277, §4.3)
    return 'rogue dir first on sys.path ignored; A49 %s %s, C45 %s %s, F5 %s' % (r1.time, r1.branch, r2.time, r2.route, r3[:3])
case('N2 rogue same-name modules on sys.path, order C45->A49 -> loads correctly', n2, False)
sys.path.remove(rogue)

# N3 wrong SHA (entry, internal selector, package zip): must fail before any byte executes
def wrong(pkg, field, key=None, ns='n3'):
    man = copy.deepcopy(L.MANIFEST)
    if key is None: man[pkg][field] = man[pkg][field][:-1] + ('0' if man[pkg][field][-1] != '0' else '1')
    else: h = man[pkg][field][key]; man[pkg][field][key] = h[:-1] + ('0' if h[-1] != '0' else '1')
    def go():
        try: L.Package(pkg, ns, manifest=man)
        finally: assert leaked(ns) == [], ('module executed despite SHA mismatch', leaked(ns))
    return go
case('N3a wrong SHA A49 selector.py', wrong('a49', 'modules', 'selector', 'n3a'), True)
case('N3b wrong SHA A49 internal lattice.py', wrong('a49', 'modules', 'lattice', 'n3b'), True)
case('N3c wrong SHA C45 t7.py', wrong('c45', 'modules', 't7', 'n3c'), True)
case('N3d wrong SHA C45 internal selector.py (98b3f0ff...)', wrong('c45', 'modules', 'selector', 'n3d'), True)
case('N3e wrong SHA C45 data c36_scan.out', wrong('c45', 'data', 'c36_scan.out', 'n3e'), True)
case('N3f wrong package zip SHA (A49 f2a09e12...)', wrong('a49', 'zip_sha', None, 'n3f'), True)
case('N3g wrong package zip SHA (C45 39e22f4e...)', wrong('c45', 'zip_sha', None, 'n3g'), True)

# N4 tampered bytes on disk (copy of the package, one internal module changed by one comment line)
tam = '/tmp/q067tamper/a49'; shutil.rmtree('/tmp/q067tamper', ignore_errors=True); shutil.copytree(A49R, tam)
open(os.path.join(tam, 'lattice.py'), 'a').write('\n# tampered\n')
def n4():
    man = copy.deepcopy(L.MANIFEST); man['a49']['root'] = tam
    try: L.Package('a49', 'n4', manifest=man)
    finally: assert leaked('n4') == []
case('N4 tampered internal lattice.py (copy) -> fail closed, nothing executed', n4, True)

# N5 non-canonical path (symlink to the frozen dir)
lnk = '/tmp/q067link'
if os.path.lexists(lnk): os.remove(lnk)
os.symlink(A49R, lnk)
def n5():
    man = copy.deepcopy(L.MANIFEST); man['a49']['root'] = lnk; L.Package('a49', 'n5', manifest=man)
case('N5 symlinked (non-canonical) root -> fail closed', n5, True)

# N6 a package whose module imports a name outside its manifest (bare 'selector'; a non-stdlib top module)
def fixture(src, ns):
    d = '/tmp/q067fix_' + ns; os.makedirs(d, exist_ok=True); b = src.encode()
    open(os.path.join(d, 'mod.py'), 'wb').write(b); zb = io.BytesIO()
    with zipfile.ZipFile(zb, 'w') as z: z.writestr('mod.py', b)
    zp = d + '.zip'; open(zp, 'wb').write(zb.getvalue())
    man = {'fx': dict(root=d, zip=zp, zip_prefix='', zip_sha=hashlib.sha256(zb.getvalue()).hexdigest(),
                      modules={'mod': hashlib.sha256(b).hexdigest()}, data={}, entry='mod')}
    return lambda: 'loaded %s' % L.Package('fx', ns, manifest=man).prefix
case('N6a bare "import selector" not in manifest -> fail closed', fixture('import selector\n', 'n6a'), True)
case('N6b non-stdlib "import numpy" -> fail closed', fixture('import numpy\n', 'n6b'), True)
case('N6c stdlib-only fixture loads (control)', fixture('import math\nX = math.gcd(6, 4)\n', 'n6c'), False)

# N7 return-type check: wrapper re-wired to the naive C45 selector must stop
def n7():
    j = L.CL7(ns='n7'); j.a49 = naive; return j.a49_select((1, 3, 4, 5, 9))
case('N7 A49 wrapper fed the C45 selector (wrong return type) -> fail closed', n7, True)

# N8 integer check: a time that fails 7*min>=D
case('N8 integer check (1..6) at t=1/6 for N=7 -> fail closed', lambda: L._cert((1, 2, 3, 4, 5, 6), F(1, 6), 7), True)

# N9 namespace reuse
case('N9 namespace reuse (n1 again) -> fail closed', lambda: L.Package('a49', 'n1'), True)

# N10 both load orders in the same process give identical outputs
def n10():
    ab = L.CL7(order=('a49', 'c45'), ns='ab'); ba = L.CL7(order=('c45', 'a49'), ns='ba')
    ins5 = [(1, 3, 4, 5, 9), (14, -67, -87, 112, -70), (2, 3, 5, 7, 11), (100, 201, 302, 403, 1999)]
    ins6 = [(1, 2, 3, 4, 6, 7), (1, 2, 3, 4, 5, 6), (3, 5, 8, 13, 21, 34), (13, 26, 39, 52, 65, 78)]
    for u in ins5:
        x, y = ab.a49_select(u), ba.a49_select(u)
        assert type(x) is not type(y) and (x.time, x.branch, x.shortest_relation_squared, x.plane_determinant) == \
               (y.time, y.branch, y.shortest_relation_squared, y.plane_determinant)
    for u in ins6:
        x, y = ab.c45_read(u), ba.c45_read(u); assert (x.time, x.route, x.minimum) == (y.time, y.route, y.minimum)
    assert ab.a49 is not ba.a49 and ab.c45 is not ba.c45
    return 'AB == BA (field by field) on %d A49 + %d C45 inputs; module objects and Selection/Result classes distinct per namespace' % (len(ins5), len(ins6))
case('N10 both load orders in one process', n10, False)


# ---------------- v2 (Q070-A00 §2): data swap after the initial check ----------------
import json, importlib.util
SW = '/tmp/q067v2swap'; shutil.rmtree(SW, ignore_errors=True); os.makedirs(SW)
assert os.path.realpath(SW) == SW
ORIG_FIN = open(os.path.join(A49R, 'finite.json'), 'rb').read(); ORIG_C36 = open(os.path.join(C45R, 'c36_scan.out'), 'rb').read()
assert L._h(ORIG_FIN) == L.MANIFEST['a49']['data']['finite.json'] and L._h(ORIG_C36) == L.MANIFEST['c45']['data']['c36_scan.out']
def fin_parse(b):
    d = json.loads(b.decode('utf-8')); return d['times'], {int(v): int(s, 16) for v, s in d['masks'].items()}
EXP_FIN = fin_parse(ORIG_FIN)
d = json.loads(ORIG_FIN.decode()); d['times'] = list(reversed(d['times'])); d['masks'] = {k: '0' for k in d['masks']}
EVIL_FIN = json.dumps(d).encode()                       # valid JSON, different table: would change every finite answer
EVIL_C36 = ORIG_C36.replace(b'strict 23119/134680', b'strict 1/2').replace(b'strict 29/3600', b'strict 1/3')
assert EVIL_C36 != ORIG_C36 and L._h(EVIL_FIN) != L._h(ORIG_FIN)
def copy_pkg(key, tag):
    dst = os.path.join(SW, tag); shutil.copytree(L.MANIFEST[key]['root'], dst, ignore=shutil.ignore_patterns('__pycache__'))
    man = copy.deepcopy(L.MANIFEST); man[key]['root'] = dst; return dst, man

def n11a():
    dst, man = copy_pkg('a49', 'a'); p = L.Package('a49', 'n11a', manifest=man)
    open(os.path.join(dst, 'finite.json'), 'wb').write(EVIL_FIN)          # swap AFTER the initial check, BEFORE first parse
    got = p.mods['selector'].finite_table(); r = p.mods['selector'].select((1, 3, 4, 5, 9))
    assert got == EXP_FIN and p.consumed == [('finite.json', L.MANIFEST['a49']['data']['finite.json'])]
    assert r.time == F(1, 6) and r.branch == 'finite'
    try: p.verify_identity(); drift = 'NOT detected'
    except L.CL7Gap as e: drift = 'post-run disk recheck flags the swap: %s' % str(e)[:60]
    assert drift != 'NOT detected'
    return 'finite.json swapped on disk after check; parser consumed pinned bytes sha %s... (table == original, select((1,3,4,5,9)) = %s %s); %s' % (p.consumed[0][1][:16], r.time, r.branch, drift)
case('N11a A49 finite.json swapped after initial check (lazy parse) -> original verified bytes parsed', n11a, False)

def n11b():
    dst, man = copy_pkg('c45', 'b'); box = {}
    def hook(pk):                                        # between check and first exec
        box['p'] = pk; open(os.path.join(dst, 'c36_scan.out'), 'wb').write(EVIL_C36)
    try:
        L.Package('c45', 'n11b', manifest=man, after_check=hook); closed = 'NO'
    except L.CL7Gap as e:
        closed = str(e)
    p = box['p']; tab = p.mods['selector'].EXCEPTIONS
    assert tab[(1, 182, 183, 184, 185)] == F(23119, 134680) and tab[(29, 150, 208, 216, 220)] == F(29, 3600) and len(tab) == 16
    assert p.consumed == [('c36_scan.out', L.MANIFEST['c45']['data']['c36_scan.out'])]
    assert open(os.path.join(dst, 'c36_scan.out'), 'rb').read() == EVIL_C36 and closed.startswith('post-load data hash mismatch')
    return ('c36_scan.out swapped between check and import-time parse; EXCEPTIONS built from the pinned bytes sha %s... '
            '(16 entries, original strict times); then the post-load disk recheck fails the load closed (%s)' % (p.consumed[0][1][:16], closed))
case('N11b C45 c36_scan.out swapped after check, before import-time parse -> pinned bytes parsed, load then fails closed on disk drift', n11b, False)

def n11c():
    dst, man = copy_pkg('c45', 'c'); box = {}
    def hook(pk):
        box['p'] = pk; open(os.path.join(dst, 'c36_scan.out'), 'wb').write(b'garbage that would crash the parser\n')
    try:
        L.Package('c45', 'n11c', manifest=man, after_check=hook); closed = 'NO'
    except L.CL7Gap as e:
        closed = str(e)
    p = box['p']; r = p.entry.read((1, 2, 3, 4, 6, 7))
    assert r.time == F(17, 84) and closed.startswith('post-load data hash mismatch') and len(p.consumed) == 1
    return ('unparseable bytes on disk were never read by the parser (import succeeded on pinned bytes; read((1,2,3,4,6,7)) = %s); '
            'load still fails closed on the disk recheck (%s)' % (r.time, closed))
case('N11c C45 c36_scan.out replaced by garbage after check -> never re-opened; pinned bytes parsed; load fails closed on disk drift', n11c, False)

def n11d():
    dst, man = copy_pkg('a49', 'd'); p = L.Package('a49', 'n11d', manifest=man)
    os.remove(os.path.join(dst, 'finite.json'))
    assert p.mods['selector'].finite_table() == EXP_FIN
    return 'finite.json deleted after check; table still parsed from pinned bytes'
case('N11d A49 finite.json deleted after check -> pinned bytes parsed', n11d, False)

def n11e():
    dst, man = copy_pkg('a49', 'e'); p = L.Package('a49', 'n11e', manifest=man)
    p.data['finite.json'] = EVIL_FIN                     # in-memory tamper of the pinned copy before consumption
    p.mods['selector'].finite_table.cache_clear(); p.mods['selector'].finite_table()
case('N11e pinned bytes altered in memory before consumption -> fail closed before parse', n11e, True)

# N12 package code has no route to the filesystem
case('N12a package code calls open() -> fail closed', fixture('open("/etc/hostname").read()\n', 'n12a'), True)
case('N12b package code imports os -> fail closed', fixture('import os\n', 'n12b'), True)
case('N12c package code reads a non-manifest file via pathlib -> fail closed',
     fixture('from pathlib import Path\nPath("/etc/hostname").read_text()\n', 'n12c'), True)

# N13 contrast: the A03 (v1) loader under the same swap consumes the swapped bytes (Q069-A05 §4 risk, reproduced)
V1 = '/workspace/work/pt019/q029/g3/q067/cl7load.py'
assert L._h(open(V1, 'rb').read()) == '91a536176d90b43575fe01688cebd85f517b65dfb93868b84aa253ca01c555af'
spec = importlib.util.spec_from_file_location('cl7load_v1', V1); V1M = importlib.util.module_from_spec(spec); spec.loader.exec_module(V1M)
def n13():
    dst, man = copy_pkg('a49', 'v1'); p = V1M.Package('a49', 'n13v1', manifest=man)
    open(os.path.join(dst, 'finite.json'), 'wb').write(EVIL_FIN)
    got = p.mods['selector'].finite_table()
    assert got != EXP_FIN and got == fin_parse(EVIL_FIN)
    return 'v1 (91a53617...) parsed the SWAPPED finite.json (sha %s...) -- TOCTOU reproduced; v2 N11a closes it' % L._h(EVIL_FIN)[:16]
case('N13 contrast: v1 loader under the N11a swap parses the swapped bytes (expected, documents the fixed risk)', n13, False)

after = sorted(n for n in PKGNAMES if n in sys.modules)
assert after == NAIVE, ('loader added bare names', after, NAIVE)
print('SUMMARY %d/%d cases as expected; bare package names in sys.modules = only the naive N1 import %s; loader added none; RESULT TEST'
      % (sum(res), len(res), NAIVE))
