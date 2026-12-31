"""PT019-Q124 (Hesper) mk_v07.py -- builds PT019-M2-PATHTABLE-v0.7.md from v0.6 by replacing the ZR/kernel rows and adding sec 4.4-4.6.
Every replaced row is matched by its full old text (assert), so an unexpected v0.6 fails loudly."""
import sys
SRC = '/workspace/work/pt019/q122/PT019-M2-PATHTABLE-v0.6.md'; OUT = '/workspace/work/pt019/q124/PT019-M2-PATHTABLE-v0.7.md'
t = open(SRC).read(); L = t.split('\n')
def row(i): return next(k for k, x in enumerate(L) if x.startswith('| %s |' % i))
def setrow(i, new):
    k = row(i); L[k] = new
R = {}
R['6.0c'] = ('| 6.0c | 提升 L(u)、基、饱和核 | `m2_first.lifts` L102、`basis_rows` L118、`int_kernel` L127（多行调用：`chain6_v6` L524 `int_kernel(Bl, n)`、L518 三行） | '
  '**登记**：提升域 = 4 对 (i,5) × (Box(4)⁴∖0)（`BOXH` L99）；计数 = 4 × 6,560 = 26,240 次同余检；`basis_rows` 对去重后 ≤ 26,240 个向量各做一次 ≤5 行精确秩；覆盖依据 = 对盒穷举（L1 定义）。'
  '**int_kernel L135 逐行界（TEST，§4.5 K1）**：第 r 行的 while 轮数 T_r ≤ max(1, 2·bitlen(m₁⁽ʳ⁾))，m₁⁽ʳ⁾ = 进入该行时（已被前面各行的列变换改写）的最小非零 \\|A[r][c]\\| | '
  '盒冻结常数；第 1 行显式；第 r ≥ 2 行依赖改写后的行元位长 | 盒登记 TEST；逐行迭代界 TEST；**多行改写后的位长增长 OPEN**（§4.5 K3），故行仍 **OPEN** | 给多行 int_kernel 中间元（A·U）位长的显式界 |')
R['6.4'] = ('| 6.4 | 中心 F5 → F5-INT | `f5_time` L187 → … → `f5int.F5int` L82（`v5` L14／while L16；调用点 F3 L40、U3 L53） | α 步 ≤5；`v5` 轮数 = v₅(x) | α PROOF；v5 显式 | '
  'α PROOF（Q075-A00 §1）；适配 TEST；**v5 TEST**（§4.5 V1：x ≥ 1，轮数 = v₅(x) ≤ log₅ x；每次 F5int ≤ 1 次 v5；自然 2,182 次 F5int、858 次 v5，定向 2,158／2,813，0 违例） | — |')
R['6.5'] = ('| 6.5 | 秩 4 ZR（dim L=1） | `relation_basis` L284 → 冻结 `zrd4.relation_basis` L72（`int_kernel([x])` L74、`lll` L77）；`zr_readout` L309（陪集循环 L316） | '
  '**陪集恰 2^(r−1) = 8**；每陪集候选 ≤ r²+1 = 17；单行核 ≤ 2·bitlen(min\\|x_c\\|) 轮；LLL 交换 ≤ log_{4/3} Φ₀ | 冻结常数（陪集、候选）；单行核与 LLL 对位长线性 | '
  'PROOF（Q054-A00 §1）；回归 TEST；**陪集数 TEST**（§4.5 Z1）；单行核 TEST（K1）；LLL 交换核对 0 违例 | Fraction 位成本另签（同 A4） |')
R['6.6'] = ('| 6.6 | 秩 3 ZR（dim L=2） | `zrd4.lagrange` L61（L64 `while True`）；`zr_readout` L309 | 陪集恰 4；候选 ≤ 10；**Lagrange 轮数 T ≤ 2·log₃ S₀ + 2**（S₀ = 两输入向量较短者的 ‖·‖²） | '
  '冻结常数（陪集）；Lagrange 对位长线性 | ZR-D(3) PROOF（Q051-A00 §2）；**Lagrange 界 TEST**（§4.5 LG1）；陪集数 TEST（Z1） | Fraction 位成本另签 |')
R['6.7'] = ('| 6.7 | ZR 失败 → C3 降秩 | 规范绑定（Q116-A00 §2）：冻结 `zrd4.chain_noscan` C3 段 L146–155；测试链本地 C3 `chain6_v6` L489–499 | 降秩 ≤2；`int_kernel([b1], r)` 单行 | 冻结常数；单行核对位长线性 | '
  '界 PROOF（Q054-A00 §1–2）；**绑定 TEST**（§4.5 C1：逐行等价＋回归——每次降秩处在同一帧上执行冻结 L149–155 原文，58/58 得到同一 A、x、r，L146 `failure_ok` 58/58 成立，b1 本原故本地 c = b1 58/58；`solve` AST 与冻结 `chain6.solve` 相同） | A00 认可「逐行等价＋回归」为绑定，或链改直调冻结段（§5 第 5 项） |')
R['7.0c'] = ('| 7.0c | 提升、基、核、分派 | `g7.lifts` L53、`basis_rows` L77、`int_kernel` L83（L87 `while True`；多行调用 `g2cl7` L133 `g7.int_kernel(Bl, 6)`） | '
  '提升 5 × 59,048 = 295,240 次同余检（`in_V` 断言）；`basis_rows` ≤ 295,240 次 ≤6 行精确秩；**核逐行界 T_r ≤ max(1, 2·bitlen(m₁⁽ʳ⁾))（TEST，§4.5 K1；g7 L87–101 与 m2_first L135–155 同一算法）** | 盒冻结常数；核第 r ≥ 2 行依赖改写后位长 | '
  '盒登记 TEST；**分派缺件 OPEN**（缺 `dispatch7`，见上）；核逐行界 TEST；多行位长增长 **OPEN**（K3） | 写 `dispatch7`；多行核中间元位长界 |')
R['7.7'] = ('| 7.7 | 秩 5 ZR | `rel_basis` L77 → `g1.relation_basis5` L26（L28 单行核＋`lll`）；`chain6.zr_readout` L162（陪集循环 L169） | **陪集恰 16**；候选 ≤ 26；LLL 交换 | 陪集常数；交换位长 | '
  'PROOF（Q057-A00 §1、Q062-A00 §1–2）；**陪集数 TEST**（§4.5 Z1；g1 L31 断言秩 4） | Fraction 位成本另签 |')
R['7.8'] = ('| 7.8 | 秩 4 ZR | `zrd4.relation_basis` L72 | **陪集恰 8**；候选 ≤ 17 | 同上 | PROOF（Q062-A00 §1）；**陪集数 TEST**（Z1） | 同上 |')
R['7.9'] = ('| 7.9 | 秩 3 ZR | `zrd4.lagrange` L61（L64） | 陪集恰 4；**Lagrange T ≤ 2·log₃ S₀ + 2** | 对位长线性 | PROOF（Q062-A00 §1）；**Lagrange 界 TEST**（LG1）；陪集数 TEST（Z1） | 同 6.6 |')
R['7.10'] = ('| 7.10 | ZR 失败 → C3 | `fail_bound` L80；C3 L101–111（L106 `M.int_kernel([b1], r)` 单行） | 降秩 ≤3 | 冻结常数；单行核对位长线性 | 界 PROOF（Q062-A00 §1）；实现 **TEST**（Q111）；单行核界 TEST（K1） | — |')
for k, v in R.items(): setrow(k, v)
L = [x for x in L if not x.startswith('只在沙盒读代码、跑插桩，关网；未动 K11、未动办公室 PC；冻结件只读未改（`linecheck122.py`')]
t = '\n'.join(L)
def rep(old, new):
    global t
    assert t.count(old) == 1, old[:60]; t = t.replace(old, new)
rep('# PT019-M2-PATHTABLE v0.6 · M2 无扫描全链路径表（CL6／CL7）＋ A49 真实调用图', '# PT019-M2-PATHTABLE v0.7 · M2 无扫描全链路径表（CL6／CL7）＋ ZR／kernel 真实调用图')
rep('随卡 `PT019-Q122-A03.md`', '随卡 `PT019-Q124-A03.md`')
rep('上一版 = `q119/PT019-M2-PATHTABLE-v0.5.md`（v0.5）。', '上一版 = `q122/PT019-M2-PATHTABLE-v0.6.md`（v0.6）。')
i0 = t.index('本版只改共用段 A3–A5'); i1 = t.index('\n', i0)
t = t[:i0] + ('本版只改 ZR／kernel 相关的 10 行（6.0c、6.4–6.7、7.0c、7.7–7.10）并加 §4.4–4.6（ZR／kernel 调用图、签界、运行）；其余各行与 v0.6 逐字相同。'
  '只在沙盒读代码、跑插桩，关网；未动 K11、未动办公室 PC；冻结件只读未改（`q124/linecheck124.py`：12 个文件 SHA 相符、72 处 file:line 引用含所引记号、3 处 AST 相等，rc 0）。'
  '状态词：PROOF（引主席卡）／TEST／OPEN／GAP／COUNTEREXAMPLE。本件 Hesper 自推的界一律记 TEST，不记 PROOF。') + t[i1:]
i0 = t.index('## 0 · 结论'); i1 = t.index('## 1 · 绑定版本')
t = t[:i0] + '''## 0 · 结论

- 共 **41 行**（N=6 13 行、N=7 22 行、共用 6 行），行数不变。
- 按行状态（取该行最弱一项）：**PROOF 9、TEST 18、OPEN 10、GAP 4、COUNTEREXAMPLE 0**（v0.6：9／11／17／4；OPEN → TEST 7 行：6.4、6.5、6.6、6.7、7.7、7.8、7.9）。6.0c、7.0c 仍 OPEN（多行 int_kernel 位长增长；7.0c 另缺 `dispatch7`）。
- **ZR／kernel 真实调用图**（`PT019-Q124-ZRK-CALLGRAPH.tsv`）：CL6 范围 7 个模块（冻结 q052 的 m2_first、zrd4、chain6、umn、src/tfn_sr、src/b14 ＋ f5int）97 个定义：静态可达 39（读时 35、加载期 5、重叠 1），**自然链全部 39 个都到达**，其余 58 个静态不可达、全程 0 次。CL7 范围 11 个模块（冻结 q058 再加 g7、g1、chain7、d4）136 个定义：静态可达 46；自然到达 30；f5int 11 个只由定向输入到达（CL7 链不调 F5-INT，0 次）；5 个静态可达但未运行（`g7.det／hnf2／key_L／signnorm` 属 dim L=5 的 `reduce12` 路径，见 7.3；`umn.lrc_time` 属 d4cl7 L40 替身）；90 个静态不可达、0 次。
- **签界（TEST，§4.5）**：int_kernel 每行 T ≤ max(1, 2·bitlen(m₁))（K1）；Lagrange T ≤ 2·log₃ S₀ + 2（LG1）；ZR 陪集恰 2^(r−1)、候选 ≤ r²+1（Z1）；v5 轮数 = v₅(x) ≤ log₅ x、每次 F5int ≤1 次（V1）；C3 绑定逐行等价＋58/58 回归（C1）。自然与定向全部审计调用 **0 违例**。
- **OPEN**：多行 int_kernel 的中间元位长增长（K3；单行观测输出位长 ≤ 输入＋1，多行定向观测最多＋82 位）；ZR 与 LLL 的 Fraction 位成本（同 A4 口径，另签）。
- 自然 `rule` 覆盖 0 与长 plane-low 两个 **GAP 不变**。

''' + t[i1:]
i0 = t.index('## 5 · 阻塞项'); i1 = t.index('## 6 · 状态计数')
sec44 = '''### 4.4 ZR／kernel 调用图摘要（全表 `PT019-Q124-ZRK-CALLGRAPH.tsv`）

- **范围**：CL6 = 冻结 `q109/run/frozen/q052`（m2_first ef21a943…、zrd4 175ab6d4…、chain6 53a9bfe5…、umn e1e0daeb…、src/tfn_sr 548ef333…、src/b14 45e0ceb3…）＋ f5int 8ac56bce…；CL7 = 冻结 `q029/q099/frozen/q058`（同名四件 SHA 与 q052 相同，另 g7 da32a0a3…、g1 e6ade9a2…、chain7 2b0233ad…、d4 38de71e0…、src 同）＋ f5int。入口 = 测试链文件（`chain6_v6.py`；`g2cl7`／`threefcl7`／`d4cl7`／`cl7bind`）里引用到的全部范围内函数，加 cl7load L386 的 `F5int`。
- **CL6 自然到达（39）**：m2_first.entry、d_all_fail、mu、lifts、basis_rows、int_kernel、rank_exact、lr2sq_time、ok_closed、sgn；zrd4.relation_basis、lll、lagrange、gso、gram_dets、is_lll、n2、failure_ok；chain6.dot；umn.construct、det；tfn_sr.fold、has_relation（含嵌套 sums）、k_sharp、r_bound、s_bound、sin_up；f5int.F5int、F3、S3、U3、v5、alpha_step、ok、dist、Nof、deg、in_arc。
- **CL7 自然到达（30）**：g7.entry、d_fails_all、lifts、in_V、rank、basis_rows、int_kernel；g1.relation_basis5；m2_first.int_kernel、rank_exact；zrd4.relation_basis、lll、lagrange、gso、gram_dets、is_lll、n2；chain6.zr_readout、solve、ext_unit、dot；umn.construct、det；tfn_sr.fold、has_relation、sums、k_sharp、r_bound、s_bound、sin_up。
- **静态不可达**：CL6 58、CL7 90（各模块的 mode_*／sample／main、`zrd4.chain_noscan` 本身、`m2_first.witness`、b14 全部、chain6 自带的 chain／certify2／umn_r 等），全部运行 0 次，与 AST 闭包一致；CL6 链用自己的 `zr_readout`／`solve`／`ext_unit`（AST 与冻结 chain6 同名函数相同）。
- **行级**：`m2_first.int_kernel` L138（空行 break）自然 0 次，定向（相关行）到达；其余目标函数各行自然全到。

### 4.5 签界与核对（TEST，自代码推出）

| # | 位置 | 界 | 证明要点 | 观测（自然／定向） |
|---|---|---|---|---|
| K1 | m2_first L135（g7 L87 同） | 第 r 行 while 轮数 T ≤ max(1, 2·bitlen(m₁))，m₁ = 进入该行时 cols ≥ pc 的最小非零 \\|A[r][c]\\| | ① Python `//` 取下整：余数与除数同号且 \\|余\\| < \\|主元\\|；② 第 1 轮后该行各非零元与主元同号，此后各轮同号；③ 未完成则下一轮主元 m_{k+1} < m_k；④ 第 k+1 轮旧主元 m_k 被 m_{k+1} 取模：余非零时 m_{k+2} ≤ m_k − m_{k+1} 且 < m_{k+1}，余为零时 m_{k+1} ≤ m_k/2；两者都给 m_{k+2} < m_k/2（k ≥ 1）；⑤ m_T ≥ 1 ⇒ T ≤ 2·bitlen(m₁)；空行只在第 1 轮 break | 每行逐轮核 ③④⑤：单行 5,866／12,954、多行 160／4,318 次调用，0 违例；最多 T 19／299（斐波那契输入），比值 ≤ 0.75 |
| K2 | 单行调用（zrd4 L74、g1 L28、C3 L152／g2cl7 L106、umn_r L254／g2cl7 L65） | T ≤ 2·bitlen(min 非零 \\|x_c\\|)；每轮 ≤ m−1 次整除、≤ (m−1)(m+1) 次乘减 | K1 取 r = 1（第 1 行未被改写） | 同上 |
| K3 | 多行调用（chain6_v6 L518／L524、g2cl7 L133） | **OPEN** | 第 r ≥ 2 行的 m₁⁽ʳ⁾ 是改写后的元；缺 A·U 中间元位长的显式界。int_kernel 不是 Bareiss（无分数、无整除消去），是整数幺模列变换（逐行 Euclid） | 位长增长（输出 − 输入）：自然 ≤ 5 位；定向 m2_first ≤ 62、g7 ≤ 82 位（输入 ≤ 21 位）；单行自然／定向 ≤ 1 位 |
| LG1 | zrd4 L64（`lagrange`） | T ≤ 2·log₃ S₀ + 2，S₀ = min(‖b₁‖², ‖b₂‖²) | 第 i ≥ 2 轮：b₂ = a（上一轮 b₁），b₁ = b 已对 a 尺寸约化，\\|⟨a,b⟩\\| ≤ ‖a‖²/2；c = a − q b。q = 0 ⇒ c = a 不换；\\|q\\| = 1 ⇒ ‖c‖² = ‖a‖² − 2\\|⟨a,b⟩\\| + ‖b‖² ≥ ‖b‖² 不换；\\|q\\| ≥ 2 ⇒ \\|μ\\| ≥ 3/2，‖a‖² − ‖c‖² ≥ 2‖b‖² > 2‖c‖²，故换时 ‖c‖² < ‖a‖²/3。于是 S_j < S_{j−2}/3（j ≥ 2），整数 S ≥ 1 | 逐轮核 3S_j < S_{j−2}：自然 771、定向 7,161 次，0 违例；最多 T 6／149，比值 ≤ 0.50／0.41 |
| Z1 | chain6 L169（chain6_v6 L316 同，AST 相等） | 陪集恰 2^(r−1)（r = 3、4、5 → 4、8、16；zr_stress r = 2 → 2）；每陪集候选 \\|cand\\| ≤ 1 + 2·C(r,2) + r = r²+1 | `product` 对 len(Mrel) 个二元组，len(Mrel) = r−1 由 zrd4 L80／g1 L31 的秩断言保证（且 floor z ≠ floor z + 1，各组互异）；cand 来自 L180–186 三类 | 逐次核：自然 2,917、定向 2,159 次，陪集数全部相等；cand 最多 5／10／17／26，恰顶界 |
| V1 | f5int L14–17（`v5`） | 轮数 = v₅(x) ≤ log₅ x；每次 F5int ≤ 1 次 v5 | 调用点 F3 L40、U3 L53 的 x = (5 的倍数)/5 ≥ 1（F5int L83 断言全非零）；x = 0 不可达；F5int 各分支至多经一次 F3 的 D5 = 1 支或一次 U3 | 自然 858、定向 2,813 次 0 违例；v₅ 最多 1／301 |
| L1 | zrd4 L46（`lll`） | 交换 ≤ log_{4/3} Φ₀（引 Q054-A00 PROOF 的势函数）；while 轮数 ≤ 2·交换 + n − 1 | 每轮 k+1 或交换（k 至多减 1） | 自然 1,048、定向 5,791 次 0 违例 |
| C1 | CL6 C3 绑定 | 本地 C3 L489–495 ≡ 冻结 L149–155（前提 L146 成立） | b1 = 冻结 `relation_basis` 的 R[0]，是饱和格基向量 ⇒ gcd = 1 ⇒ c = b1；L493–495 与 L152–154 同式（n = 5 = range(5)）；`solve` AST 相同；L498 与 L155 同断言；本地只多诊断。差别：本地不断言 L146（只记录），冻结断言 | 每次降秩在同一帧执行冻结段原文：58/58 同 A、x、r；L146 58/58；c = b1 58/58 |

位成本：ZR 读出、LLL、Lagrange 都用 Fraction 精确运算，次数界如上，位操作总数未签（同 A4／A5 口径）。`ext_unit`（ZR 收尾的迭代 Euclid）不在本件目标内，未签。

### 4.6 运行（`logs/`）

| 运行 | 仪器 | 主要计数 |
|---|---|---|
| CL6 sample 49×12、signed 49×12、edge 2/20、zr 7/400 | sys.monitoring：范围内具名函数 PY_START 逐次计数；目标函数局部 LINE＋PY_RETURN | 输出与 Q122／Q109 逐行相同；int_kernel 4,060、lagrange 447、lll 424、v5 858、F5int 2,182、zr_readout 1,969、C3 降秩 58 |
| CL7 chain 45×8、stress 2/300、edge 3/20 | 同上 | 输出与 Q122 逐行相同；m2_first.int_kernel 1,942、g7.int_kernel 24、lagrange 324、lll 624、chain6.zr_readout 948（r3 324、r4 316、r5 308） |
| 定向 240 秒（种子 124，直调冻结 q058 函数与 f5int） | 同上 | 单行核（含斐波那契、混号、零元）、多行核（含相关行）、Lagrange（含斐波那契近平行对）、relation_basis r = 3／4／5、zr_readout r = 3／4／5、v5（5^k，k ≤ 300）、F5int 各分支（m0、m2、m3、U3-2+1／T0／T1／T2）|

'''
t = t[:i0] + sec44 + t[i0:]
rep('4. **ZR／kernel**：`zrd4.lagrange` L64、`m2_first.int_kernel` L135、`g7.int_kernel` L87、2^(r−1) 陪集数、f5int `v5`。',
    '4. **ZR／kernel**（本版）：Lagrange、陪集数、v5、单行核、C3 绑定已签 TEST（待 A00 验收）；多行 int_kernel 位长增长 OPEN（6.0c、7.0c）；Fraction 位成本未签。')
rep('5. **实现改动（已裁定、待落实）**：CL6 改调冻结 C3（6.7）；', '5. **实现改动（已裁定、待落实）**：CL6 改调冻结 C3（6.7；本版已给逐行等价＋回归，A00 可改认此为绑定）；')
rep('| N=6 | 4 | 3 | 6 | 0 | 13 |', '| N=6 | 4 | 7 | 2 | 0 | 13 |')
rep('| N=7 | 3 | 7 | 11 | 1 | 22 |', '| N=7 | 3 | 10 | 8 | 1 | 22 |')
rep('| **合计** | **9** | **11** | **17** | **4** | **41** |', '| **合计** | **9** | **18** | **10** | **4** | **41** |')
rep('对 v0.5（PROOF 9、TEST 10、OPEN 18、GAP 4）：OPEN → TEST 1 行（A3）。A4、A5 仍按最弱项记 GAP（行内算术次数 TEST、位成本 OPEN）。',
    '对 v0.6（PROOF 9、TEST 11、OPEN 17、GAP 4）：OPEN → TEST 7 行（6.4、6.5、6.6、6.7、7.7、7.8、7.9）。6.0c、7.0c 仍 OPEN；A4、A5 仍按最弱项记 GAP。')
rep('N=6：PROOF 4、TEST 3、OPEN 6、GAP 0。', 'N=6：PROOF 4、TEST 7、OPEN 2、GAP 0。')
rep('N=7：PROOF 3、TEST 7、OPEN 11、GAP 1。', 'N=7：PROOF 3、TEST 10、OPEN 8、GAP 1。')
open(OUT, 'w').write(t)
# recount statuses from the tables
import re
cnt = {}
for x in t.split('\n'):
    m = re.match(r'\| (6\.\d+[a-z]?|7\.\d+[a-z]?|A\d|L) \|', x)
    if m: cnt[m.group(1)] = x
print(len(cnt), 'rows')
