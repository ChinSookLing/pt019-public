# PT019-Q137 (Hesper, A03): builds chain6_v7.py from Q109 chain6_v6.py (522794c9...) by exact text replacements;
# every other line unchanged.  Only change: CL6 dim L = 4 (path table row 6.2) -- the R12 four-deletion loop
# (v6 L515-520, `for drop in range(4)`) is replaced by the Q116-A00 sec 2 fixed single deletion in canonical order:
# canonical order = M.basis_rows sort key (max|h|, h) (frozen m2_first L118-124, greedy independent prefix);
# deleted item = the last row Bl[3] (R12DROP = 3, the same convention as CL7 threefcl7.reduce12 R12DROP = 4);
# auxiliary family = saturated integer kernel of the kept three rows, rank n - 3 = 2.
# Records (u, Bl, kept, deleted index/row, aux rank, route, a, D) -> env Q137_R12TSV (stdout only changes on the dim 4 line).
import hashlib, sys
src = open(sys.argv[1] if len(sys.argv) > 1 else 'base_chain6_v6.py').read()
assert hashlib.sha256(src.encode()).hexdigest() == '522794c91adcc124000bf704a5c71c872bbae99c9a6915b040bd538e1555aa0e'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:60], src.count(old)); src = src.replace(old, new)
HEAD = '''"""PT019-Q137 (Hesper, A03) chain6_v7.py = Q109 chain6_v6.py (522794c9...) with the CL6 R12 four-deletion loop replaced by
the fixed single deletion in canonical order (GPT Q116-A00 sec 2; Q134-A00 sec (d)/(e)1; path table v1.0 row 6.2). TEST harness.
Single change, in handle() dim L = 4 only: Bl = M.basis_rows(lv) (canonical order = frozen m2_first sort key (max|h|, h),
greedy independent), keep Bl[:R12DROP] with R12DROP = 3, i.e. delete the last row Bl[3]; one int_kernel / solve / certify2
on the rank-2 auxiliary family (was: four deletions, route of the last reported). The `drop` loop is gone; no other loop
around R12. Each R12 call is recorded to env Q137_R12TSV. Everything else (ZR, C3, F5-INT, A49 rebind, random streams,
other output lines) is unchanged.
--- Q109 docstring follows ---
'''
rep('"""PT019-Q109 (Hesper, A03) chain6_v6.py', HEAD + 'PT019-Q109 (Hesper, A03) chain6_v6.py')
rep("""STATS = dict(zr_try=0, zr_fire=0, zr_fail=0, zr_fail_ratio=[], c1_hit=0, descents=0)""",
    """STATS = dict(zr_try=0, zr_fire=0, zr_fail=0, zr_fail_ratio=[], c1_hit=0, descents=0)
R12DROP = 3                   # Q137: canonical-order fixed single deletion for CL6 dim L = 4 (delete last basis_rows row)
R12REC = []                   # Q137: one record per R12 call""")
rep("""        Bl = M.basis_rows(lv); assert len(Bl) == 4
        res = []
        for drop in range(4):
            three = [b for q, b in enumerate(Bl) if q != drop]
            Kk = M.int_kernel(three, n); A = [[Kk[q][i] for q in range(2)] for i in range(n)]; x = solve(A, u)
            how, a_, D_, L = certify2(u, A, x); res.append(how)
            assert M.ok_closed(u, a_, D_)
        log.append('dim 4: K1 ok (|g|^2=%d <= 634^4); R12 four drops: %s' % (sum(v * v for v in u) // (g * g), ','.join(res)))
        return log, res[-1]""",
"""        Bl = M.basis_rows(lv); assert len(Bl) == 4
        three = Bl[:R12DROP]; assert len(three) == 3 and M.rank_exact(three) == 3          # Q137: delete Bl[3] only
        Kk = M.int_kernel(three, n); A = [[Kk[q][i] for q in range(2)] for i in range(n)]; x = solve(A, u)
        assert M.rank_exact(A) == 2 and [dot(rw, x) for rw in A] == list(u)
        how, a_, D_, L = certify2(u, A, x)
        assert M.ok_closed(u, a_, D_)
        R12REC.append((tuple(u), [tuple(b) for b in Bl], R12DROP, tuple(Bl[R12DROP]), M.rank_exact(A), how, a_, D_))
        _t = os.environ.get('Q137_R12TSV')
        if _t:
            with open(_t, 'a') as f:
                f.write('%s\\t%s\\t%d\\t%s\\t%d\\t%s\\t%d\\t%d\\n' % (','.join(map(str, u)), ';'.join(','.join(map(str, b)) for b in Bl),
                        R12DROP, ','.join(map(str, Bl[R12DROP])), M.rank_exact(A), how, a_, D_))
        log.append('dim 4: K1 ok (|g|^2=%d <= 634^4); R12 single drop (canonical order, drop=%d last): %s witness %d/%d'
                   % (sum(v * v for v in u) // (g * g), R12DROP, how, a_, D_))
        return log, how""")
assert 'for drop in range' not in src
open('chain6_v7.py', 'w').write(src)
print(hashlib.sha256(src.encode()).hexdigest())
