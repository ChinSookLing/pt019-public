"""PT019-Q223: map every 'chain6_v8:N[-M]' / 'chain6_v8 LN' / 'v8 LN' / 'chain6:N' (= v8 in CP04) / 'CL6:N' ref found in the
given roots to v10 lines. Usage: mk_refmap.py OUTDIR V10 ROOT..."""
import sys, os, re, json
od, v10p, roots = sys.argv[1], sys.argv[2], sys.argv[3:]
m = {int(k): v for k, v in json.load(open(os.path.join(od, '.m810.json'))).items()}
v10 = open(v10p, encoding='utf-8').read().split('\n')
pat = re.compile(r'\b(chain6_v8[: ]L?|v8 L|chain6:|CL6:)(\d+)(?:[-–](\d+))?')
refs = {}
for root in roots:
    for dp, dn, fn in os.walk(root):
        dn.sort()
        for f in sorted(fn):
            if not f.endswith(('.tsv', '.md')): continue
            p = os.path.join(dp, f)
            try: txt = open(p, encoding='utf-8').read()
            except Exception: continue
            for mm in pat.finditer(txt):
                a = int(mm.group(2)); b = int(mm.group(3) or a)
                if b < a or a > 719: continue
                key = (mm.group(1).strip(), a, b)
                refs.setdefault(key, set()).add(os.path.relpath(p, root).split('/')[-1])
def mp(i):
    return m.get(i)
rows = []
for (tag, a, b), srcs in sorted(refs.items(), key=lambda k: (k[0][1], k[0][2], k[0][0])):
    ja, jb = mp(a), mp(b)
    if not ja and m.get(-a): ja = m[-a][0]
    if not jb and m.get(-b): jb = m[-b][1]
    st = 'exact' if mp(a) and mp(b) and (jb - ja) == (b - a) else ('mapped_endpoints' if mp(a) and mp(b) else 'in_replaced_hunk(v8->v10 diff)')
    t = v10[ja - 1].strip()[:90] if ja else ''
    rows.append('%s%d%s\t%s\t%s\t%s\t%s\t%s' % (tag if tag.endswith((':', 'L')) else tag + ' ', a, '-%d' % b if b != a else '',
                '%d%s' % (ja, '-%d' % jb if jb != ja else '') if ja else '-', st, len(srcs), ';'.join(sorted(srcs))[:200], t.replace('\t', ' ')))
with open(os.path.join(od, 'v8_ref_to_v10.tsv'), 'w') as f:
    f.write('v8_ref\tv10_lines\tmap_status\tn_files\tcited_in\tv10_first_line_text\n'); f.write('\n'.join(rows) + '\n')
print(len(rows), 'refs')
