"""PT019-Q230 (Hesper A03) mk_cp04err230.py -- CP04 erratum mapping and diff receipt for the LR2-SQ citation (Q227-A00 sec 4):
Q173 CP04 route_components.tsv cites 'd4cl7:34-41' for the CL7 LR2-SQ formula; in frozen cl7chain_v4 d4cl7.py (91d2f18a...) L34-41 is
witness_scan_reference (+ sgn at L41) and lr2sq is L42-49.  The frozen CP04 file is NOT edited: this script writes a corrected COPY,
the unified diff, a per-row mapping and the line evidence.  usage: python3.12 -I -B mk_cp04err230.py CP04_DIR D4CL7_V4 D4CL7_V6 OUTDIR"""
import sys, os, hashlib, difflib
CP, V4, V6, OUT = sys.argv[1:5]
sha = lambda b: hashlib.sha256(b).hexdigest()
src = open(os.path.join(CP, 'route_components.tsv'), 'rb').read()
v4 = open(V4, 'rb').read(); v6 = open(V6, 'rb').read()
assert sha(v4) == '91d2f18acf1fb00a98635155b594c1a1ab9343d6cb65c18a15bef57e5ca07807'
assert sha(v6) == '943f1f9743b009bf65a9b3fd3fc221c3ee71d6e26a0b7e28fcb426433384c258'
OLD, NEW = 'm2_first:176-194 / d4cl7:34-41; abstract inv', 'm2_first:176-194 / d4cl7_v4:42-49; abstract inv'
lines = src.decode().split('\n'); out = []; rows = []
for i, ln in enumerate(lines, 1):
    f = ln.split('\t')
    if len(f) > 4 and f[4] == OLD:
        if f[0] == '7':
            f2 = list(f); f2[4] = NEW; out.append('\t'.join(f2))
            rows.append((i, f[0], f[1], f[2], f[3], OLD, NEW, 'changed (CL7 N=7: d4cl7.lr2sq is L42-49; L34-41 = witness_scan_reference)'))
        else:
            out.append(ln)
            rows.append((i, f[0], f[1], f[2], f[3], OLD, OLD, 'unchanged (N=6: CL6 LR2-SQ is m2_first.lr2sq_time L176-194; the d4cl7 '
                         'part does not apply on the CL6 path -- left for A00, not in the Q227 ruling)'))
    else: out.append(ln)
new = '\n'.join(out).encode()
os.makedirs(OUT, exist_ok=True)
open(os.path.join(OUT, 'route_components.erratum230.tsv'), 'wb').write(new)
diff = ''.join(difflib.unified_diff(src.decode().splitlines(True), new.decode().splitlines(True),
                                    'CP04/route_components.tsv', 'CP04/route_components.erratum230.tsv', n=0))
open(os.path.join(OUT, 'cp04_lr2sq_erratum230.diff'), 'w').write(diff)
with open(os.path.join(OUT, 'cp04_lr2sq_erratum230.tsv'), 'w') as fh:
    fh.write('file_line\tN\tdim_L\trank\tcomponent\told_frozen_location\tnew_frozen_location\taction\n')
    for r in rows: fh.write('\t'.join(map(str, r)) + '\n')
L4 = v4.decode().split('\n'); L6 = v6.decode().split('\n')
with open(os.path.join(OUT, 'cp04_lr2sq_lines230.txt'), 'w') as fh:
    fh.write('d4cl7.py cl7chain_v4 %s  vs  cl7chain_v6-lr7 %s : lines 34-49\n' % (sha(v4)[:16], sha(v6)[:16]))
    for k in range(34, 50):
        fh.write('L%d\tv4==v6:%d\t%s\n' % (k, int(L4[k - 1] == L6[k - 1]), L4[k - 1]))
    fh.write('def at L34: %s\ndef at L41: %s\ndef at L42: %s\n' % (L4[33].split('(')[0], L4[40].split('(')[0], L4[41].split('(')[0]))
    fh.write('lr2sq body L42-49 sha256 %s ; sgn L41 (callee of lr2sq L44) sha256 %s\n'
             % (sha('\n'.join(L4[41:49]).encode()), sha(L4[40].encode())))
    fh.write('other CP04 occurrence (not a table row): recalc.py:363 string literal %r (generator; frozen, not edited)\n' % OLD)
print('route_components.tsv %s -> erratum copy %s ; rows changed %d, rows flagged unchanged %d ; diff %s'
      % (sha(src), sha(new), sum(1 for r in rows if r[5] != r[6]), sum(1 for r in rows if r[5] == r[6]), sha(diff.encode())))
