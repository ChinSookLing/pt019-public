"""PT019-Q109 (Hesper, A03) CL7 substitute (TEST). The CL7 entry used in Q084/Q099 is Q058 g2.chain_zr (g2.py 9be409f3...,
frozen, read-only). It does NOT call the A49-T01 package: both A49 sites are the stand-in umn.lrc_time(., 6) (g2.w6 L36 and
threef.certify L27; Q099-A03 sec 3.3). So there is no runnable CL7 end-to-end chain with a real A49 call to rebind.
Substitute: run g2.mode_chain(SEED, PER) unchanged (stand-in result is what the chain uses), and at every A49 call site record the
input; replay each one through BOTH cl7load v3.1 A49 packages in this process -- v1 (frozen v0.1 zip, poly45 22fa8940...) and
v2 (Q109 zip a67b381d..., poly45 a9ce1a4c...) -- via CL7.a49_select (type pin + 6*min>=D):
  w6 site:      the five values S2 that W6 hands to the stand-in (already the A49 domain);
  certify site: the six v of umn.construct, passed through the W6 normalization (|v| dedupe, /gcd, pad); if > 5 distinct |v|
                the call is outside the A49 domain (counted, Q099 sec 3.3 interface GAP).
For each replay: v1 and v2 (time, branch, Z, D) compared; closed integer certificate 6*min(r,D-r)>=D on S2 and, with t = t'/g,
on the original values (denominator D*g).
usage: python3 -I cl7replay109.py SEED PER OUT.tsv"""
import sys, os, hashlib, math, platform
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); RUN = os.path.join(HERE, 'run')
FROZ = '/workspace/work/pt019/q029/q099/frozen/q058'
H = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
assert H(os.path.join(FROZ, 'g2.py')) == '9be409f3a91ccbb2574ce6dfc8b89f3b055405f9f852fd89c400518e2083bc80'
assert H(os.path.join(FROZ, 'umn.py')) == 'e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0'
assert H(os.path.join(FROZ, 'threef.py')) == '71737f817b20de2854823f33b455f033c3a75c2b152b8e4d8fb57b102a48eb04'
seed, per, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
sys.path.insert(0, os.path.join(RUN, 'cl7')); import cl7load
assert H(cl7load.__file__) == '7272416bc0803fcafe5806f757817b9d84b4513d3858443b2739d9b4261ef4b0'
RP = os.path.realpath
def setm(ver):
    M = cl7load.MANIFEST
    M['c45']['root'] = RP(os.path.join(RUN, 'ext', 'c45', 'reader')); M['c45']['zip'] = RP(os.path.join(RUN, 'zips', 'PT008-TF-R003a-C45-evidence-8bc9c3173b0f.zip'))
    if ver == 'v1':
        M['a49']['root'] = RP(os.path.join(RUN, 'ext', 'a49')); M['a49']['zip'] = RP(os.path.join(RUN, 'zips', 'PT008-TF-R002-A49-T01-selector-v0.1-7a1392b09fb9.zip'))
        M['a49']['zip_sha'] = 'f2a09e1251c71b2bb25f7f564521f0a5236eb08dd3c2d3a0cc2e2b8c5997a54a'
        M['a49']['modules'] = dict(M['a49']['modules'], poly45='22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0')
    else:
        M['a49']['root'] = RP(os.path.join(RUN, 'ext', 'a49v2')); M['a49']['zip'] = RP(os.path.join(RUN, 'zips', 'PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip'))
        M['a49']['zip_sha'] = 'a67b381d087f3cf3ea6fbede520390f6fdd0c45fff6e956de06cd4507ab7bff6'
        M['a49']['modules'] = dict(M['a49']['modules'], poly45='a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e')
setm('v1'); CL1 = cl7load.CL7(ns='v1')
setm('v2'); CL2 = cl7load.CL7(ns='v2')
P1, P2 = CL1.p['a49'].mods['poly45'], CL2.p['a49'].mods['poly45']
assert H(P1.__file__).startswith('22fa8940') and H(P2.__file__).startswith('a9ce1a4c') and P1 is not P2
assert CL1.a49.rule is P1.rule and CL2.a49.rule is P2.rule
sys.path.insert(0, FROZ)
import g2, umn, threef
REC = []; SITE = ['?']
def wrap(mod, name, tag):
    f = getattr(mod, name)
    def g(*a, **k):
        old = SITE[0]; SITE[0] = tag
        try: return f(*a, **k)
        finally: SITE[0] = old
    setattr(mod, name, g)
wrap(g2, 'w6', 'w6'); wrap(threef, 'certify', 'certify')
_lrc = umn.lrc_time
def w6norm(vals):
    S = sorted(set(abs(v) for v in vals))
    if not S or S[0] <= 0 or len(S) > 5: return None, None
    g = 0
    for s in S: g = math.gcd(g, s)
    S2 = [s // g for s in S]; c = 1
    while len(S2) < 5:
        if c not in S2: S2.append(c)
        c += 1
    return sorted(S2), g
def cert(vals, a, D): return 0 < a < D and all(6 * min(a * v % D, D - a * v % D) >= D for v in vals)
def lrc(vals, n):
    res = _lrc(vals, n)                       # the chain keeps using the stand-in result (path unchanged)
    if n == 6:
        site = SITE[0]; S2, g = w6norm(vals); row = [site, ','.join(map(str, vals)), str(len(set(abs(v) for v in vals)))]
        if S2 is None: row += ['out-of-domain(>5 distinct)'] + ['-'] * 7
        else:
            r = []
            for CL in (CL1, CL2):
                try: s = CL.a49_select(tuple(S2)); r.append((s.time, s.branch, s.shortest_relation_squared, s.plane_determinant))
                except RecursionError: r.append(('RecursionError',))
                except Exception as e: r.append(('EXC ' + type(e).__name__,))
            ok = len(r[1]) == 4
            a, D = (r[1][0].numerator, r[1][0].denominator) if ok else (0, 0)
            row += [','.join(map(str, S2)), str(g), str(r[0][0]) if len(r[0]) == 1 else 'OK', 'OK' if ok else str(r[1][0]),
                    r[1][1] if ok else '-', str(int(r[0] == r[1])), str(int(ok and cert(S2, a, D))),
                    str(int(ok and cert([abs(v) for v in vals], a, D * g)))]
        REC.append(row)
    return res
umn.lrc_time = lrc
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf): g2.mode_chain(seed, per)
stdout = buf.getvalue()
with open(out, 'w') as f:
    f.write('# seed=%d per=%d python=%s recursionlimit=%d v1poly45=%s v2poly45=%s\n' % (seed, per, platform.python_version(), sys.getrecursionlimit(), H(P1.__file__), H(P2.__file__)))
    f.write('site\tvals\tdistinct\tS2\tg\tv1\tv2\tv2branch\tv1==v2\tcertS2\tcertVals\n')
    for r in REC: f.write('\t'.join(r) + '\n')
open(out + '.stdout', 'w').write(stdout)
print('done', seed, per, len(REC))
