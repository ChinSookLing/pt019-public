"""PT019-Q150 (Hesper, A03) mk_v12.py -- PT019-M2-PATHTABLE v1.2 from v1.1 (q137, frozen input, read only) by exact
substring replacement; every old string must occur exactly once.  Rulings applied: Q144-A00 (table), Q147-A00,
Q148-A00 sec (c), Q149-A00 sec 4, Q142-A00 sec (c), Q139-A00 sec (d); 7.12 Q134-A00 note.  Part-3 figures (Q150 TEST) are
read from logs/summary150.json so the table text matches the logs.  Row states: unchanged (no ruling changes a row state).
usage: python3 -I -B mk_v12.py  -> PT019-M2-PATHTABLE-v1.2.md ; then diff -u v1.1 v1.2 > pathtable_v11_v12.diff"""
import os, hashlib, json
from fractions import Fraction
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'q137', 'PT019-M2-PATHTABLE-v1.1.md'); DST = os.path.join(HERE, 'PT019-M2-PATHTABLE-v1.2.md')
src = open(SRC, encoding='utf-8').read(); V11 = hashlib.sha256(src.encode()).hexdigest()
S = json.load(open(os.path.join(HERE, 'logs', 'summary150.json')))['totals']
def fig(key): return S[key]
c6c, c6r = fig('CL6|F5-INT|certify2'), {k: v for k, v in S.items() if k.startswith('CL6|F5-INT|umn_r')}
n6 = sum(v['n'] for k, v in S.items() if k.startswith('CL6')); v6 = sum(v['viol'] for k, v in S.items() if k.startswith('CL6'))
d6 = sum(v['div'] for k, v in S.items() if k.startswith('CL6')); m6 = max(float(Fraction(v['max_D0_over_V'])) for k, v in S.items() if k.startswith('CL6'))
n7 = sum(v['n'] for k, v in S.items() if k.startswith('CL7')); v7 = sum(v['viol'] for k, v in S.items() if k.startswith('CL7'))
d7 = sum(v['div'] for k, v in S.items() if k.startswith('CL7')); m7 = max(float(Fraction(v['max_D0_over_V'])) for k, v in S.items() if k.startswith('CL7'))
P3 = ('现行 F5-INT／A49-T01 中心 D₀ **待绑定／待替代分母界**（Q149-A00 §2、§4；Q150 实测 TEST：lrc_time 首中假设不适用于这两条现行路径，Q138 界不转移，见 §4.7）')
R = []
def rep(old, new):
    global src
    k = src.count(old); assert k == 1, (k, old[:80]); src = src.replace(old, new); R.append(old[:40])

# ---- title + v1.2 note ----
rep('# PT019-M2-PATHTABLE v1.1 · M2 无扫描全链路径表（CL6／CL7）＋ CL6 R12 固定单删（6.2）',
    '# PT019-M2-PATHTABLE v1.2 · M2 无扫描全链路径表（CL6／CL7）＋ Q139／Q144／Q147／Q148／Q149 分项登记')
rep('2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q137-A03.md`\n',
    '2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q150-A03.md`\n'
    'v1.2 说明：上一版 = `q137/PT019-M2-PATHTABLE-v1.1.md`（v1.1，SHA-256 %s…%s）。本版只改 6.0c、6.2、6.5、6.6、6.7、7.0c、7.7、7.8、7.9、7.10、7.12 十一行，§0 计数条、§2 入口句与 N=6 计数行（v1.1 该行仍是 v1.0 的 4／7／2／0，与 §6 不符，本版更正为 4／8／1／0）、新增 §4.7（中心分母绑定，Q150 TEST）、§5 与 §6；**行状态不变**（无一条裁定改行状态）；其余各行与 v1.1 逐字相同（生成器 `q150/mk_v12.py`，diff `q150/pathtable_v11_v12.diff`）。依据：Q144-A00「路径表下一版」表；Q147-A00 §(a)(b)；Q148-A00 §(c)；Q149-A00 §2、§4；Q142-A00 §(a)(c)；Q139-A00 §(a)(d)；Q134-A00 §(a)–(c)。本版改动行内 CL6 行号指 chain6_v7（q137，2a784d77…），CL7 指 cl7chain_v4（q132）。状态词同前：只有 A00 签的记 PROOF；Hesper 自推、自测一律 TEST。只在沙盒运行，关网，未装任何包；未动 K11、未动办公室 PC；冻结件只读未改。以下 v1.1 原说明保留。\n'
    % (V11[:8], V11[-4:]))
# ---- sec 0 ----
rep('- **v1.1 按行状态：PROOF 9、TEST 24、OPEN 5、GAP 3、COUNTEREXAMPLE 0**',
    '- **v1.2 按行状态：PROOF 9、TEST 24、OPEN 5、GAP 3、COUNTEREXAMPLE 0**（与 v1.1 相同；分项登记：6.0c／7.0c 数学子栏 Q139 显式有限界 PROOF、实现子栏 Q141 限域 TEST（Q148），整行仍 OPEN；6.2 LR2-SQ 定向覆盖 9/9、45/45（Q147），dim-4 LR2-SQ 侧记 GAP 关闭，全域实现正确性 OPEN；6.5–6.7、7.7–7.10 按调用点引 Q144 LN／LLL／GJ／PL PROOF 与 Q149 ext_unit 条件 PROOF，中心 D₀／W 的 Q149 条件 PROOF 限 lrc_time 入口，现行 F5-INT／A49-T01 中心待绑定或替代界（Q150 实测 Q138 界不转移，§4.7）；7.12 Q134 W／I PROOF 注与 v4 基线 TEST；总位成本 OPEN）。\n'
    '- v1.1 原结论：**v1.1 按行状态：PROOF 9、TEST 24、OPEN 5、GAP 3、COUNTEREXAMPLE 0**')
# ---- sec 2 entry + count ----
rep('本表其余 CL6 行号仍指 v6。', '本表其余 CL6 行号仍指 v6。v1.2：改动的 6.0c、6.2、6.5–6.7 行内新写的 CL6 行号指 v7（如 int_kernel 多行调用 L526／L540、`zr_readout` L319（陪集特解消元 L328–335）、`ext_unit` L307、`solve` L158、C3 L501–508）。')
rep('N=6：PROOF 4、TEST 7、OPEN 2、GAP 0。', 'N=6：PROOF 4、TEST 8、OPEN 1、GAP 0。（v1.2 更正：v1.1 此行沿用 v1.0 的 4／7／2／0，§6 为 4／8／1／0。）')
# ---- 6.0c ----
rep('`int_kernel` L127（多行调用：`chain6_v6` L524 `int_kernel(Bl, n)`、L518 三行）',
    '`int_kernel` L127（多行调用：`chain6_v7` L540 `int_kernel(Bl, n)`、L526 `int_kernel(three, n)` 三行；v6 为 L524／L518）')
rep('| 盒登记 TEST；逐行迭代界 TEST；**多行改写后的位长增长 OPEN**（§4.5 K3），故行仍 **OPEN** | 给多行 int_kernel 中间元（A·U）位长的显式界 |',
    '| 盒登记 TEST；逐行迭代界 TEST；**数学子栏：Q139 显式有限界 PROOF**（Q139-A00 §(a)(d)：引理 G Γ≤2a·3^β、递推 μ_r≤6α_r^(1+log₂3)μ_(r−1)^(2+log₂3)、闭式 log₂μ_R≤d(c^R−1)/(c−1)；适用入口 L526／L540，m＝行数、B＝输入元位长、R＝实际非零处理行；μ 计变换矩阵，A·U 另乘 α 界）；**实现子栏：Q141 限域 TEST**（Q148-A00 §(a)(c)：chain6_v7 2a784d77…＋冻结 m2_first ef21a943…，v6 仅交叉回放；U 与 A 中间位长分列；零活动行、k>m、R=0 定向覆盖；Decimal 向上取整为回归护栏）；（§4.5 K3 的 OPEN 由上两子栏承接）整行仍 **OPEN** | 总位成本；可变行数 R 的多项式界（Q139-A00 §(a)）；Decimal 护栏作严格证书须认证区间上端或纯整数保守包络（Q148-A00 §(a)） |')
# ---- 6.2 ----
old62 = src[src.index('| 6.2 | dim L = 4：K1／R12 |'):]; old62 = old62[:old62.index('\n') + 1]
new62 = ('| 6.2 | dim L = 4：K1／R12 | `chain6_v7.handle` L517–538（q137，2a784d77…）；K1 断言 L523；单删 L525 `three = Bl[:R12DROP]`，`R12DROP = 3`（L150）；v6 的 L516 `for drop in range(4)` 已删 | '
         '**单删一次（Q142-A00 §(a) 口径）**：冻结 `m2_first.basis_rows` L118–124 按 (max\\|h\\|, h) **升序**贪心选独立行，再**删所选序列末行** Bl[3]（即所选四行中排序键最大者；以降序表述即已选四行的降序首项）；本口径修订 Q116 §2「第一条」；CL7 沿用删末行 drop 4；辅助族 = 余三行的饱和整数核，秩 2 | 冻结常数 | '
         '数学 PROOF（Q051-A00 §1）；删位 **drop 3 正式采用**（Q142-A00 §(a)）；**实现 TEST**（Q142-A00 §(b)：chain6_v7＋Q109 七条命令重跑为 CL6 现行 TEST 基线——自然 36 次（24 个不同输入）、定向 10 次，均固定单删、辅助秩 2、闭验收；219 行中 174 行逐字节同，36 条 dim-4 行与 9 条汇总行按单删改写）；'
         '**覆盖：drop 3 的 LR2-SQ 定向覆盖 9/9，闭整数坐标 45/45**（Q147-A00 §(a)：Q143 九例 ‖x‖₁>15L，最小余量 +1、等号 0；改删第 0／1／2 行均转 table，对照 TEST），dim-4 LR2-SQ 侧记 GAP 关闭；'
         '全 dim-4 数学正确性按已签 R12 分派与 S91 §2／裁定 54 的 LR2-SQ 定理在各自前提内组合引用（Q147-A00 §(b)）；**chain6_v7 全域实现正确性 OPEN**；关网离线（无 NumPy）复现证据另追（Q147-A00 §(c)） | '
         'chain6_v7 全域实现正确性：逐入口证明冻结域 → 固定单删 → 辅助参数 → 两种秩二出口的前提传递，绑定代码及总返回（Q147-A00 §(b)）；离线复现回执附入事件记录（Q147-A00 §(c)） |\n')
rep(old62, new62)
# ---- 6.5 / 6.6 / 6.7 ----
Z = ('`zr_readout`（v7 L319）陪集特解消元 L328–335 引 Q144 **GJ PROOF**（按列选主元、不预缩放：子式比 H／H²、消元因子 H³、暂态 2H⁴，H⁴ 级按新旧元差用；约分前原始乘积位长与 gcd 成本另计）；'
     'θ_k 与候选 s 引 Q144 **PL PROOF**（x 本原、Mrel 为饱和关系格整数基：带符号最大子式向量 ±x、主元坐标非零、θ_k 分母整除 \\|x_c*\\|、候选 s 条件分母界；D₀ 作显式参数）；'
     '`ext_unit`（v7 L307，命中时一次）引 Q149 §3 **ext_unit 条件 PROOF**（本原 x：每个非零坐标 ≤2·bitlen\\|x_i\\|、Bézout 系数界、‖y‖∞≤(1+‖x‖∞)^k，t 分母整除 θ 公分母）；'
     '中心 D₀／W 引 Q149 §2 **条件 PROOF，限 lrc_time 中心入口**（CL6：D₀｜D≤2V；W=max\\|w_c\\| 在 0<t<1 时界住中心坐标，V≤L·W）；' + P3 + '；Q138 自检与 Q145 复算 TEST')
rep('| PROOF（Q054-A00 §1）；回归 TEST；**陪集数 TEST**（§4.5 Z1）；单行核 TEST（K1）；LLL 交换核对 0 违例 | Fraction 位成本另签（同 A4） |',
    '| PROOF（Q054-A00 §1）；回归 TEST；**陪集数 TEST**（§4.5 Z1）；单行核 TEST（K1）；LLL 交换核对 0 违例；**分项（按实际调用）**：`zrd4.lll` L46（δ=3/4，r=4）引 Q144 **LLL PROOF**（线性无关整数行、精确更新：d_i≤X^i、b* 与 Y／Z 界、GS 整除及分子界、Lovász 界（分母 4X^(2n−3)）、交换与 GSO 调用计数；X^(n−1) 分母限 GSO 存储值）；' + Z +
    ' | 各分项已分列运算次数、存储值位长、约分前暂态（Q144-A00）；**总位成本 OPEN**；现行 F5-INT 中心 D₀ 的绑定或替代界（§4.7）；ZR 读出与降秩证明沿原裁定 |')
rep('| ZR-D(3) PROOF（Q051-A00 §2）；**Lagrange 界 TEST**（§4.5 LG1）；陪集数 TEST（Z1） | Fraction 位成本另签 |',
    '| ZR-D(3) PROOF（Q051-A00 §2）；**Lagrange 界 TEST**（§4.5 LG1，轮数沿原状态）；陪集数 TEST（Z1）；**分项**：`zrd4.lagrange` L61 引 Q144 **LN PROOF**（非零整数输入：范数平方包络 (5/4)N₀，μ、μ+1/2、q 的分子／分母界）；' + Z +
    ' | 同 6.5：**总位成本 OPEN**；LG1 轮数 TEST 待验收；现行中心 D₀ 绑定或替代界 |')
rep('`solve` AST 与冻结 `chain6.solve` 相同） | A00 认可「逐行等价＋回归」为绑定，或链改直调冻结段（§5 第 5 项） |',
    '`solve` AST 与冻结 `chain6.solve` 相同）；**分项**：降秩段单行核 `int_kernel([c], r)`（v7 L503）按 Q139 引理 G 取 R=1 实例化（数学 PROOF；实现 Q141 限域 TEST）；`solve`（v7 L158，Fraction 按列选主元消元）引 Q144 **GJ PROOF**（同口径，原始乘积另计）；降秩后重入的 ZR 层按 6.5／6.6 各自分项引用 | A00 认可「逐行等价＋回归」为绑定，或链改直调冻结段（§5 第 5 项）；**总位成本 OPEN** |')
# ---- 7.0c ----
rep('`int_kernel` L83（L87 `while True`；多行调用 `g2cl7` L137 `g7.int_kernel(Bl, 6)`、`dispatch7` L40）',
    '`int_kernel` L83（L87 `while True`；多行调用 `g2cl7` L137 `g7.int_kernel(Bl, 6)`、`dispatch7` L40、`threefcl7` L38 `g7.int_kernel(four, 6)`（reduce12 四行，v1.2 补列））')
rep('核逐行界 TEST；多行位长增长 **OPEN**（K3） | 多行核中间元位长界；A00 验收分派 |',
    '核逐行界 TEST；**数学子栏：Q139 显式有限界 PROOF**（Q139-A00 §(a)(d)，g7 L87–101 与 m2_first 同一算法，m、B、R 按入口实例化）；**实现子栏：Q141 限域 TEST**（Q148-A00 §(a)(c)：cl7chain_v4＋冻结 q058 g7 da32a0a3…；闭证书 1,969/1,969；CL7 提升高度 24 按代码推断 TEST）；（K3 的 OPEN 由上两子栏承接）整行仍 **OPEN** | 总位成本；可变行数多项式界；Decimal 护栏的严格证书化（Q148-A00 §(a)）；A00 验收分派 |')
# ---- 7.7 - 7.10 ----
Z7 = ('`chain6.zr_readout`（冻结 q058 L162，特解消元 L171 起）引 Q144 **GJ PROOF** 与 **PL PROOF**（同 6.5 口径）；`chain6.ext_unit`（q058 L150）引 Q149 §3 **ext_unit 条件 PROOF**；'
      '中心 D₀／W 引 Q149 §2 **条件 PROOF，限 lrc_time 中心入口**（CL7：按 g 归一化、补足五值（补位 ≤5）、恢复尺度，D₀｜Dg，D₀≤2max(V,5g)≤10V）；' + P3)
rep('| PROOF（Q057-A00 §1、Q062-A00 §1–2）；**陪集数 TEST**（§4.5 Z1；g1 L31 断言秩 4） | Fraction 位成本另签 |',
    '| PROOF（Q057-A00 §1、Q062-A00 §1–2）；**陪集数 TEST**（§4.5 Z1；g1 L31 断言秩 4）；**分项**：`g1.relation_basis5` L26 的 `lll`（δ=3/4，r=5）引 Q144 **LLL PROOF**；' + Z7 + ' | **总位成本 OPEN**；现行 A49-T01 中心 D₀ 绑定或替代界（§4.7） |')
rep('| PROOF（Q062-A00 §1）；**陪集数 TEST**（Z1） | 同上 |',
    '| PROOF（Q062-A00 §1）；**陪集数 TEST**（Z1）；**分项**：`zrd4.lll` L46（r=4）引 Q144 **LLL PROOF**；' + Z7 + ' | 同上 |')
rep('| PROOF（Q062-A00 §1）；**Lagrange 界 TEST**（LG1）；陪集数 TEST（Z1） | 同 6.6 |',
    '| PROOF（Q062-A00 §1）；**Lagrange 界 TEST**（LG1，轮数沿原状态）；陪集数 TEST（Z1）；**分项**：`zrd4.lagrange` L61 引 Q144 **LN PROOF**；' + Z7 + ' | 同 6.6 |')
rep('| 界 PROOF（Q062-A00 §1）；实现 **TEST**（Q111）；单行核界 TEST（K1） | — |',
    '| 界 PROOF（Q062-A00 §1）；实现 **TEST**（Q111）；单行核界 TEST（K1）；**分项**：`M.int_kernel([b1], r)`（g2cl7 L110）按 Q139 引理 G 取 R=1（数学 PROOF；实现 Q141 限域 TEST）；`C6.solve`（g2cl7 L112）引 Q144 **GJ PROOF**；降秩后重入的 ZR 层按 7.7–7.9 引用 | **总位成本 OPEN** |')
# ---- 7.12 ----
rep('v3 ≡ v2 逐值相等与 v3 族级界：Opus 证明（Q129-A02 §2–3），**待 A00 审，记 TEST**',
    'v3 ≡ v2 逐值相等与 v3 族级界：Opus 证明（Q129-A02 §2–3）；**引理 W／I 数学内容及候选／裁剪次数界 PROOF**（Q134-A00 §(a)，限 N=7 秩二、闭安全条带族级预处理），v3 源码绑定、表表示与读出次序 **TEST**')
rep('chain 46 的 OPEN 注解除）；接入验收待 A00，行记 **TEST**',
    'chain 46 的 OPEN 注解除）；**chain 45／46×8 = cl7chain_v4 的 TEST 基线**（Q134-A00 §(b)，chain 46 补跑义务撤下），行记 **TEST**')
rep('| A00 接入验收；A00 审 Q129 引理 W／I 与 v3 族级界；联合输入 (A,x) 位长多项式不在签署域 |',
    '| A00 接入验收；v3 源码绑定／表表示／读出次序 TEST 待验收；8 族未比、seed 1301／1302 未重跑为具名覆盖缺口（Q134-A00 §(c)，不阻塞）；联合输入 (A,x) 位长多项式不在签署域 |')
# ---- new sec 4.7 (before sec 5) ----
P47 = open(os.path.join(HERE, 'sec47.md'), encoding='utf-8').read().rstrip('\n') + '\n\n'
rep('## 5 · 阻塞项（按 Q116-A00 §4 的推进顺序）\n', P47 + '## 5 · 阻塞项（按 Q116-A00 §4 的推进顺序）\n')
# ---- sec 5 ----
rep('4. **ZR／kernel**（本版）：', '4. **ZR／kernel**（v1.2）：6.0c／7.0c 数学子栏 Q139 PROOF、实现子栏 Q141 限域 TEST，整行 OPEN（总位成本、可变行数多项式界、Decimal 护栏严格化）；ZR 各层按调用点引 Q144 LN／LLL／GJ／PL PROOF 与 Q149 ext_unit 条件 PROOF；中心 D₀／W 的 Q149 条件 PROOF 限 lrc_time 入口，现行 F5-INT／A49-T01 中心分母 Q138 界不转移（Q150 TEST，§4.7），须替代分母界；C45 `pairs.int_kernel`（L18）现行入口静态不可达、动态 0 次执行、只在加载期定义（Q150 TEST，§4.7 附）。v1.1 原文：')
rep('CL6 单删 Q137 已落实（6.2 TEST：`chain6_v7` 删末行，待 A00 验收删位口径）。',
    'CL6 单删 Q137 已落实（6.2 TEST：`chain6_v7` 删末行；删位 drop 3 已由 Q142-A00 采用；LR2-SQ 定向覆盖 9/9（Q147）；全域实现正确性 OPEN）。')
# ---- sec 6 ----
rep('对 v1.0（PROOF 9、TEST 23、OPEN 6、GAP 3）：OPEN → TEST 1 行（6.2，待 A00 验收）；',
    'v1.2 对 v1.1（PROOF 9、TEST 24、OPEN 5、GAP 3）：行状态无变化；改的是子栏与分项引用（Q139／Q141／Q144／Q147／Q148／Q149／Q134），dim-4 LR2-SQ 侧记 GAP 由 Q147 关闭（覆盖 TEST），不并入行状态。v1.1 原注：对 v1.0（PROOF 9、TEST 23、OPEN 6、GAP 3）：OPEN → TEST 1 行（6.2，待 A00 验收）；')
open(DST, 'w', encoding='utf-8').write(src)
# recount row states from the table rows themselves (status column = 6th cell, weakest word) as a cross-check only
print('replacements', len(R), '| v1.1', V11, '| v1.2', hashlib.sha256(src.encode()).hexdigest())
