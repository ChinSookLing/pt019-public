"""PT019-Q251 (Hesper, A03) k251.py -- source-level entry-width binding table for every R2 / B5 / B7 call site that enters the
relation kernel (m2_first.int_kernel on one row [x]), per Q223 initial dim / current rank / dispatch path, plus the replay
cross-check against the Q246 per-call records.  Deterministic, stdlib only, WEB OFF.  Reads frozen files, never writes them.
usage: python3 -I k251.py REPO OUTDIR
  REPO   = clone of pt019-archive (reads 02-m2/q029/{q178,q210,q132,srczip/Q058,q172,q173,q246,q223})
  OUTDIR = new directory; writes bind251.tsv, dpath251.tsv, cite251.tsv, xcheck251.tsv, xmax251.tsv, sum251.txt
Width conventions (CP04 alignment): bitlen(n) = floor(log2 n) + 1 for n >= 1;  cl2(n) = (n-1).bit_length() = ceil(log2 n).
Formulas (all symbolic in b = bitlen(max|u|), d = d_path = CP02 x_bits_offset_from_b of the (N, dim, r) layer):
  s_x  <= b + d                                   Cramer on solve() output (exact, integer, A x = u), CP02 A cap
  l    <= s_x + cl2(r)                            l = bitlen(alpha), alpha = sum|x_i| < r 2^{s_x}
  s_E  <= 3 l + 1 <= 3b + 3d + 3 cl2(r) + 1       Q240-A00 sec 4 (single-row IE, w_U <= 3l+1), kernel rows = U columns
  T_IE <= (l+1) + (l+1) + (floor(l log2 3)+1) <= 4l + 3     Q192 raw-product envelope (alpha+1) 2 alpha 3^l
  s_R  <= s_x + c_R                               reduced basis of the saturated lattice x^perp (det <= ||x||_2):
        r=3 Lagrange-reduced: |b2| <= (2/sqrt3) det  -> c_R = 1 ; r=4 LLL(3/4): max|b_i| <= 2^{k(k-1)/4} det -> c_R = 3 ;
        r=5 LLL(3/4): c_R = 5   (c_R = least c with 4^c >= 2^{k(k-1)/2} * r, Lagrange: 4^c >= (4/3) * 3)
"""
import sys, os, csv, io, hashlib, zipfile, math
REPO, OUT = sys.argv[1:3]
assert sys.flags.optimize == 0 and sys.version_info[:3] == (3, 12, 16), sys.version
Q = os.path.join(REPO, '02-m2', 'q029')
os.makedirs(OUT, exist_ok=False)
sha = lambda b: hashlib.sha256(b).hexdigest()
rb = lambda p: open(os.path.join(Q, p), 'rb').read()
cl2 = lambda n: (n - 1).bit_length()
bits = lambda n: abs(n).bit_length()

# ---------------- 1. pins ----------------
PINS = [
    ('chain6_v10', 'q178/chain6_v10.py', '33ab17e79e666543dcdce9a5928b38540bc546a7b74b5d80d7006d7f38bf7f60'),
    ('m2_first', 'srczip/Q058/A/q058/m2_first.py', 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'),
    ('zrd4', 'srczip/Q058/A/q058/zrd4.py', '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011'),
    ('g1', 'srczip/Q058/A/q058/g1.py', 'e6ade9a2fe7009ccfb70054376abde31dbfc1444083295915b824ebe49340b17'),
    ('chain6_frozen', 'srczip/Q058/A/q058/chain6.py', '53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53'),
    ('g2cl7_v4', 'q210/g2cl7_v4.py', 'e87706427e75f15974c24b83238ec016488927589e601eea8526751cf5eceebb'),
    ('g2cl7_frozen', 'q132/cl7chain_v4/g2cl7.py', '9c0c4d1b6487846772f5df5936d14fdffd059c5df365e1183c36f42b7a0f58fe'),
    ('dispatch7', 'q132/cl7chain_v4/dispatch7.py', '8b43b6158c88bd0d599988394f62202f3aea2920b162acceb5be9c4be0b166d4'),
    ('umn_v2', 'q172/a02/umn_v2.py', '60cd0040e8d1a97d8aa75a18e0341fa818f6c3f9b90189d20591649c5abc7824'),
    ('cp02_zip', 'q173/gptc-cp02/PT019-Q173-GPT-C-CP02.zip', None),
]
pin_rows = []
for tag, p, h in PINS:
    hh = sha(rb(p))
    if h: assert hh == h, (tag, hh)
    pin_rows.append((tag, p, hh))
Z = zipfile.ZipFile(os.path.join(Q, 'q173/gptc-cp02/PT019-Q173-GPT-C-CP02.zip'))
FHL_B = Z.read('PT019-Q173-GPT-C-CP02/family_height_layers.tsv')
assert sha(FHL_B) == '749cf690d42754dc02dec6e90fae6180e02510768c5576b9273720674e43c605'
pin_rows.append(('cp02_family_height_layers', 'cp02_zip!PT019-Q173-GPT-C-CP02/family_height_layers.tsv', sha(FHL_B)))
FHL = list(csv.DictReader(io.StringIO(FHL_B.decode()), delimiter='\t'))

# ---------------- 2. cited lines (asserted text) ----------------
SRC = {t: rb(p).decode().split('\n') for t, p, _ in PINS if p.endswith('.py')}
CITE = [  # (key, file tag, line, substring that must occur on that line, role)
    ('C6.solve.assert_int', 'chain6_v10', 216, 'assert all(v.denominator == 1 for v in x)', 'x integer'),
    ('C6.solve.assert_Ax', 'chain6_v10', 217, 'assert [dot(A[i], x) for i in range(len(A))] == list(u)', 'A x = u exactly'),
    ('C6.solve.rank', 'chain6_v10', 214, 'assert len(piv) == r', 'A full column rank r'),
    ('C6.entry.dim1-3', 'chain6_v10', 591, 'Kk = M.int_kernel(Bl, n); A = [[Kk[q][i] for q in range(r)] for i in range(n)]; x = solve(A, u)', 'entry x (dim 1-3)'),
    ('C6.entry.dim4', 'chain6_v10', 577, 'x = solve(A, u)', 'dim 4 entry (rank 2, no relation kernel)'),
    ('C6.chain.R2', 'chain6_v10', 522, 'Mrel = relation_basis(x)', 'R2 call per rank r>=3'),
    ('C6.relbasis.zrd4', 'chain6_v10', 345, 'Z.relation_basis(list(x))', 'R2 -> zrd4.relation_basis'),
    ('C6.relbasis.D1', 'chain6_v10', 347, 'P = reduced_relations(x)', 'D1 diag (PT019_DIAG_PW=1)'),
    ('C6.D1.kernel', 'chain6_v10', 323, 'M.int_kernel([list(x)], len(x))', 'D1 relation kernel'),
    ('C6.D1.shrink', 'chain6_v10', 333, 'if n2(c) < n2(E[i]): E[i] = c; changed = True', 'D1 replaces only by a shorter vector'),
    ('C6.relbasis.r2', 'chain6_v10', 351, 'M.int_kernel([list(x)], 2)', 'r=2 relation kernel (zr_stress only)'),
    ('C6.chain.B5', 'chain6_v10', 533, "fc = fail_check('chain', tuple(u), x, r, th0, rho, L, Mrel)", 'B5 (USE_ZR True, ZR failed)'),
    ('C6.fail_check.lll34', 'chain6_v10', 456, 'Bs, sw = lll34(x)', 'B5 -> lll34'),
    ('C6.chain.B7', 'chain6_v10', 541, 'Bs, _ = lll34(x)', 'B7 (USE_ZR False, diagnostic)'),
    ('C6.lll34.L424', 'chain6_v10', 424, 'Bs = [list(e) for e in M.int_kernel([list(x)], len(x))]', 'L424 relation kernel'),
    ('C6.lll34.delta', 'chain6_v10', 425, 'delta = F(1) if len(Bs) == 2 else F(3, 4)', 'lll34 delta (Lagrange for 2 vectors)'),
    ('C6.lll34.size', 'chain6_v10', 428, 'q = floor(mu[k][j] + F(1, 2))', 'lll34 nearest-integer size reduction'),
    ('C6.lll34.lovasz', 'chain6_v10', 431, 'if D2[k] >= (delta - mu[k][k - 1] ** 2) * D2[k - 1]: k += 1', 'lll34 exit condition'),
    ('C6.C3.solve', 'chain6_v10', 555, 'x = solve(A, u); r -= 1', 'x after C3 descent'),
    ('C6.C3.prim', 'chain6_v10', 558, 'assert g == 1 and all(any(rw) for rw in A) and M.rank_exact(A) == r', 'C3: x primitive, rank r'),
    ('C6.C3.kernel', 'chain6_v10', 553, 'B = M.int_kernel([c], r)', 'C3 kernel (NOT relation kernel; excluded)'),
    ('C6.stress.sc', 'chain6_v10', 735, 'sc = 10 ** rng.randint(1, 5)', 'stress x scale <= 10^5 < 2^17'),
    ('C6.stress.x', 'chain6_v10', 736, 'x = [rng.randint(-sc, sc) for _ in range(r)]', 'stress x'),
    ('C6.stress.R2', 'chain6_v10', 742, 'Mrel = relation_basis(x)', 'stress R2'),
    ('C6.stress.B5', 'chain6_v10', 747, "fail_check('stress', tuple(u), x, r, th0, rho, L, Mrel)", 'B5-stress'),
    ('C6.flag', 'chain6_v10', 756, "if a[0] == 'sample-signed': USE_ZR = False", 'diagnostic config switch'),
    ('M2F.int_kernel', 'm2_first', 127, 'def int_kernel(rows, m):', 'single-row IE'),
    ('M2F.unimodular', 'm2_first', 149, 'row[c] -= q * row[piv_col]', 'unimodular column update (A and U)'),
    ('M2F.swap', 'm2_first', 142, 'row[piv_col], row[c0] = row[c0], row[piv_col]', 'column swap'),
    ('M2F.ker', 'm2_first', 156, 'ker = [[U[i][c] for i in range(m)] for c in range(piv_col, m)]', 'kernel rows = columns of U (saturated)'),
    ('Z.relbasis.kernel', 'zrd4', 74, 'E = M.int_kernel([list(x)], len(x))', 'R2 relation kernel'),
    ('Z.relbasis.lagrange', 'zrd4', 75, 'if len(x) == 3: R = lagrange(*E)', 'r=3 Lagrange'),
    ('Z.relbasis.lll', 'zrd4', 77, 'R, _, _ = lll(E); ok, _, _ = is_lll(R); assert ok', 'r=4 LLL asserted'),
    ('Z.lagrange.assert', 'zrd4', 69, 'assert 2 * abs(dot(b1, b2)) <= n2(b1) <= n2(b2)', 'Lagrange-reduced asserted'),
    ('Z.lagrange.step', 'zrd4', 66, 'b2 = [a - q * c for a, c in zip(b2, b1)]', 'nearest-integer step (norm non-increasing)'),
    ('Z.is_lll.size', 'zrd4', 57, 'size = all(abs(mu[i][j]) <= F(1, 2)', 'is_lll size condition'),
    ('G1.rb5.kernel', 'g1', 28, 'E = M.int_kernel([list(x)], 5); R, sw, phi0 = Z.lll(E)', 'CL7 r=5 relation kernel'),
    ('G1.rb5.lll', 'g1', 29, 'ok, mu, D = Z.is_lll(R); assert ok', 'r=5 LLL asserted'),
    ('G1.rb5.det', 'g1', 31, 'Z.gram_dets(R)[-1] == n2(x)', 'r=5 det^2 = ||x||^2 asserted'),
    ('G2v4.rel_basis', 'g2cl7_v4', 87, 'return G1.relation_basis5(x)[0] if len(x) == 5 else Z.relation_basis(x)', 'CL7 R2 dispatch'),
    ('G2v4.chain.R2', 'g2cl7_v4', 103, 'R = rel_basis(x)', 'CL7 R2 call per rank r>=3'),
    ('G2v4.C3.kernel', 'g2cl7_v4', 116, 'B = M.int_kernel([b1], r)', 'CL7 C3 kernel (excluded)'),
    ('G2v4.C3.solve', 'g2cl7_v4', 118, 'x = C6.solve(A, u); r -= 1', 'CL7 x after C3'),
    ('G2v4.C3.prim', 'g2cl7_v4', 121, 'assert g == 1 and all(any(rw) for rw in A) and M.rank_exact(A) == r', 'CL7 C3: x primitive, rank r'),
    ('G2fz.chain.R2', 'g2cl7_frozen', 97, 'R = rel_basis(x)', 'frozen cl7chain_v4 line (= v4 L103 - 6)'),
    ('D7.entry', 'dispatch7', 41, 'x = C6.solve(A, u)', 'CL7 entry x (dim 1-3)'),
    ('D7.chain', 'dispatch7', 42, 'G.chain_zr(u, A, x, log)', 'CL7 entry -> chain_zr'),
    ('C6fz.solve.assert_int', 'chain6_frozen', 47, 'assert all(v.denominator == 1 for v in x)', 'CL7 solve: x integer'),
    ('C6fz.solve.assert_Ax', 'chain6_frozen', 48, 'assert [dot(A[i], x) for i in range(len(A))] == list(u)', 'CL7 solve: A x = u'),
]
cite_rows = []
for key, tag, ln, sub, role in CITE:
    txt = SRC[tag][ln - 1]
    assert sub in txt, (key, tag, ln, txt)
    cite_rows.append((key, tag, ln, role, txt.strip()))
CITED = {k: '%s:%d' % (t, l) for k, t, l, _, _ in CITE}

# ---------------- 3. d_path recomputed (CP02 recalc.py logic, LH profile) and checked against the pinned table ----------------
def kernel_U(a, R):
    U = 1
    for j in range(1, R + 1):
        v0 = a * U; h = bits(v0); U = 2 * v0 * 3 ** h * U
    return U
CRATE = {(6, 4): 130, (6, 3): 30, (7, 5): 336, (7, 4): 182, (7, 3): 42}
DP = {}
dp_rows = []
for N in (6, 7):
    m = N - 1; H = 4; hn = H * (m - 1) - 1; alpha = (m - 1) * H + 2 * hn
    for d in range(1, m):
        R = min(d, m - 2); r0 = m - R
        if N == 7 and d >= 4: continue          # HNF routes 7.4 / 7.5: rank 2 at entry, no relation kernel
        if N == 6 and d == 4: continue          # R12 route: rank 2 at entry, no relation kernel
        vA = kernel_U(alpha, R)
        for rr in range(r0, 1, -1):
            xoff = cl2(math.factorial(rr) * vA ** (rr - 1)); DP[N, d, rr] = (r0, bits(vA), xoff)
            ref = next(t for t in FHL if (int(t['N']), int(t['dim_L']), int(t['r'])) == (N, d, rr))
            assert int(ref['A_bits']) == bits(vA) and int(ref['x_bits_offset_from_b']) == xoff, (N, d, rr)
            dp_rows.append((N, d, r0, rr, bits(vA), xoff, ref['status']))
            if rr == 2: break
            c = CRATE[N, rr]; L = rr * vA; H1 = c * L; aa = rr * H1; Ku = 2 * aa * 3 ** bits(aa); vA = rr * vA * Ku
assert DP[6, 1, 4][2] == 53                    # A00 example: CL6 dim1 first rank-4 s_x <= b+53

# ---------------- 4. binding table ----------------
def cR(r):
    k = r - 1
    if r == 3: num, den = 4 * 3, 3          # (4/3) * r, r = 3
    else: num, den = (2 ** (k * (k - 1) // 2)) * r, 1
    c = 0
    while 4 ** c * den < num: c += 1
    return c
assert (cR(3), cR(4), cR(5)) == (1, 3, 5)
def lin(a, c): return ('%db+%d' % (a, c)) if a != 1 else ('b+%d' % c)
SITES6 = {  # site -> (call chain with citations, config, kernel-basis user, reduced-basis producer)
    'R2': ('L522 relation_basis(x) -> L345 -> zrd4.relation_basis -> zrd4:74 int_kernel([x], r)',
           '正常（USE_ZR True 默认）与诊断配置（sample-signed）两者都执行', 'zrd4:75 Lagrange (r=3) / zrd4:77 LLL+is_lll (r=4)'),
    'B5': ('L533 fail_check -> L456 lll34(x) -> L424 int_kernel([x], r)',
           '正常配置（USE_ZR True），仅 ZR 失败时；诊断算术（FCHK）', 'lll34 L425-433（r=3 δ=1 Lagrange，r=4 δ=3/4 LLL；出口条件未断言）'),
    'B7': ('L541 lll34(x) -> L424 int_kernel([x], r)',
           '诊断配置（sample-signed，L756 USE_ZR False）', 'lll34 L425-433（同 B5）'),
    'D1': ('L347 reduced_relations(x) -> L323 int_kernel([x], r)',
           '诊断（仅 PT019_DIAG_PW=1，L346；默认不执行）', 'reduced_relations L324-335（成对缩短，只换更短向量 L333）'),
}
bind = []
HDR = ['row', 'cfg', 'N', 'dim_L', 'initial_rank', 'current_rank_r', 'site', 'call_chain', 'config', 'x_source',
       'A_bits(CP02)', 'd_path', 'cl2_r', 'L424_or_kernel_arg_s_x', 's_x_status', 'kernel_basis_entry_s_E', 's_E_status',
       'reduced_basis_s_R', 's_R_status', 'transient_IE_raw_product', 'transient_reduction', 'transient_status', 'replay', 'row_status']
def add(**kw): bind.append([kw.get(h, '') for h in HDR])
n = 0
for (N, d, r), (r0, ab, dp) in sorted(DP.items(), key=lambda kv: (kv[0][0], kv[0][1], -kv[0][2])):
    if r < 3: continue
    xsrc6 = ('入口 L591 solve（L214/L216/L217 断言）' if r == r0 else 'C3 后 L555 solve（L558 断言本原、秩 r）')
    xsrc7 = ('入口 dispatch7:41 C6.solve（冻结 chain6:47/48 断言）' if r == r0 else 'C3 后 g2cl7_v4:118 C6.solve（L121 断言）')
    sx = lin(1, dp); sE = lin(3, 3 * dp + 3 * cl2(r) + 1); TIE = lin(4, 4 * dp + 4 * cl2(r) + 3)
    sR = lin(1, dp + cR(r))
    sx_st = 'PROOF候选（源引：solve 精确整数解 + Cramer r!·A^{r-1}·2^b；条件：CP02 A 帽 %s）' % (
        'Q160 LH 入口核' if r == r0 else '冻结失败守卫 + C3 成功下降包络')
    sE_st = 'PROOF候选（Q240-A00 §4 条件 PROOF：w_U<=3ℓ+1，ℓ<=s_x+⌈log2 r⌉；核行 = U 的列 m2_first:156）'
    if N == 6:
        for site in ('R2', 'B5', 'B7', 'D1'):
            n += 1
            chain, cfg, red = SITES6[site]
            if site == 'R2':
                sR_st = 'PROOF候选（zrd4:69 断言 Lagrange 约化 / zrd4:77 断言 is_lll；饱和格 det<=||x||）'
                tr = ('r=3：Lagrange 中间向量范数不增（zrd4:66 最近整数步）⇒ 整数基 <= s_E+1，PROOF候选；GSO/Fraction 槽 GAP'
                      if r == 3 else 'r=4：LLL 运行中整数基与 GSO Fraction 槽无源级包络，GAP（Q246 实测 s_during = s_E）')
                tst = 'PROOF候选（IE 原始乘积）；%s' % ('Lagrange 整数中间 PROOF候选；Fraction GAP' if r == 3 else 'LLL 中间 GAP')
            elif site in ('B5', 'B7'):
                sR_st = 'PROOF候选（条件：教科书 LLL/Lagrange 出口不变量；lll34 未断言；rel_valid/signed_conditions 在 B5 只记录不断言）'
                tr = ('r=3：δ=1 最近整数步范数不增 ⇒ 整数基 <= s_E+1，PROOF候选；GSO Fraction GAP'
                      if r == 3 else 'r=4：lll34 运行中整数基与 GSO Fraction 槽无源级包络，GAP（Q246 实测 s_during = s_E）')
                tst = 'PROOF候选（IE 原始乘积）；%s' % ('δ=1 整数中间 PROOF候选；Fraction GAP' if r == 3 else 'LLL 中间 GAP')
            else:
                sR_st = 'PROOF候选（L333 只换更短向量 ⇒ ||E_i|| 不增：s_R <= s_E+⌈log2 r/2⌉）；不给 s_x 型约化界'
                tr = 'c = E_i − qq·E_j（L330 qq 最近整数）：|c| <= 2|E_i|+|E_j|/2 ⇒ <= s_E+⌈log2 r/2⌉+2，PROOF候选；Fraction 比 GAP'
                tst = 'PROOF候选（IE 原始乘积、成对差）；Fraction GAP'
            rep = {'R2': 'TEST：Q246 R2 链上记录（chain6/chain6b/chain6s）', 'B5': 'TEST：Q246 B5 链上（chain6/chain6b）',
                   'B7': 'TEST：Q246 B7（chain6s）', 'D1': 'TEST 缺：Q246 未开 PT019_DIAG_PW（Q223 chain6diag 只有覆盖率）'}[site]
            sRv = sR if site != 'D1' else 's_E+%d' % ((cl2(r) + 1) // 2)
            gap = ('；r=4 运行中宽度 GAP' if (r == 4 and site != 'D1') else '')
            add(row='C6-%d' % n, cfg='CL6 chain6_v10', N=N, dim_L=d, initial_rank=r0, current_rank_r=r, site=site, call_chain=chain,
                config=cfg, x_source=xsrc6, **{'A_bits(CP02)': ab}, d_path=dp, cl2_r=cl2(r), L424_or_kernel_arg_s_x=sx,
                s_x_status=sx_st, kernel_basis_entry_s_E=sE, s_E_status=sE_st, reduced_basis_s_R=sRv, s_R_status=sR_st,
                transient_IE_raw_product=TIE, transient_reduction=tr, transient_status=tst, replay=rep,
                row_status='PROOF候选(源引)+%s%s' % ('TEST(重放)' if site != 'D1' else 'TEST缺', gap))
    else:
        n += 1
        red = 'g1:28-31 LLL+is_lll+det²=||x||² 断言' if r == 5 else ('zrd4:77 LLL+is_lll' if r == 4 else 'zrd4:75 Lagrange（L69 断言）')
        tr = ('Lagrange 中间范数不增 ⇒ 整数基 <= s_E+1，PROOF候选；Fraction GAP' if r == 3
              else 'LLL 运行中整数基与 GSO Fraction 槽无源级包络，GAP')
        add(row='C7-%d' % n, cfg='CL7 cl7chain_v4 / g2cl7_v4', N=N, dim_L=d, initial_rank=r0, current_rank_r=r, site='R2',
            call_chain='g2cl7_v4:103 rel_basis(x) -> L87 -> %s' % ('g1.relation_basis5 -> g1:28 int_kernel([x],5)' if r == 5 else 'zrd4.relation_basis -> zrd4:74 int_kernel([x], r)'),
            config='正常（chain_zr 唯一配置；CL7 无 fail_check/lll34，B5/B7 不存在）', x_source=xsrc7, **{'A_bits(CP02)': ab},
            d_path=dp, cl2_r=cl2(r), L424_or_kernel_arg_s_x=sx, s_x_status=sx_st, kernel_basis_entry_s_E=sE, s_E_status=sE_st,
            reduced_basis_s_R=sR, s_R_status='PROOF候选（%s；饱和格 det<=||x||）' % red, transient_IE_raw_product=TIE,
            transient_reduction=tr, transient_status='PROOF候选（IE 原始乘积）；%s' % ('Fraction GAP' if r == 3 else 'LLL 中间 GAP'),
            replay='TEST 缺：Q246 未覆盖 CL7', row_status='PROOF候选(源引)+TEST缺%s' % ('' if r == 3 else '；运行中宽度 GAP'))
# stress / TEST-only rows (no b; x drawn at L735-736, |x_i| <= 10^5 < 2^17)
for r, site, chain in ((2, 'R2', 'zr_stress L742 relation_basis -> L351 int_kernel([x], 2)'),
                       (3, 'R2', 'zr_stress L742 -> L345 -> zrd4:74'), (4, 'R2', 'zr_stress L742 -> L345 -> zrd4:74'),
                       (3, 'B5', 'zr_stress L747 fail_check -> L456 lll34 -> L424'), (4, 'B5', 'zr_stress L747 fail_check -> L456 lll34 -> L424')):
    n += 1; sx = 17
    add(row='S-%d' % n, cfg='CL6 chain6_v10 zr_stress', N=6, dim_L='-', initial_rank=r, current_rank_r=r, site=site + '-stress',
        call_chain=chain, config='压力（TEST 专用模式，非链上计价站）', x_source='L735-736 随机 x，|x_i|<=10^5（gcd 过滤 L738-739）',
        **{'A_bits(CP02)': '-'}, d_path='-', cl2_r=cl2(r), L424_or_kernel_arg_s_x='<=17', s_x_status='PROOF候选（源引 L735-736：10^5 < 2^17）',
        kernel_basis_entry_s_E='<=%d' % (3 * sx + 3 * cl2(r) + 1), s_E_status='PROOF候选（Q240 式代入 s_x=17）',
        reduced_basis_s_R=('<=%d' % (sx + cR(r)) if r >= 3 else '= s_E（r=2 无约化）'), s_R_status='PROOF候选（同链上行）' if r >= 3 else '-',
        transient_IE_raw_product='<=%d' % (4 * (sx + cl2(r)) + 3), transient_reduction='同链上行', transient_status='同链上行',
        replay='TEST：Q246 zr7/zr8' if r >= 3 else 'TEST 缺（Q246 未插桩 L351）', row_status='PROOF候选(源引)+TEST(压力)' if r >= 3 else 'PROOF候选(源引)+TEST缺')
# non-existent combinations stated explicitly
for cfg, N, d, why in (('CL6 chain6_v10', 6, 3, '初始秩 2：L591 后 _chain 直接 certify2（L562），无关系核'),
                       ('CL6 chain6_v10', 6, 4, 'R12：L577 秩 2 → certify2，无关系核'),
                       ('CL7 cl7chain_v4', 7, 4, 'g7:172-173 HNF 秩 2，无关系核'), ('CL7 cl7chain_v4', 7, 5, 'threefcl7:38 reduce12 秩 2，无关系核')):
    n += 1
    add(row='X-%d' % n, cfg=cfg, N=N, dim_L=d, initial_rank=2, current_rank_r=2, site='-', call_chain=why, config='-', row_status='不适用（无 R2/B5/B7 站）')
with open(os.path.join(OUT, 'bind251.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(HDR); w.writerows(bind)
with open(os.path.join(OUT, 'dpath251.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['N', 'dim_L', 'initial_rank', 'r', 'A_bits', 'd_path=cl2(r!*A^(r-1))', 'cp02_status'])
    w.writerows(dp_rows)
with open(os.path.join(OUT, 'cite251.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(['key', 'file', 'line', 'role', 'text'])
    w.writerows(cite_rows); w.writerows([('PIN', t, '-', p, h) for t, p, h in pin_rows])

# ---------------- 5. replay cross-check against Q246 per-call records (h1 and h2) ----------------
B_REPLAY = 14        # Q223 width_map.tsv E1: in_u = 14 on chain6 / chain6b / chain6s (max bitlen u)
DMIN = {4: DP[6, 1, 4][2], 3: min(DP[6, 1, 3][2], DP[6, 2, 3][2])}
JOBS = ['chain6', 'chain6b', 'chain6s', 'zr7', 'zr8']
H = {}
for h in ('h1', 'h2'):
    for j in JOBS:
        H[h, j] = rb('q246/runs/%s/%s.tsv' % (h, j))
for j in JOBS: assert H['h1', j] == H['h2', j], j
hl = dict(l.split()[::-1] for l in rb('q246/hash246_h1.txt').decode().splitlines() if l.strip())
for j in JOBS: assert hl[j + '.tsv'] == sha(H['h1', j]), j
agg = {}
viol = []
for j in JOBS:
    src = 'stress' if j.startswith('zr') else 'chain'
    for t in csv.DictReader(io.StringIO(H['h1', j].decode()), delimiter='\t'):
        site = t['site'].split('-')[0]; r = int(t['r']); sx = int(t['sx']); sE = int(t['sE']); sdur = int(t['sdur'])
        sR = int(t['sR']) if t['sR'] else None; sout = int(t['sout']) if t['sout'] else None
        red = sout if site in ('B5', 'B7') else sR          # reduced basis produced at this site
        chk = {
            'sx<=b+dmin': (B_REPLAY + DMIN[r] - sx) if src == 'chain' else (17 - sx),
            'sE<=3sx+3cl2r+1': 3 * sx + 3 * cl2(r) + 1 - sE,
            'sE<=3b+3d+3cl2r+1': ((3 * B_REPLAY + 3 * DMIN[r] + 3 * cl2(r) + 1) if src == 'chain' else (3 * 17 + 3 * cl2(r) + 1)) - sE,
            'sRed<=sx+cR': sx + cR(r) - red,
            'sdur<=sE+1(r=3)': (sE + 1 - sdur) if r == 3 else None,
        }
        key = (src, site, r)
        a = agg.setdefault(key, dict(n=0, sx=0, sE=0, red=0, sdur=0, m={}))
        a['n'] += 1; a['sx'] = max(a['sx'], sx); a['sE'] = max(a['sE'], sE); a['red'] = max(a['red'], red); a['sdur'] = max(a['sdur'], sdur)
        for k, v in chk.items():
            if v is None: continue
            a['m'][k] = min(a['m'].get(k, 10 ** 9), v)
            if v < 0: viol.append((j, site, r, k, v, t['x']))
CK = ['sx<=b+dmin', 'sE<=3sx+3cl2r+1', 'sE<=3b+3d+3cl2r+1', 'sRed<=sx+cR', 'sdur<=sE+1(r=3)']
with open(os.path.join(OUT, 'xcheck251.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(['source', 'site', 'r', 'calls', 'max_s_x', 'max_s_E', 'max_s_reduced', 'max_s_during'] + ['min_margin:' + k for k in CK])
    for key in sorted(agg):
        a = agg[key]; w.writerow(list(key) + [a['n'], a['sx'], a['sE'], a['red'], a['sdur']] + [a['m'].get(k, '-') for k in CK])
with open(os.path.join(OUT, 'xmax251.tsv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerow(['job', 'site', 'r', 'check', 'margin', 'x'])
    w.writerows(viol)
with open(os.path.join(OUT, 'sum251.txt'), 'w', encoding='utf-8') as f:
    f.write('PT019-Q251 k251 summary (deterministic)\n')
    f.write('binding rows %d (CL6 %d, CL7 %d, stress %d, n/a %d)\n' % (len(bind), sum(r[0].startswith('C6') for r in bind),
            sum(r[0].startswith('C7') for r in bind), sum(r[0].startswith('S') for r in bind), sum(r[0].startswith('X') for r in bind)))
    for (N, d, r), (r0, ab, dp) in sorted(DP.items(), key=lambda kv: (kv[0][0], kv[0][1], -kv[0][2])):
        if r >= 3: f.write('N=%d dim=%d r0=%d r=%d A_bits=%d d_path=%d  s_x<=b+%d  s_E<=3b+%d  s_R<=b+%d  T_IE<=4b+%d\n'
                           % (N, d, r0, r, ab, dp, dp, 3 * dp + 3 * cl2(r) + 1, dp + cR(r), 4 * dp + 4 * cl2(r) + 3))
    f.write('replay records %d, violations %d\n' % (sum(a['n'] for a in agg.values()), len(viol)))
    f.write('cited lines %d (all asserted), pins %d\n' % (len(cite_rows), len(pin_rows)))
print(open(os.path.join(OUT, 'sum251.txt'), encoding='utf-8').read(), end='')
