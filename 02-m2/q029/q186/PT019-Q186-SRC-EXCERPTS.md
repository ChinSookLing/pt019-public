# PT019-Q186 附件 · 冻结源码节选（带原行号，逐字；行号即文件真实行号）

## chain6_v8.py  L225–L262（SHA-256 c54ee37608a73ef8285758ae22bab20b8e80c9ed0e4ff3efcc01d17f8a773d50）
```python
 225|     canonical order of the frozen implementation (sorted ascending: f5int.F5int L83 'A = sorted(set(abs(x) for x in c))').
 226|     Domain asserted here, before any call: every entry int, none zero, 1 <= #distinct <= 4."""
 227|     assert all(type(x) is int for x in v), 'non-int entry'
 228|     assert all(x != 0 for x in v), 'zero entry'
 229|     cv = tuple(sorted(set(abs(x) for x in v)))
 230|     assert 1 <= len(cv) <= 4, '#distinct |v| = %d' % len(cv)
 231|     assert all(c > 0 for c in cv) and list(cv) == sorted(set(abs(x) for x in cv))   # idempotent under F5int's own step 1
 232|     ADAPT['calls'] += 1; ADAPT['deduped'] += (len(cv) < len(v)); ADAPT['signflip'] += any(x < 0 for x in v)
 233|     ADAPT['idem'] += 1
 234|     return cv
 235| 
 236| def certify2(u, A, x):
 237|     A = [tuple(r) for r in A]
 238|     w, v = umn.construct(A); assert len(set(map(abs, v))) <= 4
 239|     t = f5_time(v, 'certify2'); th = (t * w[0], t * w[1])
 240|     L = max(abs(a) + abs(b) for a, b in A); rho = F(1, 30 * L)
 241|     assert all(rho * (abs(a) + abs(b)) <= nrm(a * th[0] + b * th[1]) - F(1, 6) for a, b in A)
 242|     if abs(x[0]) + abs(x[1]) > 15 * L:
 243|         tt = M.lr2sq_time(th, rho, x[0], x[1]); a_, D_ = tt.numerator, tt.denominator; how = 'LR2-SQ'
 244|     else:
 245|         try:
 246|             r = CL.a49_select(tuple(u))                    # wrapper: return type pinned + 6*min>=D on |u|
 247|         except Exception as e:
 248|             A49FAIL.append((tuple(u), repr(e))); raise A49Fail('A49 select failed/raised on u=%s: %r' % (u, e))
 249|         a_, D_ = r.time.numerator, r.time.denominator; how = 'table'
 250|         A49TAB.append((tuple(u), a_, D_, r.branch))
 251|     assert M.ok_closed(u, a_, D_) and check6(u, a_, D_)
 252|     return how, a_, D_, L
 253| 
 254| # ---------------- UMN-r centre (rank r >= 3) ----------------
 255| def umn_r(A):
 256|     r = len(A[0]); rk = M.rank_exact
 257|     i, j = next((i, j) for i, j in itertools.combinations(range(n), 2) if rk([A[i], A[j]]) == 2)
 258|     inP = [k for k in range(n) if rk([A[i], A[j], A[k]]) == 2]
 259|     def coords(l):
 260|         for c1, c2 in itertools.combinations(range(r), 2):
 261|             D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
 262|             if D: return (F(l[c1] * A[j][c2] - l[c2] * A[j][c1], D), F(A[i][c1] * l[c2] - A[i][c2] * l[c1], D))
```

## chain6_v8.py  L470–L560（SHA-256 c54ee37608a73ef8285758ae22bab20b8e80c9ed0e4ff3efcc01d17f8a773d50）
```python
 470|     if tsv:
 471|         keys = ['where', 'r', 'L', 'h', 'n2', 'rel', 'S', 'Lv', 'bound', 'l2', 'drop', 's_ok', 's_swaps', 's_close', 's_h', 's_bound', 'same_b1', 'same_basis', 'zfail_ok']
 472|         with open(tsv, 'w') as fh:
 473|             for f in FCHK:
 474|                 fh.write('\t'.join([','.join(map(str, f['u'])), ','.join(map(str, f['x']))] + [str(f[k]) for k in keys]) + '\n')
 475| 
 476| def chain(u, A, x, log):
 477|     r0 = len(x); res = _chain(u, A, x, log)
 478|     CHAINREC.append((tuple(u), r0, res[2], res[0], res[1]))
 479|     return res
 480| 
 481| def _chain(u, A, x, log):
 482|     r = len(x)
 483|     while r >= 3:
 484|         th0, rho, L, tau = umn_r(A); Mrel = relation_basis(x)
 485|         STATS['zr_try'] += 1
 486|         t, dist = zr_readout(x, th0, rho, Mrel) if USE_ZR else (None, F(-1))
 487|         b1 = Mrel[0]; h1 = max(map(abs, b1))
 488|         if t is not None:
 489|             STATS['zr_fire'] += 1
 490|             assert M.ok_closed(u, t.numerator, t.denominator) and check6(u, t.numerator, t.denominator)
 491|             log.append('rank %d: ZR readout fired (dist %.3g < rho=1/%d), t=%d/%d' % (r, float(dist), rho.denominator, t.numerator, t.denominator))
 492|             return t.numerator, t.denominator, 'ZR'
 493|         STATS['zr_fail'] += 1; STATS['zr_fail_ratio'].append(float(rho * sum(map(abs, b1))))
 494|         if USE_ZR:
 495|             fc = fail_check('chain', tuple(u), x, r, th0, rho, L, Mrel)
 496|             log.append('rank %d: UMN-r rho=1/%d (tau=%d); ZR failed (dist %.3g); shortest reduced relation |b1|_inf=%d, rho|b1|_1=%.3g; '
 497|                        'FAILCHK rel=%d basis(signed cond)=%d bound(%s)=%d'
 498|                        % (r, rho.denominator, tau, float(dist), h1, float(rho * sum(map(abs, b1))), fc['rel'], fc['basis_signed'],
 499|                           fc['bound_txt'], fc['bound']))
 500|             if not fc['bound']:
 501|                 raise ZRBound('rank %d ZR failure with |b1|_inf=%d outside %s' % (r, h1, fc['bound_txt']))
 502|         else:
 503|             tz, _ = zr_readout(x, th0, rho, Mrel); Bs, _ = lll34(x); ts, _ = zr_readout(x, th0, rho, Bs)   # diagnostic only
 504|             NOZR.append(dict(u=tuple(u), r=r, L=L, h=h1, bound=(h1 < 130 * L if r == 4 else h1 <= 30 * L),
 505|                              zr_close=int(tz is not None), s_close=int(ts is not None)))
 506|             log.append('rank %d: UMN-r rho=1/%d (tau=%d); ZR not run (sample-signed); shortest reduced relation |b1|_inf=%d, rho|b1|_1=%.3g'
 507|                        % (r, rho.denominator, tau, h1, float(rho * sum(map(abs, b1)))))
 508|         ok146, _r146 = Z.failure_ok(r, rho, b1)                    # Q161: frozen zrd4.chain_noscan L146 guard
 509|         assert ok146, ('frozen zrd4 L146 failure_ok violated before local C3', r, tuple(u), tuple(b1))
 510|         L146CHK[r] += 1
 511|         x_old, A_old = list(x), [list(rw) for rw in A]
 512|         c = list(b1); g = 0
 513|         for z in c: g = gcd(g, z)
 514|         c = [z // g for z in c]
 515|         B = M.int_kernel([c], r); Bm = [[B[q][i] for q in range(r - 1)] for i in range(r)]
 516|         A = [[sum(A[row][i] * Bm[i][q] for i in range(r)) for q in range(r - 1)] for row in range(n)]
 517|         x = solve(A, u); r -= 1; STATS['descents'] += 1
 518|         g = 0
 519|         for z in x: g = gcd(g, z)
 520|         assert g == 1 and all(any(rw) for rw in A) and M.rank_exact(A) == r
 521|         drop = (g == 1 and all(any(rw) for rw in A) and M.rank_exact(A) == r and [dot(rw, x) for rw in A] == list(u)
 522|                 and gcd(*c) == 1 and dot(c, x_old) == 0)
 523|         if USE_ZR: FCHK[-1]['drop'] = int(drop)
 524|     how, a_, D_, L = certify2(u, A, x)
 525|     log.append('rank 2: %s witness %d/%d (L=%d |x|_1=%d 15L=%d)' % (how, a_, D_, L, abs(x[0]) + abs(x[1]), 15 * L))
 526|     return a_, D_, how
 527| 
 528| # ---------------- dispatch for every dim L ----------------
 529| def handle(u, cl):
 530|     lv = cl['lifts']; d = cl['dimL']; log = []
 531|     if d == 0: raise AssertionError('E0(6) violated: %s' % u)
 532|     if d == 4:
 533|         g = 0
 534|         for v in u: g = gcd(g, v)
 535|         assert sum(v * v for v in u) // (g * g) <= K1BOUND ** 4                   # K1(6): ||g||_2 <= 634^2
 536|         Bl = M.basis_rows(lv); assert len(Bl) == 4
 537|         three = Bl[:R12DROP]; assert len(three) == 3 and M.rank_exact(three) == 3          # Q137: delete Bl[3] only
 538|         Kk = M.int_kernel(three, n); A = [[Kk[q][i] for q in range(2)] for i in range(n)]; x = solve(A, u)
 539|         assert M.rank_exact(A) == 2 and [dot(rw, x) for rw in A] == list(u)
 540|         how, a_, D_, L = certify2(u, A, x)
 541|         assert M.ok_closed(u, a_, D_)
 542|         R12REC.append((tuple(u), [tuple(b) for b in Bl], R12DROP, tuple(Bl[R12DROP]), M.rank_exact(A), how, a_, D_))
 543|         _t = os.environ.get('Q137_R12TSV')
 544|         if _t:
 545|             with open(_t, 'a') as f:
 546|                 f.write('%s\t%s\t%d\t%s\t%d\t%s\t%d\t%d\n' % (','.join(map(str, u)), ';'.join(','.join(map(str, b)) for b in Bl),
 547|                         R12DROP, ','.join(map(str, Bl[R12DROP])), M.rank_exact(A), how, a_, D_))
 548|         log.append('dim 4: K1 ok (|g|^2=%d <= 634^4); R12 single drop (canonical order, drop=%d last): %s witness %d/%d'
 549|                    % (sum(v * v for v in u) // (g * g), R12DROP, how, a_, D_))
 550|         return log, how
 551|     Bl = M.basis_rows(lv); r = n - d
 552|     Kk = M.int_kernel(Bl, n); A = [[Kk[q][i] for q in range(r)] for i in range(n)]; x = solve(A, u)
 553|     a_, D_, how = chain(u, A, x, log)
 554|     assert M.ok_closed(u, a_, D_) and check6(u, a_, D_)
 555|     return log, how
 556| 
 557| def sample(seed, per):
 558|     rng = random.Random(seed); out = {}; e0n = 0
 559|     for target in (4, 3, 2, 1):
 560|         r = n - target; got = tries = 0
```

## umn.py（冻结 q052）  L1–L53（SHA-256 e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0）
```python
   1| """TEST of Theorem UMN (UM(N) <= LRC(N-1)) on random and boxed row sets.
   2| Construction: sort row directions by angle in [0, pi); take the two smallest consecutive lines, representatives a, b with
   3| those angles; m = a + b; w = primitive integer normal of m; v_k = l_k . w (all nonzero, |v_a| = |v_b|).
   4| Then find t = c/D with (N-1)*min(c v mod D, D - c v mod D) >= D for every v (closed 1/(N-1); exists by LRC(N-1)),
   5| by exhaustive search over D = 1, 2, ... (TEST stand-in for the signed selector), and check STRICT N*min(...) > D for all rows.
   6| usage: umn.py N COUNT ENTRYMAX SEED"""
   7| import sys, random, math
   8| from fractions import Fraction as F
   9| def det(a, b): return a[0] * b[1] - a[1] * b[0]
  10| def construct(S):
  11|     reps = []
  12|     for l in S:
  13|         a = l if (l[1] > 0 or (l[1] == 0 and l[0] > 0)) else (-l[0], -l[1])
  14|         reps.append((math.atan2(a[1], a[0]), a))
  15|     # distinct lines, exact comparison by cross product
  16|     lines = []
  17|     for ang, a in sorted(reps):
  18|         if not lines or det(lines[-1], a) != 0:
  19|             lines.append(a)
  20|     assert len(lines) >= 2
  21|     a, b = lines[0], lines[1]
  22|     m = (a[0] + b[0], a[1] + b[1])
  23|     assert all(det(m, l) != 0 for l in S), 'consecutive-lines lemma violated'
  24|     g = math.gcd(abs(m[0]), abs(m[1])); w = (-m[1] // g, m[0] // g)
  25|     v = [l[0] * w[0] + l[1] * w[1] for l in S]
  26|     assert all(x != 0 for x in v)
  27|     return w, v
  28| def lrc_time(vals, n):
  29|     vals = sorted(set(abs(x) for x in vals))
  30|     D = 1
  31|     while True:
  32|         D += 1
  33|         for c in range(1, D):
  34|             if all(n * min(c * x % D, D - c * x % D) >= D for x in vals):
  35|                 return c, D
  36| def run(N, count, E, seed):
  37|     rng = random.Random(seed); done = 0; maxD = 0; distinct_hist = {}
  38|     while done < count:
  39|         S = []
  40|         while len(S) < N - 1:
  41|             l = (rng.randint(-E, E), rng.randint(-E, E))
  42|             if l == (0, 0) or any(l == s or l == (-s[0], -s[1]) for s in S): continue
  43|             S.append(l)
  44|         if all(det(S[0], s) == 0 for s in S[1:]): continue
  45|         w, v = construct(S)
  46|         k = len(set(abs(x) for x in v)); distinct_hist[k] = distinct_hist.get(k, 0) + 1
  47|         c, D = lrc_time(v, N - 1)
  48|         assert all(N * min(c * x % D, D - c * x % D) > D for x in v), ('not strict', S)
  49|         maxD = max(maxD, D); done += 1
  50|     print('UMN N=%d rows=%d random sets=%d entries<=%d: construction valid, strict point t*w found for all; '
  51|           'distinct |v| counts=%s; max D=%d' % (N, N - 1, count, E, dict(sorted(distinct_hist.items())), maxD))
  52| if __name__ == '__main__':
  53|     run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
```

## cl7chain_v4/dispatch7.py  L1–L57（SHA-256 8b43b6158c88bd0d599988394f62202f3aea2920b162acceb5be9c4be0b166d4）
```python
   1| """PT019-Q130 (Hesper) dispatch7.py -- CL7 dispatch from u (Q116-A00 sec. 2; Q128-A00 sec. 5; routing per Q048-A00 sec. 3).
   2|   dispatch7(u):  domain check (six speeds, positive, strictly increasing, gcd 1) -> E7 (g7.entry) -> all 15 exact not-(d)
   3|                  (g7.d_fails_all) -> lv = g7.lifts(u), d = dim L = g7.rank(lv) -> route:
   4|      d = 0      E0(7) (Q048-A00 sec. 3: excluded on the domain) -> raise E0Violation (never silently passed)
   5|      d = 1,2,3  saturated kernel A = int_kernel(basis_rows(lv)) (6 x (6-d)), x = chain6.solve -> g2cl7.chain_zr (G(7)-r + CL7:
   6|                 ZR levels via g1.relation_basis5 / zrd4, C3, rank-2 end threefcl7.certify) -- same construction as g2cl7.mode_chain
   7|      d = 4      frozen Lemma G(7) reader g7.dispatch(u) (HNF rank-2 Lambda, saturation asserted) -> threefcl7.certify (Q042 rank-2
   8|                 chain: LR2-SQ above 21L, R7 table at / below)
   9|      d = 5      K1(7) + R12 single deletion threefcl7.reduce12(u, lv) (last basis row) -> threefcl7.certify
  10|      other      DomainError7 (dim L <= 5 always since lifts lie in u^perp; guard only)
  11|   Every exit: 7.14 closed integer acceptance 0 < a < D and 7 min ||a u_l / D|| * D >= D recomputed here.
  12|   Returns dict(dim, route, how, a, D, eq) with eq = (7 * min == D) (equality exit).  TEST harness."""
  13| import sys, os
  14| sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
  15| import dom7 as DOM
  16| import g2cl7 as G, threefcl7 as T, d4cl7 as D4
  17| import g7, chain6 as C6
  18| from dom7 import DomainError7
  19| 
  20| class E0Violation(AssertionError):
  21|     """dim L(u) = 0 on the CL7 domain (would contradict E0(7), Q048-A00 sec. 3)"""
  22| 
  23| ROUTE = {1: 'G2.chain_zr', 2: 'G2.chain_zr', 3: 'G2.chain_zr', 4: 'g7.dispatch+certify', 5: 'K1+reduce12+certify'}
  24| 
  25| def dimL(u):
  26|     lv = g7.lifts(u); return lv, (g7.rank(list(lv)) if lv else 0)
  27| 
  28| def minsafe(u, a, D): return min(min(a * v % D, D - a * v % D) for v in u)
  29| 
  30| def dispatch7(u, log=None):
  31|     if log is None: log = []
  32|     DOM.check_u(u, 'dispatch7')
  33|     u = list(u)
  34|     if not g7.entry(u): raise DomainError7('dispatch7: E7 false (u not in the CL7 residual domain)')
  35|     if not g7.d_fails_all(u): raise DomainError7('dispatch7: some (d) holds (u not in the CL7 residual domain)')
  36|     lv, d = dimL(u)
  37|     if d == 0:
  38|         raise E0Violation('E0(7) violated: dim L = 0 for %s' % u)
  39|     if d in (1, 2, 3):
  40|         r = 6 - d; Bl = g7.basis_rows(list(lv)); K = g7.int_kernel(Bl, 6)
  41|         A = [[K[q][i] for q in range(r)] for i in range(6)]; x = C6.solve(A, u)
  42|         a_, D_, how = G.chain_zr(u, A, x, log)
  43|     elif d == 4:
  44|         dd = g7.dispatch(u); assert dd is not None
  45|         A = [tuple(rw) for rw in dd['A']]; x = tuple(dd['x'])
  46|         how, a_, D_, L = T.certify(u, A, x)
  47|         log.append('dim 4: G(7) HNF A=%s x=%s -> rank 2: %s %d/%d (|x|_1=%d, 21L=%d)' % (A, x, how, a_, D_, abs(x[0]) + abs(x[1]), 21 * L))
  48|     elif d == 5:
  49|         A, x, key = T.reduce12(u, lv)
  50|         how, a_, D_, L = T.certify(u, A, x)
  51|         log.append("dim 5: K1 ok, R12 single drop (last) A'=%s x'=%s -> rank 2: %s %d/%d (|x'|_1=%d, 21L'=%d)" % (
  52|             A, x, how, a_, D_, abs(x[0]) + abs(x[1]), 21 * L))
  53|     else:
  54|         raise DomainError7('dispatch7: dim L = %d outside 0..5' % d)
  55|     assert D4.ok(u, a_, D_), ('7.14 closed acceptance failed', u, a_, D_)
  56|     m = minsafe(u, a_, D_)
  57|     return dict(dim=d, route=ROUTE[d], how=how, a=a_, D=D_, eq=(7 * m == D_), log=log)
```

## cl7chain_v4/threefcl7.py  L1–L91（SHA-256 9f7f23c557045704824a3fce0c9b2bdc2d87d685a8f770f0dc6aa36a9dca5802）
```python
   1| """PT019-Q130 (Hesper) threefcl7.py v3 = Q126 v2 (8f36d1ba...) with R12 = fixed single deletion (canonical
   2| basis_rows order, last row; Q116-A00 sec. 2), the K1(7) norm assertion (Q046-A00 sec. 1) and CL7 domain checks (dom7) at the
   3| reduce12 / certify entries; check() runs one deletion. TEST harness.  --- Q126 docstring follows ---
   4| PT019-Q126 (Hesper) threefcl7.py v2 = Q111 threefcl7.py (e3bded5f...) with the below-threshold witness call d4.witness(u, A, x)
   5| (R7, d4cl7 v2). TEST harness.  --- Q111 docstring follows ---
   6| PT019-Q111 (Hesper) threefcl7.py = Q058 threef.py (71737f81...) with the rank-2 UMN centre on the REAL CL7.a49_select
   7| through the W6 adapter (cl7bind.w6_time: |v|, dedupe, /gcd, pad, sort; t = t'/g; out of domain -> A49Domain, fail closed);
   8| d4 -> d4cl7 (C45 fallback). TEST harness.  --- original docstring follows ---
   9| PT019-Q043 (Opus): 3f (N = 7, dim L = 5) membership and the rank-one -> rank-two reduction (Lemma R12).
  10| For u with dim L(u) = 5: take 4 independent lifts (height-first) -> L' (dim 4, V-spanned, key in K_th(7)) -> saturated rank-2
  11| Lambda' = L'^perp cap Z^6 containing u -> u = A' x'.  Then the signed rank-2 machinery applies: UMN centre (t from a closed
  12| 1/6 time for the <= 5 distinct |l.w|; exhaustive search stands in for A49-T01), rho' = 1/(42 L'), LR2-SQ if |x'|_1 > 21 L',
  13| else x' is in the finite domain F_{A'} and gets a pair-denominator / scan witness (stand-in for C45).  Integer acceptance.
  14| usage: threef.py check u1,..,u6 [...]   |  threef.py list FILE COUNT SEED   (random sample of a candidate list)"""
  15| import sys, os, ast, random, itertools
  16| from fractions import Fraction as F
  17| from math import gcd, floor
  18| sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
  19| sys.path.insert(1, '/workspace/work/pt019/q029/q099/frozen/q058')   # Q111: frozen Q058 modules (read-only)
  20| import g7, umn, cl7bind as CLB
  21| import d4cl7 as d4   # Q111: rebound copy
  22| import dom7 as DOM   # Q130: domain checks
  23| 
  24| K1NORM = 4 * g7.H ** 2 + g7.HI ** 2 + g7.HN ** 2          # Q130: 4*4^2 + 23^2 + 19^2 = 954 (Q046-A00 sec. 1)
  25| assert K1NORM == 954
  26| R12DROP = 4                                               # Q130: canonical order (g7.basis_rows sort key), last row
  27| R12CALLS = []                                             # Q130: one entry per reduce12 call (u, drop) -- audit
  28| def reduce12(u, lv, drop=None):
  29|     assert drop is None, 'Q130: R12 is a fixed single deletion (last row); the drop argument is retired'
  30|     DOM.check_u(u, 'reduce12')
  31|     g = 0
  32|     for v in u: g = gcd(g, v)
  33|     assert sum((v // g) ** 2 for v in u) <= K1NORM ** 5, ('K1(7) violated', u)   # K1: ||u/g||_2 <= 954^(5/2), exact squares
  34|     B = g7.basis_rows(list(lv)); assert len(B) == 5
  35|     R12CALLS.append((tuple(u), R12DROP))
  36|     four = B[:R12DROP]                                    # Q130: single deletion of B[4]; no other deletion is computed
  37|     assert g7.rank(four) == 4
  38|     ker = g7.int_kernel(four, 6); Hb = g7.hnf2(ker); A = [(Hb[0][l], Hb[1][l]) for l in range(6)]
  39|     for i, j in itertools.combinations(range(6), 2):
  40|         D = A[i][0] * A[j][1] - A[i][1] * A[j][0]
  41|         if D:
  42|             s = F(u[i] * A[j][1] - u[j] * A[i][1], D); p = F(A[i][0] * u[j] - A[j][0] * u[i], D); break
  43|     assert s.denominator == 1 and p.denominator == 1; x = (int(s), int(p))
  44|     assert [a * x[0] + b * x[1] for a, b in A] == u
  45|     DOM.check_Ax(u, A, x, 2, 'reduce12.out', True)
  46|     return A, x, g7.key_L(four)
  47| 
  48| def certify(u, A, x):
  49|     DOM.check_Ax(u, A, x, 2, 'certify', False)          # Q130: entry domain check (gcd(u) not required here, see dom7)
  50|     w, v = umn.construct(A); t = CLB.w6_time(v, 'certify'); th = (t * w[0], t * w[1])   # Q111: W6 adapter + real CL7.a49_select
  51|     L = max(abs(a) + abs(b) for a, b in A); rho = F(1, 42 * L)
  52|     assert all(rho * (abs(a) + abs(b)) <= d4.nrm(a * th[0] + b * th[1]) - F(1, 7) for a, b in A)
  53|     if abs(x[0]) + abs(x[1]) > 21 * L:
  54|         tt = d4.lr2sq(th, rho, x[0], x[1]); a_, D_ = tt.numerator, tt.denominator; how = 'LR2-SQ'
  55|     else:
  56|         a_, D_ = d4.witness(u, A, x); how = 'table'   # Q126: R7 (no scan, no C45)
  57|     assert d4.ok(u, a_, D_)
  58|     return how, a_, D_, L
  59| 
  60| def check(u, verbose=True):
  61|     u = sorted(u); lv = g7.lifts(u); r = g7.rank(list(lv)) if lv else 0
  62|     e = g7.entry(u); dfail = g7.d_fails_all(u) if e else None
  63|     out = dict(u=u, dimL=r, E7=e, dfail=dfail)
  64|     if r == 5:
  65|         A, x, key = reduce12(u, lv)                      # Q130: R12 single deletion (was: five drops, best ratio)
  66|         how, a_, D_, L = certify(u, A, x)
  67|         best = (F(abs(x[0]) + abs(x[1]), 21 * L), R12DROP, A, x, how, a_, D_)
  68|         out.update(best=best)
  69|         if verbose:
  70|             print('u=%s dimL=5 E7=%s all(d)fail=%s | R12 single drop (last): |x\'|_1/(21L\')=%s via %s, A\'=%s, x\'=%s, witness %d/%d' % (
  71|                 u, e, dfail, best[0], best[4], best[2], best[3], best[5], best[6]), flush=True)
  72|     elif verbose:
  73|         print('u=%s dimL=%d E7=%s all(d)fail=%s' % (u, r, e, dfail))
  74|     return out
  75| 
  76| if __name__ == '__main__':
  77|     a = sys.argv[1:]
  78|     if a[0] == 'check':
  79|         for s in a[1:]: check(list(map(int, s.split(','))))
  80|     elif a[0] == 'list':
  81|         U = [tuple(map(int, l.split()[1:7])) for l in open(a[1]) if l.startswith('U')]
  82|         rng = random.Random(int(a[3])); pick = rng.sample(U, int(a[2]))
  83|         inR = lr = tab = 0
  84|         for u in pick:
  85|             o = check(list(u), verbose=False)
  86|             assert o['dimL'] == 5
  87|             if o['E7'] and o['dfail']: inR += 1
  88|             if o['best'][4] == 'LR2-SQ': lr += 1
  89|             else: tab += 1
  90|         print('PROFILE-1 sample %d of %d: dim L = 5 all; in R7 (E7 and all 15 (d) fail) %d; reduction R12 certified all '
  91|               '(best drop: LR2-SQ %d, finite table %d)' % (len(pick), len(U), inR, lr, tab))
```

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
