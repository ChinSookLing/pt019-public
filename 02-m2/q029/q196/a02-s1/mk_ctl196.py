"""PT019-Q196-A02 segment 1: rewrite of B_control_candidates_OPEN.tsv with the proved counts (sec 1-3 of the card).
L62: old count 36T (<= 18 length checks per clip, <= 2T clips) -> new 4T (<= 2 length checks per clip: Lemma DUP1), width 5,
cost A(5) = 6 per check (GPT-C unit, cost = 6 x calls), so new = old / 9 exactly.  L69 / L139: counts confirmed (exact on legal
input), scope added.  usage: python3 -I mk_ctl196.py IN_TSV OUT_TSV"""
import sys
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if l.strip()]
hdr, body = rows[0], rows[1:]
out = ['\t'.join(['dim', 'source', 'scope', 'calls_old', 'calls_new', 'width', 'cost_old', 'cost_new', 'status_new'])]
for dim, src, calls, width, cost, status in body:
    c, w, k = int(calls), int(width), int(cost)
    if src == 'plane7.py:62':
        assert c % 36 == 0 and k == 6 * c and w == 5
        cn, kn = c // 9, k // 9; assert kn == 6 * cn
        scope = 'cold family stage only (clip in polygons); <= 2 length checks per clip (Lemma DUP1), clips <= 2T'
        st = 'B; NEW slot 4T*A(5)=24T (replaces candidate 36T*A(5)=216T); tuple equality at L62 <= 2 per clip -> existing CP02 Fraction slot; pops <= 1 per clip (no numeric cost)'
    elif src == 'plane7.py:69 shape A':
        assert (c, w, k) == (1, 3, 4); cn, kn = c, k
        scope = 'cold: once per distinct A (family_prep cache miss, L112-113)'; st = 'B; NEW guard slot, exact 1 per cold family'
    elif src == 'plane7.py:69 shape rows':
        assert (c, w, k) == (6, 2, 18); cn, kn = c, k
        scope = 'cold: once per distinct A; any() over 6 rows, exactly 6 on legal A (<= 6 with early exit)'; st = 'B; NEW guard slot, exact 6 per cold family'
    elif src == 'plane7.py:139 shape x':
        assert (c, w, k) == (1, 2, 3); cn, kn = c, k
        scope = 'per R7 read (cold and warm), <= 1 per dispatch (Q183 exclusivity)'; st = 'B; NEW guard slot, exact 1 per read'
    else:
        raise SystemExit('unexpected row ' + src)
    out.append('\t'.join([dim, src, scope, str(c), str(cn), str(w), str(k), str(kn), st]))
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
print('rows', len(out) - 1)
