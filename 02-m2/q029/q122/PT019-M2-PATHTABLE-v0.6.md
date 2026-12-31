# PT019-M2-PATHTABLE v0.6 · M2 无扫描全链路径表（CL6／CL7）＋ A49 真实调用图

2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q122-A03.md`
依据：Q116-A00 第 4 项（C45 → A49 → ZR／kernel；先查清实际可达，再逐项签界）。上一版 = `q119/PT019-M2-PATHTABLE-v0.5.md`（v0.5）。
本版只改共用段 A3–A5（A49）并加 §4.1–4.3（A49 调用图、签界、覆盖）；N=6、N=7 各行与 v0.5 逐字相同。
只在沙盒读代码、跑插桩，关网；未动 K11、未动办公室 PC；冻结件只读未改（`linecheck122.py`：5 个文件 SHA 相符、38 处 file:line 引用含所引记号，rc 0）。状态词：PROOF（引主席卡）／TEST／OPEN／GAP／COUNTEREXAMPLE。本件 Hesper 自推或引候选件的界一律记 TEST，不记 PROOF。

## 0 · 结论

- 共 **41 行**（N=6 13 行、N=7 22 行、共用 6 行），行数不变。
- 按行状态（取该行最弱一项）：**PROOF 9、TEST 11、OPEN 17、GAP 4、COUNTEREXAMPLE 0**（v0.5：9／10／18／4；A3 由 OPEN 改 TEST）。
- **A49 真实调用图**（`PT019-Q122-A49-CALLGRAPH.tsv`）：poly45 v2 包 3 个模块共 38 个定义（36 个函数含嵌套 `visit`、1 个数据类 `Selection`、`main`）＋3 个模块体。`selector.select` 静态闭包 37 个（除 `main`）；运行时**全部 36 个函数都到达**：自然链到达 **29**，只由长输入／定向输入到达 **7**（`plane_time`、`lattice.coordinates`、`poly45.rule／polygons／clip／egcd／area2`，即 plane-middle／plane-low 的整条 poly45 路径）；`main` 只在 `__main__` 块，静态不可达。
- **自然链的 A49 分支**：CL6（sample 49×12、signed 49×12、edge 2/20）与 CL7（chain 45×8、edge 3/20、stress 2/300）共 4,398 次 A49 调用，去重并入 Q109 `run/out` 后 670 个输入：finite 489、middle-babai 47、rank1 85、rank2 22、rank3 27；**rank4、rank3-Z14、plane-middle、plane-low 自然命中 0**。rank4／rank3-Z14 由定向随机 754 组触到；plane-middle 由 Q090 斐波那契族 56 组、plane-low 由 35 个短样本触到；70 个长 plane-low 平面输入全部转 rank1。
- **签界（TEST）**：A3 的三个网格数 **6,083／649／4,250** 从代码推出（§4.2），观测 L135 最多 6,083、L144 最多 649，恰好顶到界、0 违例；L146（13..24）在全部运行中**未执行**（0 次），4,250 只有代码推导。A4／A5 的 poly45 **算术操作次数**有显式界：标签／多边形／裁剪数是只依赖 D 的常数（plane-middle 由 L178 断言保证，最坏 Z=7：T ≤ 3,634,866；plane-low 依 Q075 的 D ≤ 470,084：T ≤ 2,751,201,114），另加一次 egcd ≤ 2·bitlen(max(|a|,|b|)) + 3 次除法与 `reduced_plane` 二维 LLL ≤ log_{4/3}(5·4^B) + 1 轮（B = 输入分量位长），合计对 L 线性。**位成本 OPEN**（§4.2 理由）。
- 自然 `rule` 覆盖 0 与长 plane-low 两个 **GAP 不变**（无新证据）。

## 1 · 绑定版本

同 v0.4 §1（`q115/linecheck115.py` 中的完整 SHA）。本件另核 C45 读取器 8 个模块（`/workspace/work/pt019/q109/run/ext/c45/reader/`，SHA 与 cl7load v3.1 清单一致）：t7 da69f104…、q41_layers 733b8e0f…、q4 e67b0aa4…、rank3 f5667b06…、selector 98b3f0ff…、selector7 34586891…、sub 4e59fbf8…、pairs 671d3326…。以下 C45 行号都指各模块自己的文件行号。

## 2 · N=6（CL6）路径表

入口：u → `m2_first.entry` → `d_all_fail` → `lifts` → `chain6_v6.handle` L507 → 按 dim L 分派。

| ID | 分支（条件） | 入口 file:function:line | 枚举／循环对象 | 界的类型 | 状态（出处） | 剩余义务 |
|---|---|---|---|---|---|---|
| 6.0a | E₆ 判定 | `m2_first.entry` L47 → `tfn_sr.has_relation` L89 | **登记**：域 = 10 对 (i<j≤5) × 折叠行 ≤4 个，h ∈ [−4,4]^{≤4}，按 h₁=前 2 行、h₂=后 ≤2 行折半；计数 = 每对生成 ≤ 9²＋9² = 162 个余数和、≤ 81 次查表，共 ≤ 2,430 次；覆盖依据 = h ↦ (h₁,h₂) 是盒的双射，h·rows ≡ 0 (mod d) ⇔ s₁ ≡ −s₂，标志位 bit2 排除 h=0，故与盒内穷举等价（L96–110） | 冻结常数盒 | 定义 PROOF（Q051-A00 §1）；盒按 Q116-A00 §2 登记完 **TEST** | A00 验收登记 |
| 6.0b | (d) 全失败 | `m2_first.d_all_fail` L72／`mu` L59 | **登记**：域 = 10 对 × Box(4)⁴（`BOXK` L56，`itertools.product`）；计数 = 10 × 6,561 = 65,610 次 4 项内积，命中项再乘 ≤4 个 Fraction 系数；覆盖依据 = 对盒穷举求和，就是 B1-7 v1.1 §4.2 的 μ_ij 定义本身，与 r₆^k 比较用精确 Fraction | 冻结常数盒 | 定义 PROOF（Q051-A00 §1）；登记 **TEST** | 同上 |
| 6.0c | 提升 L(u)、基、饱和核 | `m2_first.lifts` L102、`basis_rows` L118、`int_kernel` L127 | **登记**：提升域 = 4 对 (i,5) × (Box(4)⁴∖0)（`BOXH` L99）；计数 = 4 × 6,560 = 26,240 次同余检；`basis_rows` 对去重后 ≤ 26,240 个向量各做一次 ≤5 行精确秩；覆盖依据 = 对盒穷举（L1 定义）。`int_kernel` L135 `while True` 无显式次数 | 盒冻结常数；核位长相关 | 盒登记 TEST；核 **OPEN** | 签 int_kernel 迭代界（ZR／kernel 段） |
| 6.1 | dim L = 0 | `handle` L509（断言排除） | 无 | — | PROOF（Q051-A00 §1，E0(6)） | — |
| 6.2 | dim L = 4：K1／R12 | `handle` L510–522；K1 断言 L513；现行实现 L516 跑四种删法 | 裁定后：**单删一次** | 冻结常数 | 数学 PROOF（Q051-A00 §1）；删法规则已裁定（Q116-A00 §2：规范顺序固定单删）；本版取「`basis_rows` 规范序（L118 排序键）删末行」，即 drop = 3，与 CL7 `threefcl7.reduce12` 缺省（删末行）同一口径；实现仍跑四删 **OPEN** | 链改为单删 drop=3 并回归 |
| 6.3 | UMN-r 法向 τ | `umn_r` L236，τ 循环 L256 | τ ≤ 11 | 冻结常数式 | **PROOF**（Q051-A00 §1，引理 W） | — |
| 6.4 | 中心 F5 → F5-INT | `f5_time` L187 → … → `f5int.F5int` L82 | α 步；`v5` L16 | α PROOF；v5 位长 | α PROOF（Q075-A00 §1）；适配 TEST；**OPEN** | 签 v5 次数 |
| 6.5 | 秩 4 ZR（dim L=1） | `relation_basis` L284 → 冻结 `zrd4.relation_basis` L72；`zr_readout` L309 | 8 个陪集；LLL 交换 | 陪集冻结常数；交换位长 | PROOF（Q054-A00 §1）；回归 TEST；陪集数 **OPEN** | 签 2^(r−1) 口径 |
| 6.6 | 秩 3 ZR（dim L=2） | `zrd4.lagrange` L61 | 4 个陪集；L64 `while True` | Lagrange 无显式次数 | ZR-D(3) PROOF（Q051-A00 §2）；**OPEN** | 签 Lagrange 步数界 |
| 6.7 | ZR 失败 → C3 降秩 | 规范绑定（Q116-A00 §2）：冻结 `zrd4.chain_noscan` L136 的 C3 段 L146–155（L146 调 `failure_ok` L83、`M.int_kernel([b1], r)`、`C.solve`）；现行测试链用本地 C3 `chain6_v6` L489–499（另做 b1/g 归一与诊断） | 降秩 ≤2 | 冻结常数 | 界 PROOF（Q054-A00 §1–2）；绑定目标已裁定；测试链尚未改调冻结 C3 **OPEN** | 链改调冻结 C3（或逐行证等价）后回归 |
| 6.8 | 秩 2，‖x‖₁ > 15L | `certify2` L223 → `lr2sq_time` L176 | 闭式 | egcd 位长 | **PROOF**（Q051-A00 §1） | — |
| 6.9 | 秩 2 阈下（A49） | `certify2` L227 → `a49_select` L373 | 见 A1–A5 | 见 A1–A5 | **TEST**（Q110-A00 §1） | 随 A1–A5 |
| 6.10 | 闭整数验收 | `check6` L128、`ok_closed` L197、`_cert` L334 | 5 行 | 冻结常数 | **PROOF**（Q051-A00 §1；Q106-A00 §1） | — |

N=6：PROOF 4、TEST 3、OPEN 6、GAP 0。

## 3 · N=7（CL7）路径表

入口：u → `g7.entry` → `g7.d_fails_all` → `g7.lifts` → 分派。

**缺的处理器（Q116-A00 §2 第 6 项，列 OPEN）**：CL7 没有从 u 出发的分派函数。须新写 `dispatch7(u)`：lv = `g7.lifts(u)`，d = `g7.rank(lv)`；d=0 → 断言失败（E0(7)）；d=1,2,3 → 现 `g2cl7.chain_zr`（今只由抽样器 `mode_chain` L118 调，L120 只抽 {3,2,1}）；**d=4** → `basis_rows`＋`int_kernel` 得 6×2 的 A，直入 `threefcl7.certify`；**d=5** → K1 范数断言＋`threefcl7.reduce12(u, lv)` 单删（drop=None 即删末行）→ `certify`，替换 `check` L48 的「五删取最佳」。

| ID | 分支 | 入口 | 枚举／循环对象 | 界的类型 | 状态（出处） | 剩余义务 |
|---|---|---|---|---|---|---|
| 7.0a | E₇ 判定 | `g7.entry` L33 → `SR.has_relation` | **登记**：15 对 × 折叠行 ≤5 个，h₁ = 前 2 行、h₂ = 后 ≤3 行；计数 = 每对 ≤ 9²＋9³ = 810 个余数和、≤ 81 次查表，共 ≤ 13,365 次；覆盖依据同 6.0a | 冻结常数盒 | 定义 PROOF（Q048-A00 §3）；登记 **TEST** | A00 验收登记 |
| 7.0b | (d) 全失败 | `g7.d_fails_all` L40 | **登记**：15 对 × Box(4)⁵（`BOX` L26）；计数 ≤ 15 × 59,049 = 885,735 次 5 项内积（首个通过对即返回 False）；覆盖依据 = 穷举求 μ_ij（整数放大 4^K，`THR` L25 同放大），精确整数比较 | 冻结常数盒 | 定义 PROOF（Q048-A00 §3）；登记 **TEST** | 同上 |
| 7.0c | 提升、基、核、分派 | `g7.lifts` L53、`basis_rows` L77、`int_kernel` L83（L87 `while True`） | 提升 5 × 59,048 = 295,240 次同余检（`in_V` 断言）；`basis_rows` ≤ 295,240 次 ≤6 行精确秩；核无显式次数 | 盒冻结常数；核位长 | 盒登记 TEST；**分派缺件 OPEN**（缺 `dispatch7`，见上）；核 OPEN | 写 `dispatch7`；签核迭代界 |
| 7.1 | dim L = 0 | 缺 `dispatch7` 的 d=0 断言 | — | — | 数学 PROOF（Q048-A00 §3）；处理器缺 **OPEN** | 加断言 |
| 7.2 | dim L = 4 | 缺 `dispatch7` 的 d=4 支（今只有 edge 模式 L166 直调 `certify`） | 同 7.11／7.12 | — | 数学 PROOF（Q048-A00 §3、Q042-A00 §3）；edge 3,173 次 TEST（Q111）；从 u 起的处理器缺 **OPEN** | 写 d=4 支并回归 |
| 7.3 | dim L = 5：K1／R12 | 缺 `dispatch7` 的 d=5 支；现 `threefcl7.check` L42 五删取最佳（L48），`reduce12` L18 | 裁定后单删一次 | 冻结常数 | 数学 PROOF（Q046-A00 §1–2）；删法已裁定（Q116-A00 §2），取删末行（`reduce12` 缺省）；无 K1 断言；Q111 绑定下未运行 **OPEN** | 写 d=5 支：K1 断言＋单删＋回归 |
| 7.4 | W(7) τ | `umn_r7` L47 | τ ≤ 19 | 冻结常数式 | **PROOF**（Q062-A00 §1–2） | — |
| 7.5 | W6 中心 | `umn_r7` L72 → `w6` L30 → `a49_w6` L61 | 见 A1–A5 | 见 A1–A5 | **TEST**（Q113-A00 §1） | 随 A1–A5 |
| 7.6 | 秩二中心 | `certify` L32 → `w6_time` L72 | 同上 | 同上 | **TEST**（Q113-A00 §1） | 同上 |
| 7.7 | 秩 5 ZR | `rel_basis` L77 → `g1.relation_basis5` L26；`chain6.zr_readout` L162 | 16 陪集；LLL 交换 | 陪集常数；交换位长 | PROOF（Q057-A00 §1、Q062-A00 §1–2）；陪集数 **OPEN** | 签 2^(r−1) 口径 |
| 7.8 | 秩 4 ZR | `zrd4.relation_basis` L72 | 8 陪集 | 同上 | PROOF（Q062-A00 §1）；**OPEN** | 同上 |
| 7.9 | 秩 3 ZR | `zrd4.lagrange` L61（L64） | 4 陪集；Lagrange | 无显式次数 | PROOF（Q062-A00 §1）；**OPEN** | 同 6.6 |
| 7.10 | ZR 失败 → C3 | `fail_bound` L80；C3 L101–111 | 降秩 ≤3 | 冻结常数 | 界 PROOF（Q062-A00 §1）；实现 **TEST**（Q111） | 随 7.0c 核界 |
| 7.11 | 秩 2，‖x‖₁ > 21L | `certify` L35–36 → `lr2sq` L27 | 闭式 | egcd 位长 | **PROOF**（Q042-A00 §3；Q062-A00 §1） | — |
| 7.12 | 秩 2 阈下：配对分子枚举 | `d4cl7.witness` L19（L20–24） | ≤ 5Σu−15 候选 | 输入相关扫描 | 命中保证 PROOF（Q075-A00 §5、Q080-A00 §2）；**OPEN** | 直接构造（Opus）／精确算法（Neon），Q116-A00 §3 |
| 7.13 | C45 兜底调用点 | `d4cl7.witness` L25 → `c45_fallback` L95 → `c45_read` L379 → `t7.read` L73 | 见 7.13a–e | — | 本件：自然链 `t7.read` 0 次（§3.3）；强制 500/500、定向 166/166 全部 7·min ≥ D（TEST）；不可达性未绑调用点 **GAP**（Q113-A00 §3） | 绑定 Q075 存在性依赖，或保留兜底并补全 7.13d |
| 7.13a | 等距与网格锚点 | `t7.read` L80（等距）、L83–87（`certified_anchors` L37 → `grid_time` L27 → `phase_mask` L22） | **界 B1–B2（TEST）**：锚点元组 ≤1 个，L83 循环至多 1 轮（首轮即 return 或 raise）；`grid_time` 对 6 个速度各调 `phase_mask` 一次，每次 k = 1…⌊q/2⌋，q ∈ {343,1183,1274,2197,4459}，故 ≤ 6 × 2,229 = 13,374 次相位检；观测 L29 ≤ 7 次表头 | 冻结常数 | 迭代界 TEST；网格覆盖（锚点公式正确）待预印本审 **OPEN**（v0.3 c2/c3） | 预印本审定 |
| 7.13b | 化秩三（`to_rank3`） | `t7.read` L89 → `q41_layers.to_rank3` L24：`q4.complete_basis` L8（L11 while）、`q4.lll_pairs` L40（L43 while，δ=1）、`q4.gso` L32、`selector7.safe_center` L77、`selector.nearby_lattice_preimage` L99、`selector.extend_relations` L122、`rank3.solve` L39 | **界 B3–B7（TEST）**：L27 外循环 ≤4 轮；**c5 = 引理 C5-E：L11 迭代 ≤ 2·bitlen(v₁)**；L19–25 高斯–约当 6×12 定长；`nearby_lattice_preimage` ≤5 次取整＋4 角；`extend_relations` ≤3 次尺寸约化；`rank3.solve` ≤6 列消元。c6 = `lll_pairs` | c5 位长线性（TEST）；c6 位长显式（PROOF）；其余常数 | **TEST**（c6 PROOF，Q075-A00 §1）；`sub.col_hnf` L64、`rank3.relation_basis` L13、`rank3.lll` L31 **静态不可达**，移出本行（TEST，§3.2） | Fraction 位成本另签（§3.5） |
| 7.13c | 小跑者与安全中心 | `selector7.safe_center` L77（r≥2：`primitive_direction` L45、`small_runner_time` L63） | **界 B8–B9（TEST）**：c7 = `primitive_direction` ≤ C(6,r) ≤ 20 个列组，每组一次 r×r 消元；c8 = `small_runner_time` 候选时刻 ≤ 2·Σ_{s∈reduced} s ≤ 2(r+1)·isqrt((6−r)²·BOUNDS[r])，r=2 时 ≤ 462、r=3 时 ≤ **4,168**（BOUNDS 由 `determinant_bounds` L23 算出 = (1,17,378,30184,4621925,2038268925)） | 冻结常数（由 L90、L92 两断言保证；断言不成立即抛错，不进循环） | 迭代界 TEST；断言恒成立（c7/c8 覆盖）待预印本审 **OPEN** | 预印本审定 c7/c8 覆盖 |
| 7.13d | 秩三层与格线（`layered`） | `t7.read` L95／L98 → `q41_layers.layered` L39（L51 层 product、L63 格线、L65–66 30 条件）、`centre_layer` L88 | 层数 = Π_{i=1..3} \|ints_open(box_range(a_i))\| ≤ Π_i ⌈(5/7)‖a_i‖₁⌉；每层格线 ≤ (5/7)‖b₂*‖₁／\|b₂*\|² ＋ 1；每线 30 个条件定长 | 逐输入精确计数式；**无对输入大小的先验界** | 观测全部 ≤ 计数式（定向 7 次调用，层表头最多 8）TEST；c10 **OPEN**（‖a_i‖₁ 缺以 v 的位长表示的界；`to_rank3` 不像 `selector7.select` L128 那样断言行列式 ≤ BOUNDS） | 给 ‖a_i‖₁ 或行列式的证明界，或在 `to_rank3` 路径上补等价断言 |
| 7.13e | C45 内守卫不可达支 | `selector7.small_runner_time` L66–67（count = 6 → C45 五速 `selector.select` → `select_large`、`selector.safe_center`、`sub.normals`／`feasible_point`／`det`／`solve`、`pairs.det`）；`layered` 的 closed 模式（`closed`、`ints_closed`） | 无 | — | **TEST**（守卫论证）：count = 6 需 \|reduced\| = 5，而 L92 断言 \|reduced\| ≤ r+1，`to_rank3` 只在 r ≤ 3 调 `safe_center`（L27／L30），故 ≤4；`t7.read` 两处调 `layered` 都用缺省 mode="strict"。本件全部运行中这 10 个函数调用 0 次 | — |
| 7.14 | 闭整数验收 | `d4cl7.ok` L18、`accept_strict` L87、`_cert` L334 | 6 行 | 冻结常数 | **PROOF**（Q062-A00 §1；Q106-A00 §1） | — |

N=7：PROOF 3、TEST 7、OPEN 11、GAP 1。

### 3.1 C45 调用图摘要（全表 `PT019-Q119-C45-CALLGRAPH.tsv`）

- **读时可达（26）**：t7.read、certified_anchors、grid_time、phase_mask、exact_result；q41_layers.to_rank3、layered、centre_layer、box_range、ints_open、strict、frac；q4.complete_basis、lll_pairs、gso、proj、dot；selector.nearby_lattice_preimage（含嵌套 error_squared）、extend_relations、combination；selector7.safe_center、primitive_direction、small_runner_time；rank3.solve、rank3.gso。
- **只在加载时（7＋8 个模块体）**：selector.small_table、selector.safe（small_table 的断言用）、selector.Selection、selector7.determinant_bounds、next_bound、selector7.Selection、t7.Result。
- **守卫不可达（10）**：见 7.13e。
- **静态不可达（31）**：pairs.int_kernel（含 colop／swap）、prim、good、fourth；q4.read、window、dist；q41_layers.pairsum；rank3.relation_basis、lll、setup、layers、section、vertices、readout、znorm、cross；selector7.select；sub.col_hnf（含 colop／swap）、integer_lift、sub_lattice、check、mother_layers、minors_gcd、gram、q4inv、znorm。

### 3.2 不可达的论证（TEST）

`static119.py` 对 8 个模块做 AST 闭包：解析本地定义、`import m`、`from m import f`、模块级别名（`dot = q4.dot`）、嵌套定义，以及以值传递的函数（Name／Attribute 读取）；`if __name__ == "__main__"` 块不计入加载期。从 `t7.read` 出发的闭包有 39 个函数，从 8 个模块体出发的闭包有 12 个节点，两者之外的 32 个定义在 C45 包内没有调用者链可达；其中 `selector7.Selection` 只是类体在加载时执行（定义数据类），从未实例化，表中记为加载期，余 31 个记为静态不可达。动态调用不能绕开这一点：cl7load v3.1 的内置表与 AST 闸拒绝 `getattr`／`eval`／`exec`／`globals`／`vars`／`compile` 和非白名单的下划线属性（cl7load L14–15、L82），且包外调用者只有 `CL7.c45_read`（L379）一处入口。动态插桩与静态闭包一致：31 个函数在全部 6 组运行中调用 0 次。

### 3.3 插桩运行（`logs/`）

| 运行 | 仪器 | C45 `t7.read` 调用 | 路由 |
|---|---|---|---|
| 自然 chain 45×8、46×8 | sys.monitoring PY_START（C45 代码对象精确计数；setprofile 版因墙钟超限中止，见卡 §4） | 0（输出与 Q111 逐行相同） | — |
| 自然 edge 3/20 | sys.setprofile | 0 | — |
| 自然 stress 2/300 | sys.setprofile | 0 | — |
| 强制 500（seed 7／452／20000，与 Q111 c45force 同集） | setprofile＋局部 LINE 计数 | 500 | 全部 `read at rank 0` |
| 定向 166（`dirsearch119.py` 种子 119、90 秒，另加等距 1..6） | 同上 | 166 | equal-spacing 1、grid-1274 40、grid-2197 27、grid-4459 40、rank 1 22、rank 2 18、rank-3 18 |

### 3.4 签界与核对（TEST，自代码推出）

| # | 位置 | 迭代界 | 证明要点 | 观测最大（表头命中，while = 迭代＋1） |
|---|---|---|---|---|
| B1 | t7 L83 | ≤1 轮 | `certified_anchors` 每个分支至多返回 1 元组；循环体必 return／raise | 1 |
| B2 | t7 L22–29 | ≤ 6 × 2,229 次 | k 跑 1…⌊q/2⌋，q 取 5 个冻结锚点之一；`lru_cache` 只会更少 | L29：7 |
| B3 | q41 L27 | ≤4 轮 | `range(4)` | 4 |
| B4 | **q4 L11（c5）** | **≤ 2·bitlen(v₁)** | v 正且互异，y 恒非负；每轮主元 m_k = 非零最小值，其他项取模后 < m_k，故 m_{k+1} < m_k；上一主元在下一轮被 m_{k+1} 取模，余 m_k − m_{k+1} > 0（否则二者相等），所以 m_{k+2} ≤ m_k − m_{k+1} < m_k／2。由 m₀ = v₁ < 2^b 得迭代数 ≤ 2b | 强制：9（bitlen ≤14，界的比值 ≤0.444）；定向：6（比值 ≤0.800）；0 违例 |
| B5 | selector L105–118 | ≤5 次取整＋4 角 | `count = len(lifts) ≤ 5`；2×2 角 product | 4 |
| B6 | selector L130 | ≤3 | relations ≤3 | 3 |
| B7 | rank3 L44–48 | ≤6 列 × ≤6 行 | 定维消元 | 每次调用表头累计 L44：7、L48：42 |
| B8 | selector7 L48（c7） | ≤ C(6,r) ≤ 20 | `combinations(range(6), r)` | 20 |
| B9 | selector7 L68–70（c8） | ≤ 2(r+1)·isqrt((6−r)²·BOUNDS[r]) ≤ 4,168 | L92：\|reduced\| ≤ r+1；L90：max u ≤ isqrt(…)；每速度 s 跑 s 个 index × 2 个端点 | L69：8 |
| c6 | q4 L43 | 位长显式 | **PROOF**（Q075-A00 §1） | 强制 84；定向 47 |
| B10 | q41 L51（c10 层） | **OPEN** | 只有逐输入计数式 Π\|ints_open(box_range(a_i))\| | 8（≤ 计数式，全部 rank-3 读出成立） |
| B11 | q41 L63（c10 格线） | **OPEN** | 计数式 (5/7)‖b₂*‖₁／\|b₂*\|² ＋ 1 | 2 |

### 3.5 未签的部分

- c10（B10、B11）：缺 ‖a_i‖₁ 对输入位长的界。
- 全部 C45 读时代码用 Fraction 精确运算，定维，但**位成本**（分子分母的位长增长）本件未签；属位长多项式类，待与 A49 位成本一并签。
- 7.13 调用点 GAP 不变；强制集只覆盖 rank-0 路由，rank 1–3、layered、网格、等距只由定向 166 组覆盖，无自然链样本。

## 4 · 共用行（A49 内部与加载器；A3–A5 本版改写）

| ID | 分支 | 入口 file:function:line | 枚举／循环对象 | 界的类型 | 状态（出处） | 剩余义务 |
|---|---|---|---|---|---|---|
| A1 | finite | `selector.select` L182（补位 L189 ≤4）→ `short_input` L44、`finite_table` L39 | 冻结表 finite.json | 冻结有限表 | **PROOF**（Q070-A00 §4；Q051-A00 §1） | — |
| A2 | rank4／rank3-Z14／middle-babai | `geometric` L153（L160、L167、L175） | HKZ、LLL、SVP 节点、egcd | a3 位长显式；a4 位长显式；a5、a6 冻结常数 | **PROOF**（Q084-A00 §1 a3；Q070-A00 §1 a4–a6）；本件 rank4 518、rank3-Z14 10、middle-babai 47＋91 次全部闭证书通过（TEST 旁证） | — |
| A3 | low_relation：rank3／rank2／rank1 | `low_relation` L122 → `centre_grid` L85（L88 分母循环、L92 product、L94 列循环；调用 L135、L144、L146） | **签三数（TEST，§4.2）**：每次调用格点数 ≤ Σ_{d∈ds} d^k，k = len(base)：L135 k=3、ds=(2,6,4,12,11,10,9,8,7,5,3) → **6,083**；L144 k=2、同 ds → **649**；L146 k=2、ds=13..24 → **4,250**；每格点内层 L94 ≤ 5 列；L89 跳过只会更少 | 冻结常数式 | **TEST**（代码推导＋观测：L135 233 次调用最多 6,083、L144 195 次最多 649，0 违例；L146 0 次执行）；低层 egcd／image_basis 次数 PROOF（Q084-A00 §1，每次 select ≤ 24λ+8L+200、≤ 1512λ+7956） | A00 验收三数；L146 可达见证（或不可达证明） |
| A4 | plane-middle | `geometric` L177 `reduced_plane` L115（`lll` L124）→ L178 断言 D ≤ MIDDLE_BOUNDS[Z] → `plane_time` L106 → `poly45.rule` L42（`polygons` L27、`clip` L10、`egcd` L6／while L8） | 标签 c_i（引理 LB）、前缀候选 T、满标签 N₅、clip ≤ 2T；egcd；二维 LLL | 候选／多边形：只依赖 D 的常数（L178 断言）；egcd、LLL：对 L 线性；位成本未签 | 算术次数 **TEST**（§4.2：Q087-A02-v2-FIX1 §1–3 PROOF 候选＋Q091 PASS，Hesper 对 v2 代码逐行核、91 次 polygons 观测 0 违例）；位成本 **OPEN**；自然 rule 命中 0 **GAP**（Q113-A00 §3） | 位成本显式界；可达自然见证或不可达证明 |
| A5 | plane-low | `low_relation` L143 `reduced_plane` → L150 → `plane_time` | 同 A4；D ≤ 470,084（Q075） | 同 A4（D 界是定理，代码不断言） | D 与包络 PROOF（Q075-A00 §2）；算术次数 **TEST**（同 A4，T ≤ 2,751,201,114）；位成本 **OPEN**；长 plane-low **GAP**（Q110-A00 §2、Q113-A00 §3；本件 70/70 长平面输入仍转 rank1） | 同 A4；长样本见证或不可达证明 |
| L | 加载器 | cl7load v3.1 `CL7` L343、`_cert` L334 | 包 SHA、AST 闸 | 冻结常数 | 限域工程验收（Q084-A00 §2）；内省完备性 **GAP** | 另验内省路径 |

共用：PROOF 2、TEST 1、OPEN 0、GAP 3。

### 4.1 A49 调用图摘要（全表 `PT019-Q122-A49-CALLGRAPH.tsv`）

- **自然链到达（29）**：selector.select、short_input、finite_table、safe、geometric、low_relation、first_center、centred、centre_grid、time_at、reduced_plane；lattice.dot、sub、combo、identity、egcd、bezout、affine_integer、kernel、gso、project、image_basis、lll、shortest_coeff（含嵌套 visit）、hkz、dual、nearest、lift_projection。
- **只由长输入／定向输入到达（7）**：selector.plane_time；lattice.coordinates；poly45.rule、polygons、clip、egcd、area2。
- **加载期**：3 个模块体；数据类 `Selection`（生成的 `__init__` 每次返回时调用）。
- **静态不可达（1）**：selector.main（只在 `if __name__ == '__main__'`）。cl7load 的 AST 闸与内置表禁用动态绕路（同 v0.5 §3.2），包外入口只有 `CL7.a49_select`。
- **行级未执行**：`low_relation` L146（`centre_grid([p,q],range(13,25))`），全部 1,585 个 A49 输入中 0 次。

### 4.2 签界与核对（TEST）

| # | 位置 | 界 | 证明要点 | 观测 |
|---|---|---|---|---|
| G1 | selector L135 | 格点 ≤ 6,083／次 | normals=[z,z2] 线性无关（z2 = lifts[0] − round(·)z，lifts[0] 在模 z 的像非零）；`affine_integer` 对每个非零权行删一列基（L68），故 `kernel` 给 5−2 = 3 行，`lll` 不改行数；L92 每个未跳过的 d 枚举 d³ 点；Σd³ = 8+216+64+1,728+1,331+1,000+729+512+343+125+27 = 6,083 | 233 次，最多 6,083 |
| G2 | selector L144 | 格点 ≤ 649／次 | 基 [p,q] 两行；Σd² = 4+36+16+144+121+100+81+64+49+25+9 = 649 | 195 次，最多 649 |
| G3 | selector L146 | 格点 ≤ 4,250／次 | 同上，Σ_{d=13}^{24} d² = 4,900 − 650 = 4,250 | **0 次执行** |
| G4 | selector L94 | ≤ 5／格点 | cols = zip(*base)，5 个坐标 | 每次调用累计 ≤ 11,325 表头 |
| P1 | poly45 L33–36 | 每坐标恰 c_i = |p_i|+|q_i| 个标签 | 引理 LB（Q087-A02-v2-FIX1 §1.1，PROOF 候选） | 91/91 次 polygons 独立重算 lo..hi 与 c_i 相等 |
| P2 | poly45 L37 | T ≤ min(Σ_i Π_{j≤i} c_j, (2S³+6S²+12S)/3)；clip ≤ 2T；N₅ ≤ min(Πc_i, 2S²+4S+4) | 引理 ARR v2（同件 §1.3）；S ≤ √5((2D)^{1/4}+√(D+1/4))，对 `lll` δ=3/4 的二维约化基成立（‖p‖⁴ ≤ 2D、‖q‖² ≤ D/‖p‖² + ‖p‖²/4） | 91 次：T 最多 425、N₅ 最多 34，0 违例；S 不超过包络 |
| P3 | 数值总界 | plane-middle 最坏 Z=7：T ≤ 3,634,866、clip ≤ 7,269,732；plane-low：T ≤ 2,751,201,114、clip ≤ 5,502,402,228、rule 扫描 ≤ 5,145,634 | 同件 §3.3 表；plane-middle 的 D 界由 L178 断言保证，plane-low 的 D 界引 Q075-A00 §2 | — |
| P4 | poly45 L8（egcd） | 除法步 ≤ 2·bitlen(max(|a|,|b|)) + 3 | 余数与除数同号，|r_{k+2}| < |r_k|/2（同件 §4.3 口径） | 91 次：最多 9,996 步（界 13,884，比值 ≤ 0.72），0 违例 |
| P5 | lattice L124（`reduced_plane` 的二维 `lll`） | 轮数 ≤ log_{4/3}(‖rows[0]‖²) + 1 ≤ (2B + log₂5)/log₂(4/3) + 1 | 整数行；每次交换后 ‖b₁‖² 乘以 < 3/4（Lovász 失败），‖b₁‖² ≥ 1；二维时每轮要么结束要么交换 | 二维 `lll` 1,039 次（自然重放 507＋长输入 532）：0 违例，比值 ≤ 0.149；最长输入（6,942 位）5,001 轮 |
| — | 位成本 | **OPEN** | 顶点、X、t 的位长界已有（同件 §4.1–4.2：δ(X) ≤ 2(|a|+|b|)Λ³，log₂δ(X) ≤ log₂‖U‖₂ + 57），但 Fraction 每步约分（gcd）在 O(L) 位数上的总位操作数未给显式界；Q090-A00 §1 已撤「位成本对 log‖U‖ 线性」 | — |

### 4.3 运行（`logs/`）

| 运行 | 仪器 | A49 调用 | 分支 |
|---|---|---|---|
| CL6 sample 49×12、signed 49×12、edge 2/20（chain6_v6，A49 = poly45 v2） | sys.monitoring PY_START（A49 代码对象逐次精确计数） | 55＋56＋144 | rank2／rank3；finite／middle-babai／rank1 |
| CL7 chain 45×8、edge 3/20、stress 2/300（Q111 cl7bind） | 同上 | 70＋3,173＋900 | finite／middle-babai／rank1／rank2／rank3 |
| 自然输入重放（去重 670，含 Q109 run/out 四件） | COVERAGE LINE（局部）＋帧参数 | 670 | finite 489、middle-babai 47、rank1 85、rank2 22、rank3 27 |
| 长输入（Q090 斐波那契 56、plane-low 35、pllong 70） | 同上 | 161 | plane-middle 56、plane-low 35、rank1 70 |
| 定向随机 150 秒（种子 122） | 同上 | 754 | finite 108、middle-babai 91、rank1 5、rank2 16、rank3 6、rank3-Z14 10、rank4 518 |

全部 1,585 次重放读出的闭整数证书 6·min ≥ D 成立。

## 5 · 阻塞项（按 Q116-A00 §4 的推进顺序）

1. **7.12**（Opus 直接构造／Neon 精确算法，Q116-A00 §3）。
2. **C45**：c10 层数与格线（7.13d）OPEN；7.13a、7.13c 的覆盖待预印本；位成本未签；调用点 GAP。c5 已签 TEST，col_hnf／rank3 已证不可达。
3. **A49**：A3 三数已签 TEST（待 A00 验收；L146 无见证）；A4／A5 算术次数 TEST、位成本 OPEN；自然 rule 与长 plane-low 两个 GAP。下一步 ZR／kernel。
4. **ZR／kernel**：`zrd4.lagrange` L64、`m2_first.int_kernel` L135、`g7.int_kernel` L87、2^(r−1) 陪集数、f5int `v5`。
5. **实现改动（已裁定、待落实）**：CL6 改调冻结 C3（6.7）；CL6／CL7 单删（6.2、7.3）；写 `dispatch7`（7.0c–7.3）。
6. A00 验收冻结常数盒登记（6.0a–c、7.0a–b）。

## 6 · 状态计数

| 段 | PROOF | TEST | OPEN | GAP | 合计 |
|---|---|---|---|---|---|
| N=6 | 4 | 3 | 6 | 0 | 13 |
| N=7 | 3 | 7 | 11 | 1 | 22 |
| 共用 | 2 | 1 | 0 | 3 | 6 |
| **合计** | **9** | **11** | **17** | **4** | **41** |

对 v0.5（PROOF 9、TEST 10、OPEN 18、GAP 4）：OPEN → TEST 1 行（A3）。A4、A5 仍按最弱项记 GAP（行内算术次数 TEST、位成本 OPEN）。

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
