"""PT019-Q223 (Hesper A03): source version index (Qwen GAP-01). Deterministic. Usage: mk_srcindex.py REPO OUTDIR REFROOT..."""
import sys, os, re, hashlib, zipfile, io
repo, od, refroots = sys.argv[1], sys.argv[2], sys.argv[3:]
Q = os.path.join(repo, '02-m2', 'q029')
F5Z = os.path.join(Q, 'q101/PT019-Q101-PKG/zips/PT008-TFN-F5-INT-v1.0.zip')
A49Z = os.path.join(Q, 'q109/run/zips/PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip')
# (label, ref-key used in citations, status, location, version note)
S = [
 ('F5 f5int.py', 'f5int', 'frozen (F5-INT v1.0)', ('zip', F5Z, 'PT008-TFN-F5-INT-v1.0/F5INT/f5int.py'), 'F5 original; CL6 f5_time and CL7 centres call F5int'),
 ('F5 cert_check.py', 'cert_check', 'frozen (F5-INT v1.0)', ('zip', F5Z, 'PT008-TFN-F5-INT-v1.0/F5INT/cert_check.py'), 'F5 original'),
 ('F5 ORIG/s36.py', 's36', 'frozen (F5-INT v1.0)', ('zip', F5Z, 'PT008-TFN-F5-INT-v1.0/ORIG/s36.py'), 'F5 original'),
 ('CL6 chain6_v8.py', 'chain6_v8', 'historical (v8 cost table, Q173)', ('file', 'q170/chain6_v8.py'), 'same bytes q161/, q166 gptc inputs'),
 ('CL6 chain6_v9.py', 'chain6_v9', 'historical', ('file', 'q170/chain6_v9.py'), 'Q170 Opus V1-V3'),
 ('CL6 chain6_v10.py', 'chain6_v10', 'CL6 pricing version (Q222-A00 sec6 09)', ('file', 'q178/chain6_v10.py'), 'Q178 D1; same bytes q184/pack'),
 ('CL6 frozen chain6.py (q052)', 'chain6', 'frozen', ('file', 'q101/PT019-Q101-PKG/frozen/q052/chain6.py'), 'imported as ZC by v8/v9/v10'),
 ('m2_first.py (q052)', 'm2_first', 'frozen', ('file', 'q101/PT019-Q101-PKG/frozen/q052/m2_first.py'), 'M: lifts/basis_rows/int_kernel/rank_exact/lr2sq_time/ok_closed'),
 ('umn.py (q052)', 'umn', 'frozen', ('file', 'q101/PT019-Q101-PKG/frozen/q052/umn.py'), 'rank-2 construct (float site L14)'),
 ('zrd4.py (q052)', 'zrd4', 'frozen', ('file', 'q101/PT019-Q101-PKG/frozen/q052/zrd4.py'), 'relation_basis L72, failure_ok L83, chain_noscan L146'),
 ('g7.py (frozen_q058)', 'g7', 'frozen', ('file', 'q162/gptc-pack/inputs/src/frozen_q058/g7.py'), 'CL7 lifts / dim4-5 kernel'),
 ('g1.py (frozen_q058)', 'g1', 'frozen', ('file', 'q162/gptc-pack/inputs/src/frozen_q058/g1.py'), 'relation_basis5 (CL7 rank 5 LLL)'),
 ('F5-INT v1.0 zip', 'zip:f5', 'frozen container', ('file', 'q101/PT019-Q101-PKG/zips/PT008-TFN-F5-INT-v1.0.zip'), 'holds f5int.py / cert_check.py / ORIG'),
 ('A49 poly45v2 zip', 'zip:a49', 'frozen container (Q109)', ('file', 'q109/run/zips/PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip'), 'holds selector.py / poly45.py v2'),
 ('bc160.py', 'bc160', 'Q160 cost generator', ('file', 'q160/bc160.py'), 'same bytes q166 inputs, q190/pack'),
 ('A49 selector.py', 'selector', 'frozen (A49 v0.1, poly45v2 zip)', ('file', 'q093/SRC/q093/a49v2/selector.py'), 'same bytes as a49/selector.py'),
 ('A49 poly45.py v2', 'poly45', 'frozen (Q109 binding)', ('file', 'q093/SRC/q093/a49v2/poly45.py'), 'v1 22fa8940 = Q090 COUNTEREXAMPLE, rebound in memory'),
 ('cl7load.py v3.1', 'cl7load', 'frozen loader', ('file', 'q101/PT019-Q101-PKG/cl7/cl7load.py'), ''),
 ('CL7 g2cl7.py v1 (Q111)', 'g2cl7@q111', 'historical', ('file', 'q111/cl7chain/g2cl7.py'), ''),
 ('CL7 g2cl7.py v3=v4 (g2cl7_v4)', 'g2cl7', 'frozen CL7 (cl7chain_v4)', ('file', 'q132/cl7chain_v4/g2cl7.py'), 'same bytes q130/cl7chain_v3, Q166 inputs (9c0c4d1b)'),
 ('CL7 d4cl7.py v4', 'd4cl7', 'frozen CL7 (cl7chain_v4)', ('file', 'q132/cl7chain_v4/d4cl7.py'), 'v1 q111 efeb979a, v2 q126 231c4c9a historical'),
 ('CL7 d4cl7.py v6-lr7', 'd4cl7@v6', 'candidate (cl7chain_v6-lr7, Q218)', ('file', 'q218/cl7chain_v6-lr7/d4cl7.py'), 'see q218/d4cl7.diff'),
 ('CL7 cl7bind.py', 'cl7bind', 'frozen CL7 (single version)', ('file', 'q132/cl7chain_v4/cl7bind.py'), 'same bytes q111..q132'),
 ('CL7 threefcl7.py v3=v4', 'threefcl7', 'frozen CL7 (cl7chain_v4)', ('file', 'q132/cl7chain_v4/threefcl7.py'), 'v1 e3bded5f, v2 8f36d1ba historical'),
 ('CL7 dispatch7.py', 'dispatch7', 'frozen CL7 (cl7chain_v4)', ('file', 'q132/cl7chain_v4/dispatch7.py'), 'single version (v3=v4)'),
 ('CL7 dom7.py', 'dom7', 'frozen CL7', ('file', 'q132/cl7chain_v4/dom7.py'), ''),
 ('R7 plane7.py (r7_read)', 'plane7', 'frozen (old C_R7 path, Q183 TEST/cond)', ('file', 'q132/cl7chain_v4/plane7.py'), 'same bytes q129; q117 a6fd6d2d historical'),
 ('LR7 lr7ip.py', 'lr7ip', 'frozen per Q218 PINS (LR7 OPEN)', ('file', 'q214/a02/lr7ip.py'), 'same bytes q217/a02, q219'),
 ('LR7 lr7bind.py', 'lr7bind', 'frozen per Q218 PINS', ('file', 'q214/a02/lr7bind.py'), 'same bytes q217/a02, q219'),
 ('LR7 lr7bind6.py', 'lr7bind6', 'candidate (cl7chain_v6-lr7)', ('file', 'q218/cl7chain_v6-lr7/lr7bind6.py'), ''),
 ('LR7 swap218.py', 'swap218', 'candidate loader (v6-lr7)', ('file', 'q218/swap218.py'), 'asserts every PIN at load'),
]
def load(loc):
    if loc[0] == 'zip':
        with zipfile.ZipFile(loc[1]) as z: return z.read(loc[2]), os.path.relpath(loc[1], repo) + '!' + loc[2]
    p = os.path.join(Q, loc[1]); return open(p, 'rb').read(), os.path.relpath(p, repo)
# citations "name:N[-M]" across the docs
cite = {}
pat = re.compile(r'\b(bc160|cl7bind|selector|plane7|lr7bind6|lr7bind|lr7ip|g2cl7_v4|g2cl7|d4cl7|threefcl7|dispatch7|f5int|zrd4|g7|m2_first|umn|dom7|chain6_v10|chain6_v8)(?:\.py)?:(\d+)(?:[-–](\d+))?')
for root in refroots:
    for dp, dn, fn in os.walk(root):
        dn.sort()
        for f in sorted(fn):
            if not f.endswith(('.md', '.tsv')): continue
            try: t = open(os.path.join(dp, f), encoding='utf-8').read()
            except Exception: continue
            for m in pat.finditer(t):
                k = m.group(1).replace('g2cl7_v4', 'g2cl7'); a = int(m.group(2)); b = int(m.group(3) or a)
                if b >= a: cite[(k, a, b)] = cite.get((k, a, b), 0) + 1
EXTRA = {'f5int': [(40, 40), (53, 53), (83, 83)], 'chain6_v10': [(169, 169), (275, 275), (287, 287), (317, 317), (346, 348), (524, 524), (546, 548), (571, 589), (590, 593)],
         'chain6_v8': [(239, 239), (251, 251), (309, 310), (538, 538), (552, 552)], 'zrd4': [(72, 72), (83, 83), (146, 146)],
         'lr7ip': [(159, 159), (193, 193), (196, 196), (203, 203), (207, 207), (325, 325), (330, 330)], 'lr7bind6': [(37, 37)],
         'd4cl7': [(32, 32)], 'threefcl7': [(57, 57)], 'dispatch7': [(55, 57)], 'g2cl7': [(124, 124)], 'umn': [(14, 14)]}
idx = open(os.path.join(od, 'source_index.tsv'), 'w'); lines = open(os.path.join(od, 'source_keylines.tsv'), 'w')
idx.write('label\tkey\tstatus\tsha256\tbytes\tlines\tlocation\tdefs(line:name)\tnote\n')
lines.write('key\tsha256_12\tline_range\tcited_count\tfirst_line_text\n')
for lab, key, st, loc, note in S:
    b, where = load(loc); h = hashlib.sha256(b).hexdigest()
    try: L = b.decode('utf-8').split('\n')
    except UnicodeDecodeError: L = []
    defs = ['%d:%s' % (i, re.match(r'\s*(?:def|class)\s+(\w+)', s).group(1)) for i, s in enumerate(L, 1) if re.match(r'\s*(def|class)\s+\w+', s)]
    idx.write('\t'.join([lab, key, st, h, str(len(b)), str(b.count(b'\n')) if L else '-', where, ' '.join(defs), note]) + '\n')
    rk = key if ('@' not in key and not key.startswith('zip:')) else None
    rngs = {}
    if rk:
        for (k, a, c), n in cite.items():
            if k == rk: rngs[(a, c)] = rngs.get((a, c), 0) + n
        for a, c in EXTRA.get(rk, []): rngs.setdefault((a, c), 0)
    for a, c in sorted(rngs):
        if a > len(L): continue
        lines.write('%s\t%s\t%s\t%d\t%s\n' % (key, h[:12], '%d' % a if a == c else '%d-%d' % (a, c), rngs[(a, c)], L[a - 1].strip()[:110].replace('\t', ' ')))
idx.close(); lines.close(); print('sources', len(S))
