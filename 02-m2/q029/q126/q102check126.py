"""PT019-Q126 (Hesper) q102check126.py -- Q102 Lean pairing certificates unaffected by the R7 integration (read-only).
(i) Q102 package files still match their SHA256SUMS and the Lean sources/out files are unchanged (sha listed);
(ii) no Q102 file imports or names d4cl7 / plane7 / cl7chain / cl7bind / witness (no code dependency on the changed chain);
(iii) every results row keeps the pair-sum structure: D = |u_i| + |u_j| for its pair (PAIR-SUM-LEMMA: v_i = |u_i|) (i, j) and 7*min fold >= D (pair-sum form intact).
usage: python3 -I q102check126.py"""
import hashlib, os, csv, re
R = '/workspace/work/pt019/q102/rerun/q102'; PKG = os.path.join(R, 'PKG'); H = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
bad = 0
for ln in open(os.path.join(PKG, 'SHA256SUMS')):
    s, f = ln.split(); ok = H(os.path.join(PKG, f)) == s; bad += not ok; print('sum', f, 'OK' if ok else 'MISMATCH')
for f in ('out/Q102N6.lean', 'out/Q102N7.lean', 'regen/Q102N6.lean', 'regen/Q102N7.lean', 'gen_q102.py', 'PKG/replay.py'):
    print('sha', f, H(os.path.join(R, f)))
pat = re.compile(r'd4cl7|plane7|cl7chain|cl7bind|witness|r7_read')
hits = []
for dp, dn, fn in os.walk('/workspace/work/pt019/q102'):
    for f in fn:
        if f.endswith(('.py', '.lean', '.sh', '.md')):
            t = open(os.path.join(dp, f), errors='replace').read()
            hits += ['%s: %s' % (os.path.relpath(os.path.join(dp, f), '/workspace/work/pt019'), m) for m in set(pat.findall(t))]
print('dependency name hits', len(hits), hits)
rows = 0; pairsum = 0; closed = 0
for n in (6, 7):
    for r in csv.DictReader(open(os.path.join(PKG, 'results-n%d.tsv' % n)), delimiter='\t'):
        u = list(map(int, r['u'].split(','))); i, j, a, D = int(r['i']), int(r['j']), int(r['a']), int(r['D']); rows += 1
        pairsum += (D == abs(u[i - 1]) + abs(u[j - 1])); closed += all(n * min(a * v % D, D - a * v % D) >= D for v in u)
print('rows %d pair-sum D=|u_i|+|u_j| %d closed n*min>=D %d' % (rows, pairsum, closed))
print('RESULT', 'UNAFFECTED' if bad == 0 and not hits and rows == pairsum == closed else 'CHECK')
