"""PT019-Q223 (Hesper A03): v8 -> v10 line map, deterministic. Usage: mk_linemap.py V8 V9 V10 OUTDIR"""
import sys, difflib, hashlib, os
v8p, v9p, v10p, od = sys.argv[1:5]
rd = lambda p: open(p, encoding='utf-8').read().split('\n')[:-1]
v8, v9, v10 = rd(v8p), rd(v9p), rd(v10p)
sh = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
def lmap(a, b):
    m = {}; ops = []
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        ops.append((tag, i1, i2, j1, j2))
        if tag == 'equal':
            for k in range(i2 - i1): m[i1 + k + 1] = j1 + k + 1
        elif tag == 'replace':
            for k in range(i1, i2): m.setdefault(-(k + 1), (j1 + 1, j2))
    return m, ops
m89, o89 = lmap(v8, v9); m910, o910 = lmap(v9, v10); m810, o810 = lmap(v8, v10)
# full map v8 -> v10
with open(os.path.join(od, 'v8_to_v10_linemap.tsv'), 'w') as f:
    f.write('v8_line\tv10_line\tstatus\tv8_text\n')
    for i, t in enumerate(v8, 1):
        j = m810.get(i); h = m810.get(-i)
        st = 'same' if j else ('replaced' if h else 'removed')
        f.write('%d\t%s\t%s\t%s\n' % (i, j if j else ('%d-%d' % h if h else '-'), st, t.strip()[:120].replace('\t', ' ')))
with open(os.path.join(od, 'v8_to_v10_hunks.tsv'), 'w') as f:
    f.write('step\ttag\tfrom_lines\tto_lines\tfrom_count\tto_count\n')
    for step, ops in (('v8->v9', o89), ('v9->v10', o910), ('v8->v10', o810)):
        for tag, i1, i2, j1, j2 in ops:
            if tag == 'equal': continue
            f.write('%s\t%s\t%s\t%s\t%d\t%d\n' % (step, tag, '%d-%d' % (i1 + 1, i2) if i2 > i1 else '(after %d)' % i1,
                    '%d-%d' % (j1 + 1, j2) if j2 > j1 else '(after %d)' % j1, i2 - i1, j2 - j1))
# composed check: v8->v9->v10 equals direct where both defined
bad = [i for i in m810 if i > 0 and m89.get(i) and m910.get(m89[i]) and m910[m89[i]] != m810[i]]
print('v8', len(v8), sh(v8p)[:16], 'v9', len(v9), sh(v9p)[:16], 'v10', len(v10), sh(v10p)[:16])
print('mapped v8 lines', sum(1 for k in m810 if k > 0), 'replaced', sum(1 for k in m810 if k < 0), 'composition mismatches', len(bad))
import json; json.dump({str(k): (v if isinstance(v, int) else list(v)) for k, v in m810.items()}, open(os.path.join(od, '.m810.json'), 'w'))
