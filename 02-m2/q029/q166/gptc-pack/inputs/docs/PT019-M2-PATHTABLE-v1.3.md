# PT019-M2-PATHTABLE v1.3 · M2 无扫描全链路径表（CL6／CL7）＋ Q151／Q157 中心分母签署与 M2 阻塞划分

2026-12-09（+08）｜A03 Hesper（代主席）→ A00｜随卡 `PT019-Q158-A03.md`
v1.3 说明：上一版 = `q150/PT019-M2-PATHTABLE-v1.2.md`（v1.2，SHA-256 a93918ec…2d79，Q151-A00 §(a) 接受为 M2 现行底表）。本版只改 6.2、6.4、6.5、6.6、6.7、7.5、7.6、7.7、7.8、7.9、7.10、7.13、7.13a、7.13c、7.13d、A1、A2、A3、A4、A5 二十行的状态／义务栏文字，§0 加 v1.3 结论条、§4.7 加 v1.3 段、§5 加首条、§6 加注、新增 §7（M2 阻塞／非阻塞划分）；**行状态不变**（Q151／Q157 只签分项界、移阻塞清单，不改行状态；只有 A00 签的记 PROOF）；其余各行与 v1.2 逐字相同（生成器 `q158/mk_v13.py`，diff `q158/pathtable_v12_v13.diff`）。依据只取：Q151-A00 §(a)(b)(d)；Q157-A00 §1、§2、§3。6.5–6.7、7.7–7.10 的「待绑定／待替代分母界」已按 Q157 替换。只在沙盒运行，关网，未装任何包；未动 K11、未动办公室 PC；冻结件只读未改。以下 v1.2 原说明保留。
v1.2 说明：上一版 = `q137/PT019-M2-PATHTABLE-v1.1.md`（v1.1，SHA-256 f737153b…702e）。本版只改 6.0c、6.2、6.5、6.6、6.7、7.0c、7.7、7.8、7.9、7.10、7.12 十一行，§0 计数条、§2 入口句与 N=6 计数行（v1.1 该行仍是 v1.0 的 4／7／2／0，与 §6 不符，本版更正为 4／8／1／0）、新增 §4.7（中心分母绑定，Q150 TEST）、§5 与 §6；**行状态不变**（无一条裁定改行状态）；其余各行与 v1.1 逐字相同（生成器 `q150/mk_v12.py`，diff `q150/pathtable_v11_v12.diff`）。依据：Q144-A00「路径表下一版」表；Q147-A00 §(a)(b)；Q148-A00 §(c)；Q149-A00 §2、§4；Q142-A00 §(a)(c)；Q139-A00 §(a)(d)；Q134-A00 §(a)–(c)。本版改动行内 CL6 行号指 chain6_v7（q137，2a784d77…），CL7 指 cl7chain_v4（q132）。状态词同前：只有 A00 签的记 PROOF；Hesper 自推、自测一律 TEST。只在沙盒运行，关网，未装任何包；未动 K11、未动办公室 PC；冻结件只读未改。以下 v1.1 原说明保留。
v1.1 说明：上一版 = `q132/PT019-M2-PATHTABLE-v1.0.md`（v1.0，SHA-256 ec1c12bc…6d77）。本版只改 6.2 行（CL6 R12 四删改固定单删，chain6_v7）、7.12 行末加 Q134-A00 注、§0 计数条、§2 入口句、§5 第 5 项与 §6；其余各行与 v1.0 逐字相同（生成器 `q137/mk_v11.py`，diff `q137/pathtable_v10_v11.diff`）。依据：Q134-A00 §(a)(b)(d)(e)1；Q116-A00 §2（R12 按规范顺序固定单删）；Q051-A00 §1（K1、R12(6) PROOF）。只在沙盒运行，关网；未动 K11、未动办公室 PC；冻结件只读未改。以下 v1.0 原说明保留。
v1.0 说明：上一版 = `q130/PT019-M2-PATHTABLE-v0.9.md`（v0.9，SHA-256 dc0f7e4e…49b4）。本版只改 7.12 行（plane7 v3 接入、chain 46 补跑、族级候选界）、7.2／7.3 两行的 R7 注、§0 计数条、§5 第 1 项与 §6 注；行状态不变，其余各行与 v0.9 逐字相同（生成器 `q132/mk_v10.py`，diff `q132/pathtable_v09_v10.diff`）。依据：Q129-A02（Opus plane7 v3：只改 `polygons()`，引理 W／I，族级候选恰 Σ N_i；待 A00 审）；Q123-A00 §1（R7-EX／R7-COST 限域 PROOF）；Q128-A00 §1（chain 46 待提速后补跑）。只在沙盒运行，关网；未动 K11、未动办公室 PC；冻结件只读未改。以下 v0.9 原说明保留。
v0.9 说明：上一版 = `q126/PT019-M2-PATHTABLE-v0.8.md`（v0.8，SHA-256 54483c33…1755）。本版只改 N=7 的 7.0c、7.1、7.2、7.3 四行、§3 的分派段、N=7 计数行、§0 前两条、§5 第 5 项与 §6；其余各行与 v0.8 逐字相同（生成器 `q130/mk_v09.py`，diff `q130/pathtable_v08_v09.diff`）。依据：Q128-A00 §5（先补 dispatch7 从 u 起的 dim 0／4／5 分派与各入口域检，再落实 R12 固定单删与 K1 断言）；Q116-A00 §2（规范顺序固定单删）；Q046-A00 §1–2（K1、R12 PROOF）；Q048-A00 §3（d=0 由 E0 排除；d=1–3 G(7)-r＋CL7；d=4 Q042；d=5 K1＋R12）。只在沙盒运行，关网；未动 K11、未动办公室 PC；冻结件只读未改。以下 v0.8 原说明保留。
依据：Q116-A00 第 4 项（C45 → A49 → ZR／kernel；先查清实际可达，再逐项签界）。上一版 = `q122/PT019-M2-PATHTABLE-v0.6.md`（v0.6）。
上一版 = `q124/PT019-M2-PATHTABLE-v0.7.md`（v0.7，SHA-256 0bd2ee2b…3555）。本版只改 N=7 的 7.12、7.13、7.13d 三行、N=7 计数行、§0、§5 第 1–2 项与 §6；其余各行与 v0.7 逐字相同（生成器 `q126/mk_v08.py`，diff `q126/pathtable_v07_v08.diff`）。依据：Q123-A00 §1（R7-EX／R7-COST 限域 PROOF；R7 接入验收后批准拆 L25）与 §3（新版路径图确认无其他 C45 读时调用后 7.13 移出现行路径、c10 不再阻塞）。只在沙盒运行，关网；未动 K11、未动办公室 PC；冻结件只读未改。v0.7 行的说明（ZR／kernel 部分）保持原文：本版只改 ZR／kernel 相关的 10 行（6.0c、6.4–6.7、7.0c、7.7–7.10）并加 §4.4–4.6（ZR／kernel 调用图、签界、运行）；其余各行与 v0.6 逐字相同。只在沙盒读代码、跑插桩，关网；未动 K11、未动办公室 PC；冻结件只读未改（`q124/linecheck124.py`：12 个文件 SHA 相符、72 处 file:line 引用含所引记号、3 处 AST 相等，rc 0）。状态词：PROOF（引主席卡）／TEST／OPEN／GAP／COUNTEREXAMPLE。本件 Hesper 自推的界一律记 TEST，不记 PROOF。

## 0 · 结论

- 共 **41 行**（N=6 13 行、N=7 22 行、共用 6 行），行数不变。
- **v1.3 按行状态：PROOF 9、TEST 24、OPEN 5、GAP 3、COUNTEREXAMPLE 0**（与 v1.2 相同，Q151-A00 §(a) 所接受的计数；无一条裁定改行状态）。分项：CL6 F5-INT 中心 D₀≤5V＋0<t<1 PROOF（限 chain6_v7 入口）；CL7 非平面几何 D₀≤24g‖U‖²≤120V·max(V,25) PROOF；平面支条件界 PROOF（plane-middle Λ≤1000；plane-low 限包络）；finite D₀≤876g PROOF（绑 finite.json）；C45 现行链可达性关闭（Q151）。**M2 阻塞划分（§7）：阻塞 26 行（TEST 21、OPEN 2、GAP 3）；非阻塞 15 行＝已签 PROOF 9＋C45 现行路径外 6（7.13a／7.13c／7.13d 为 Q157 §3 所移的独立 C45 读者 OPEN；7.13／7.13b／7.13e 为 Hesper 按 Q151 §(b) 归类，待 A00 确认）。**
- v1.2 原结论：**v1.2 按行状态：PROOF 9、TEST 24、OPEN 5、GAP 3、COUNTEREXAMPLE 0**（与 v1.1 相同；分项登记：6.0c／7.0c 数学子栏 Q139 显式有限界 PROOF、实现子栏 Q141 限域 TEST（Q148），整行仍 OPEN；6.2 LR2-SQ 定向覆盖 9/9、45/45（Q147），dim-4 LR2-SQ 侧记 GAP 关闭，全域实现正确性 OPEN；6.5–6.7、7.7–7.10 按调用点引 Q144 LN／LLL／GJ／PL PROOF 与 Q149 ext_unit 条件 PROOF，中心 D₀／W 的 Q149 条件 PROOF 限 lrc_time 入口，现行 F5-INT／A49-T01 中心待绑定或替代界（Q150 实测 Q138 界不转移，§4.7）；7.12 Q134 W／I PROOF 注与 v4 基线 TEST；总位成本 OPEN）。
- v1.1 原结论：**v1.1 按行状态：PROOF 9、TEST 24、OPEN 5、GAP 3、COUNTEREXAMPLE 0**（v1.0：9／23／6／3；6.2 OPEN → TEST：chain6_v7 以规范序固定单删（删末行 drop = 3）取代四删环，Q109 七条命令重跑，非 dim 4 行逐字节同、dim 4 的 36 行按规则改写且 (路线, a, D) 同 v6 末删、全部闭验收；删位口径与 dim 4 的 LR2-SQ 出口见证待 A00，后者另记 GAP，不并入行状态）。
- v1.0 原结论：**v1.0 按行状态：PROOF 9、TEST 23、OPEN 6、GAP 3、COUNTEREXAMPLE 0**（与 v0.9 相同；7.12 仍 TEST：plane7 v3 接入 cl7chain_v4，chain 45 输出逐字节同 Q126，chain 46×8 补跑完成（Q126 超时的 16 次 R7 读出全部闭验收），Q111 链的 35 个 rank-2 table 输入全部回归；v3 族级候选界 TEST，待 A00 审 Q129 引理 W／I）。
- v0.9 原结论：**v0.9 按行状态：PROOF 9、TEST 23、OPEN 6、GAP 3、COUNTEREXAMPLE 0**（v0.8：9／20／9／3；7.1、7.2、7.3 OPEN → TEST，均待 A00 验收；7.0c 的分派缺件已补（TEST），但多行 int_kernel 位长 K3 仍 OPEN，行仍 **OPEN**；dim 4／5 自然覆盖 0，按 Q128-A00 §2 L146 先例另记 GAP，不并入行状态）。
- v0.8 原结论：**v0.8 按行状态：PROOF 9、TEST 20、OPEN 9、GAP 3、COUNTEREXAMPLE 0**（v0.7：9／18／10／4；7.12 OPEN → TEST、7.13 GAP → TEST，均待 A00 接入验收；7.13d 仍 OPEN，c10 运行路径阻塞标为「待验收后解除」）。
- v0.7 原结论（以下保留原文）：按行状态（取该行最弱一项）：**PROOF 9、TEST 18、OPEN 10、GAP 4、COUNTEREXAMPLE 0**（v0.6：9／11／17／4；OPEN → TEST 7 行：6.4、6.5、6.6、6.7、7.7、7.8、7.9）。6.0c、7.0c 仍 OPEN（多行 int_kernel 位长增长；7.0c 另缺 `dispatch7`）。
- **ZR／kernel 真实调用图**（`PT019-Q124-ZRK-CALLGRAPH.tsv`）：CL6 范围 7 个模块（冻结 q052 的 m2_first、zrd4、chain6、umn、src/tfn_sr、src/b14 ＋ f5int）97 个定义：静态可达 39（读时 35、加载期 5、重叠 1），**自然链全部 39 个都到达**，其余 58 个静态不可达、全程 0 次。CL7 范围 11 个模块（冻结 q058 再加 g7、g1、chain7、d4）136 个定义：静态可达 46；自然到达 30；f5int 11 个只由定向输入到达（CL7 链不调 F5-INT，0 次）；5 个静态可达但未运行（`g7.det／hnf2／key_L／signnorm` 属 dim L=5 的 `reduce12` 路径，见 7.3；`umn.lrc_time` 属 d4cl7 L40 替身）；90 个静态不可达、0 次。
- **签界（TEST，§4.5）**：int_kernel 每行 T ≤ max(1, 2·bitlen(m₁))（K1）；Lagrange T ≤ 2·log₃ S₀ + 2（LG1）；ZR 陪集恰 2^(r−1)、候选 ≤ r²+1（Z1）；v5 轮数 = v₅(x) ≤ log₅ x、每次 F5int ≤1 次（V1）；C3 绑定逐行等价＋58/58 回归（C1）。自然与定向全部审计调用 **0 违例**。
- **OPEN**：多行 int_kernel 的中间元位长增长（K3；单行观测输出位长 ≤ 输入＋1，多行定向观测最多＋82 位）；ZR 与 LLL 的 Fraction 位成本（同 A4 口径，另签）。
- 自然 `rule` 覆盖 0 与长 plane-low 两个 **GAP 不变**。

## 1 · 绑定版本

同 v0.4 §1（`q115/linecheck115.py` 中的完整 SHA）。本件另核 C45 读取器 8 个模块（`/workspace/work/pt019/q109/run/ext/c45/reader/`，SHA 与 cl7load v3.1 清单一致）：t7 da69f104…、q41_layers 733b8e0f…、q4 e67b0aa4…、rank3 f5667b06…、selector 98b3f0ff…、selector7 34586891…、sub 4e59fbf8…、pairs 671d3326…。以下 C45 行号都指各模块自己的文件行号。

## 2 · N=6（CL6）路径表

入口：u → `m2_first.entry` → `d_all_fail` → `lifts` → `chain6_v6.handle` L507 → 按 dim L 分派。v1.1：dim L = 4 改由 `chain6_v7.handle` L517（q137，2a784d77…）处理，其余分支 v7 与 v6 逐行相同（只差行号平移，见 `q137/chain6_v7.diff`）；本表其余 CL6 行号仍指 v6。v1.2：改动的 6.0c、6.2、6.5–6.7 行内新写的 CL6 行号指 v7（如 int_kernel 多行调用 L526／L540、`zr_readout` L319（陪集特解消元 L328–335）、`ext_unit` L307、`solve` L158、C3 L501–508）。

| ID | 分支（条件） | 入口 file:function:line | 枚举／循环对象 | 界的类型 | 状态（出处） | 剩余义务 |
|---|---|---|---|---|---|---|
| 6.0a | E₆ 判定 | `m2_first.entry` L47 → `tfn_sr.has_relation` L89 | **登记**：域 = 10 对 (i<j≤5) × 折叠行 ≤4 个，h ∈ [−4,4]^{≤4}，按 h₁=前 2 行、h₂=后 ≤2 行折半；计数 = 每对生成 ≤ 9²＋9² = 162 个余数和、≤ 81 次查表，共 ≤ 2,430 次；覆盖依据 = h ↦ (h₁,h₂) 是盒的双射，h·rows ≡ 0 (mod d) ⇔ s₁ ≡ −s₂，标志位 bit2 排除 h=0，故与盒内穷举等价（L96–110） | 冻结常数盒 | 定义 PROOF（Q051-A00 §1）；盒按 Q116-A00 §2 登记完 **TEST** | A00 验收登记 |
| 6.0b | (d) 全失败 | `m2_first.d_all_fail` L72／`mu` L59 | **登记**：域 = 10 对 × Box(4)⁴（`BOXK` L56，`itertools.product`）；计数 = 10 × 6,561 = 65,610 次 4 项内积，命中项再乘 ≤4 个 Fraction 系数；覆盖依据 = 对盒穷举求和，就是 B1-7 v1.1 §4.2 的 μ_ij 定义本身，与 r₆^k 比较用精确 Fraction | 冻结常数盒 | 定义 PROOF（Q051-A00 §1）；登记 **TEST** | 同上 |
| 6.0c | 提升 L(u)、基、饱和核 | `m2_first.lifts` L102、`basis_rows` L118、`int_kernel` L127（多行调用：`chain6_v7` L540 `int_kernel(Bl, n)`、L526 `int_kernel(three, n)` 三行；v6 为 L524／L518） | **登记**：提升域 = 4 对 (i,5) × (Box(4)⁴∖0)（`BOXH` L99）；计数 = 4 × 6,560 = 26,240 次同余检；`basis_rows` 对去重后 ≤ 26,240 个向量各做一次 ≤5 行精确秩；覆盖依据 = 对盒穷举（L1 定义）。**int_kernel L135 逐行界（TEST，§4.5 K1）**：第 r 行的 while 轮数 T_r ≤ max(1, 2·bitlen(m₁⁽ʳ⁾))，m₁⁽ʳ⁾ = 进入该行时（已被前面各行的列变换改写）的最小非零 \|A[r][c]\| | 盒冻结常数；第 1 行显式；第 r ≥ 2 行依赖改写后的行元位长 | 盒登记 TEST；逐行迭代界 TEST；**数学子栏：Q139 显式有限界 PROOF**（Q139-A00 §(a)(d)：引理 G Γ≤2a·3^β、递推 μ_r≤6α_r^(1+log₂3)μ_(r−1)^(2+log₂3)、闭式 log₂μ_R≤d(c^R−1)/(c−1)；适用入口 L526／L540，m＝行数、B＝输入元位长、R＝实际非零处理行；μ 计变换矩阵，A·U 另乘 α 界）；**实现子栏：Q141 限域 TEST**（Q148-A00 §(a)(c)：chain6_v7 2a784d77…＋冻结 m2_first ef21a943…，v6 仅交叉回放；U 与 A 中间位长分列；零活动行、k>m、R=0 定向覆盖；Decimal 向上取整为回归护栏）；（§4.5 K3 的 OPEN 由上两子栏承接）整行仍 **OPEN** | 总位成本；可变行数 R 的多项式界（Q139-A00 §(a)）；Decimal 护栏作严格证书须认证区间上端或纯整数保守包络（Q148-A00 §(a)） |
| 6.1 | dim L = 0 | `handle` L509（断言排除） | 无 | — | PROOF（Q051-A00 §1，E0(6)） | — |
| 6.2 | dim L = 4：K1／R12 | `chain6_v7.handle` L517–538（q137，2a784d77…）；K1 断言 L523；单删 L525 `three = Bl[:R12DROP]`，`R12DROP = 3`（L150）；v6 的 L516 `for drop in range(4)` 已删 | **单删一次（Q142-A00 §(a) 口径）**：冻结 `m2_first.basis_rows` L118–124 按 (max\|h\|, h) **升序**贪心选独立行，再**删所选序列末行** Bl[3]（即所选四行中排序键最大者；以降序表述即已选四行的降序首项）；本口径修订 Q116 §2「第一条」；CL7 沿用删末行 drop 4；辅助族 = 余三行的饱和整数核，秩 2 | 冻结常数 | 数学 PROOF（Q051-A00 §1）；删位 **drop 3 正式采用**（Q142-A00 §(a)）；**实现 TEST**（Q142-A00 §(b)：chain6_v7＋Q109 七条命令重跑为 CL6 现行 TEST 基线——自然 36 次（24 个不同输入）、定向 10 次，均固定单删、辅助秩 2、闭验收；219 行中 174 行逐字节同，36 条 dim-4 行与 9 条汇总行按单删改写）；**覆盖：drop 3 的 LR2-SQ 定向覆盖 9/9，闭整数坐标 45/45**（Q147-A00 §(a)：Q143 九例 ‖x‖₁>15L，最小余量 +1、等号 0；改删第 0／1／2 行均转 table，对照 TEST），dim-4 LR2-SQ 侧记 GAP 关闭；全 dim-4 数学正确性按已签 R12 分派与 S91 §2／裁定 54 的 LR2-SQ 定理在各自前提内组合引用（Q147-A00 §(b)）；**chain6_v7 全域实现正确性 OPEN**；关网离线（无 NumPy）九例逐字节复现回执 **TEST**，复现待办关闭（Q151-A00 §(d)；原 Q147-A00 §(c)） | chain6_v7 全域实现正确性：逐入口证明冻结域 → 固定单删 → 辅助参数 → 两种秩二出口的前提传递，绑定代码及总返回（Q147-A00 §(b)）（离线复现回执已由 Q151-A00 §(d) 接受，v1.3 撤下） |
| 6.3 | UMN-r 法向 τ | `umn_r` L236，τ 循环 L256 | τ ≤ 11 | 冻结常数式 | **PROOF**（Q051-A00 §1，引理 W） | — |
| 6.4 | 中心 F5 → F5-INT | `f5_time` L187 → … → `f5int.F5int` L82（`v5` L14／while L16；调用点 F3 L40、U3 L53） | α 步 ≤5；`v5` 轮数 = v₅(x) | α PROOF；v5 显式 | α PROOF（Q075-A00 §1）；适配 TEST；**v5 TEST**（§4.5 V1：x ≥ 1，轮数 = v₅(x) ≤ log₅ x；每次 F5int ≤ 1 次 v5；自然 2,182 次 F5int、858 次 v5，定向 2,158／2,813，0 违例）；**中心 D₀≤5V 与 0<t<1 PROOF**（Q157-A00 §1：Q152-v2，限 chain6_v7 规范化后的 F5-INT 入口及实际尺度恢复；绑定 cl7load v3.1 与 f5int.py 8ac56bce…，调用链回执关闭 Kimi A1 FIX；U3 正性及各支收尾按 Q152／Q155 补述；14,228 次重放 TEST） | — |
| 6.5 | 秩 4 ZR（dim L=1） | `relation_basis` L284 → 冻结 `zrd4.relation_basis` L72（`int_kernel([x])` L74、`lll` L77）；`zr_readout` L309（陪集循环 L316） | **陪集恰 2^(r−1) = 8**；每陪集候选 ≤ r²+1 = 17；单行核 ≤ 2·bitlen(min\|x_c\|) 轮；LLL 交换 ≤ log_{4/3} Φ₀ | 冻结常数（陪集、候选）；单行核与 LLL 对位长线性 | PROOF（Q054-A00 §1）；回归 TEST；**陪集数 TEST**（§4.5 Z1）；单行核 TEST（K1）；LLL 交换核对 0 违例；**分项（按实际调用）**：`zrd4.lll` L46（δ=3/4，r=4）引 Q144 **LLL PROOF**（线性无关整数行、精确更新：d_i≤X^i、b* 与 Y／Z 界、GS 整除及分子界、Lovász 界（分母 4X^(2n−3)）、交换与 GSO 调用计数；X^(n−1) 分母限 GSO 存储值）；`zr_readout`（v7 L319）陪集特解消元 L328–335 引 Q144 **GJ PROOF**（按列选主元、不预缩放：子式比 H／H²、消元因子 H³、暂态 2H⁴，H⁴ 级按新旧元差用；约分前原始乘积位长与 gcd 成本另计）；θ_k 与候选 s 引 Q144 **PL PROOF**（x 本原、Mrel 为饱和关系格整数基：带符号最大子式向量 ±x、主元坐标非零、θ_k 分母整除 \|x_c*\|、候选 s 条件分母界；D₀ 作显式参数）；`ext_unit`（v7 L307，命中时一次）引 Q149 §3 **ext_unit 条件 PROOF**（本原 x：每个非零坐标 ≤2·bitlen\|x_i\|、Bézout 系数界、‖y‖∞≤(1+‖x‖∞)^k，t 分母整除 θ 公分母）；中心 D₀／W 引 Q149 §2 **条件 PROOF，限 lrc_time 中心入口**（CL6：D₀｜D≤2V；W=max\|w_c\| 在 0<t<1 时界住中心坐标，V≤L·W）；现行 F5-INT 中心 **D₀≤5V 与 0<t<1 PROOF**（Q157-A00 §1，限 chain6_v7 规范化后的 F5-INT 入口及实际尺度恢复；v1.2 的「待绑定／待替代分母界」由此替换；Q138 的 2V 不转移仍按 Q150 TEST，§4.7）；Q138 自检与 Q145 复算 TEST | 各分项已分列运算次数、存储值位长、约分前暂态（Q144-A00）；**总位成本 OPEN**（中心 D₀ 已由 Q157-A00 §1 关闭）；ZR 读出与降秩证明沿原裁定 |
| 6.6 | 秩 3 ZR（dim L=2） | `zrd4.lagrange` L61（L64 `while True`）；`zr_readout` L309 | 陪集恰 4；候选 ≤ 10；**Lagrange 轮数 T ≤ 2·log₃ S₀ + 2**（S₀ = 两输入向量较短者的 ‖·‖²） | 冻结常数（陪集）；Lagrange 对位长线性 | ZR-D(3) PROOF（Q051-A00 §2）；**Lagrange 界 TEST**（§4.5 LG1，轮数沿原状态）；陪集数 TEST（Z1）；**分项**：`zrd4.lagrange` L61 引 Q144 **LN PROOF**（非零整数输入：范数平方包络 (5/4)N₀，μ、μ+1/2、q 的分子／分母界）；`zr_readout`（v7 L319）陪集特解消元 L328–335 引 Q144 **GJ PROOF**（按列选主元、不预缩放：子式比 H／H²、消元因子 H³、暂态 2H⁴，H⁴ 级按新旧元差用；约分前原始乘积位长与 gcd 成本另计）；θ_k 与候选 s 引 Q144 **PL PROOF**（x 本原、Mrel 为饱和关系格整数基：带符号最大子式向量 ±x、主元坐标非零、θ_k 分母整除 \|x_c*\|、候选 s 条件分母界；D₀ 作显式参数）；`ext_unit`（v7 L307，命中时一次）引 Q149 §3 **ext_unit 条件 PROOF**（本原 x：每个非零坐标 ≤2·bitlen\|x_i\|、Bézout 系数界、‖y‖∞≤(1+‖x‖∞)^k，t 分母整除 θ 公分母）；中心 D₀／W 引 Q149 §2 **条件 PROOF，限 lrc_time 中心入口**（CL6：D₀｜D≤2V；W=max\|w_c\| 在 0<t<1 时界住中心坐标，V≤L·W）；现行 F5-INT 中心 **D₀≤5V 与 0<t<1 PROOF**（Q157-A00 §1，限 chain6_v7 规范化后的 F5-INT 入口及实际尺度恢复；v1.2 的「待绑定／待替代分母界」由此替换；Q138 的 2V 不转移仍按 Q150 TEST，§4.7）；Q138 自检与 Q145 复算 TEST | 同 6.5：**总位成本 OPEN**；LG1 轮数 TEST 待验收（中心 D₀ 已由 Q157-A00 §1 关闭） |
| 6.7 | ZR 失败 → C3 降秩 | 规范绑定（Q116-A00 §2）：冻结 `zrd4.chain_noscan` C3 段 L146–155；测试链本地 C3 `chain6_v6` L489–499 | 降秩 ≤2；`int_kernel([b1], r)` 单行 | 冻结常数；单行核对位长线性 | 界 PROOF（Q054-A00 §1–2）；**绑定 TEST**（§4.5 C1：逐行等价＋回归——每次降秩处在同一帧上执行冻结 L149–155 原文，58/58 得到同一 A、x、r，L146 `failure_ok` 58/58 成立，b1 本原故本地 c = b1 58/58；`solve` AST 与冻结 `chain6.solve` 相同）；**分项**：降秩段单行核 `int_kernel([c], r)`（v7 L503）按 Q139 引理 G 取 R=1 实例化（数学 PROOF；实现 Q141 限域 TEST）；`solve`（v7 L158，Fraction 按列选主元消元）引 Q144 **GJ PROOF**（同口径，原始乘积另计）；降秩后重入的 ZR 层按 6.5／6.6 各自分项引用（中心 D₀ 随之引 Q157-A00 §1） | A00 认可「逐行等价＋回归」为绑定，或链改直调冻结段（§5 第 5 项）；**总位成本 OPEN** |
| 6.8 | 秩 2，‖x‖₁ > 15L | `certify2` L223 → `lr2sq_time` L176 | 闭式 | egcd 位长 | **PROOF**（Q051-A00 §1） | — |
| 6.9 | 秩 2 阈下（A49） | `certify2` L227 → `a49_select` L373 | 见 A1–A5 | 见 A1–A5 | **TEST**（Q110-A00 §1） | 随 A1–A5 |
| 6.10 | 闭整数验收 | `check6` L128、`ok_closed` L197、`_cert` L334 | 5 行 | 冻结常数 | **PROOF**（Q051-A00 §1；Q106-A00 §1） | — |

N=6：PROOF 4、TEST 8、OPEN 1、GAP 0。（v1.2 更正：v1.1 此行沿用 v1.0 的 4／7／2／0，§6 为 4／8／1／0。）

## 3 · N=7（CL7）路径表

入口：u → `g7.entry` → `g7.d_fails_all` → `g7.lifts` → 分派。

**分派器 `dispatch7(u)`（Q130 已补，`q130/cl7chain_v3/dispatch7.py`；Q116-A00 §2 第 6 项、Q128-A00 §5）**：域检（L32：六个速度、整数、正、严格递增、gcd 1）→ E₇（`g7.entry`，L34）→ 15 对 ¬(d)（`g7.d_fails_all`，L35），否则 `DomainError7`；lv = `g7.lifts(u)`，d = `g7.rank(lv)`；**d=0** → `E0Violation`（L38，不放行）；**d=1,2,3** → 饱和核 A＝`int_kernel(basis_rows(lv))`、x＝`chain6.solve` → `g2cl7.chain_zr`（与 `mode_chain` 同构造）；**d=4** → 冻结 Lemma G(7) 读取器 `g7.dispatch(u)`（HNF、饱和断言）→ `threefcl7.certify`；**d=5** → `threefcl7.reduce12(u, lv)`（K1(7) 断言＋单删末行）→ `certify`；其他 d → `DomainError7`。各出口重算 7.14 闭整数验收（L55）。入口域检：`chain_zr`（g2cl7 L95）、`reduce12`（threefcl7 L30 入、L45 出）、`certify`（threefcl7 L49；不要求 gcd(u)=1，edge 模式 u=A·x 的 gcd 可 >1，签署域只要求 x 本原、行非零、秩 2）。

| ID | 分支 | 入口 | 枚举／循环对象 | 界的类型 | 状态（出处） | 剩余义务 |
|---|---|---|---|---|---|---|
| 7.0a | E₇ 判定 | `g7.entry` L33 → `SR.has_relation` | **登记**：15 对 × 折叠行 ≤5 个，h₁ = 前 2 行、h₂ = 后 ≤3 行；计数 = 每对 ≤ 9²＋9³ = 810 个余数和、≤ 81 次查表，共 ≤ 13,365 次；覆盖依据同 6.0a | 冻结常数盒 | 定义 PROOF（Q048-A00 §3）；登记 **TEST** | A00 验收登记 |
| 7.0b | (d) 全失败 | `g7.d_fails_all` L40 | **登记**：15 对 × Box(4)⁵（`BOX` L26）；计数 ≤ 15 × 59,049 = 885,735 次 5 项内积（首个通过对即返回 False）；覆盖依据 = 穷举求 μ_ij（整数放大 4^K，`THR` L25 同放大），精确整数比较 | 冻结常数盒 | 定义 PROOF（Q048-A00 §3）；登记 **TEST** | 同上 |
| 7.0c | 提升、基、核、分派 | `g7.lifts` L53、`basis_rows` L77、`int_kernel` L83（L87 `while True`；多行调用 `g2cl7` L137 `g7.int_kernel(Bl, 6)`、`dispatch7` L40、`threefcl7` L38 `g7.int_kernel(four, 6)`（reduce12 四行，v1.2 补列））；分派 `dispatch7` L30 | 提升 5 × 59,048 = 295,240 次同余检（`in_V` 断言）；`basis_rows` ≤ 295,240 次 ≤6 行精确秩；**核逐行界 T_r ≤ max(1, 2·bitlen(m₁⁽ʳ⁾))（TEST，§4.5 K1；g7 L87–101 与 m2_first L135–155 同一算法）** | 盒冻结常数；核第 r ≥ 2 行依赖改写后位长 | 盒登记 TEST；**分派 TEST**（Q130：dispatch7 从 u 起分派 0–5；chain 45 重放 24/24 行逐字同 v2；畸形与域外 19 例全部 `DomainError7`／断言拒收）；核逐行界 TEST；**数学子栏：Q139 显式有限界 PROOF**（Q139-A00 §(a)(d)，g7 L87–101 与 m2_first 同一算法，m、B、R 按入口实例化）；**实现子栏：Q141 限域 TEST**（Q148-A00 §(a)(c)：cl7chain_v4＋冻结 q058 g7 da32a0a3…；闭证书 1,969/1,969；CL7 提升高度 24 按代码推断 TEST）；（K3 的 OPEN 由上两子栏承接）整行仍 **OPEN** | 总位成本；可变行数多项式界；Decimal 护栏的严格证书化（Q148-A00 §(a)）；A00 验收分派 |
| 7.1 | dim L = 0 | `dispatch7` L36–38：d = 0 → `E0Violation` | — | — | 数学 PROOF（Q048-A00 §3，E0(7)）；处理器 **TEST**（Q130：定向 dim 0 输入 30 个，全部在域检被拒（E₇ 不成立 30），`E0Violation` 自然 0 次；强制 E₇／¬(d) 为真的接口测试 30/30 抛 `E0Violation`，0 放行） | A00 验收 |
| 7.2 | dim L = 4 | `dispatch7` L43–47：`g7.dispatch(u)`（冻结 Lemma G(7)，HNF＋饱和断言）→ `threefcl7.certify`（L49 入口域检） | 同 7.11／7.12 | — | 数学 PROOF（Q048-A00 §3、Q042-A00 §3）；edge 3,173 次 TEST（Q111）；**从 u 起的处理器 TEST**（Q130：定向 180 个 dim 4 输入（`g7.sample` 生成器，u₆ ≤ 1614）全部闭验收，LR2-SQ 86、R7 表 94，等号出口 7·min = D 69；None／域错 0）；Q132：Q130 定向集合中种子 130 的一组经 cl7chain_v4（plane7 v3）重跑，逐行 (路线, a, D) 与 Q130 同 30/30（种子 1301／1302 的 150 个一组未重跑，墙钟）；**自然覆盖 0**（chain 抽样器只抽 dim 1–3，另记 GAP） | A00 验收；自然可达见证 |
| 7.3 | dim L = 5：K1／R12 | `dispatch7` L48–51 → `threefcl7.reduce12` L28（K1 断言 L33；单删 L36 `four = B[:R12DROP]`，R12DROP = 4）→ `certify`；`check` L60 同改单删 | 单删一次（规范序 `basis_rows` 排序键，删末行） | 冻结常数 | 数学 PROOF（K1、R12：Q046-A00 §1–2）；删法已裁定（Q116-A00 §2）；**实现 TEST**（Q130：静态——v3 中无调用 `reduce12` 的循环（v2 `check` L50 `for drop in range(5)` 已删），`drop` 参数退役（断言）；动态——定向 180 个 dim 5 输入每个恰 1 次 `reduce12`、删位全为 4，K1 断言全过（‖u‖²／954⁵ 最大 1.3e-11），全部闭验收，等号出口 112（含紧集 (1,…,6)，7·min = D = 7）；None／域错 0）；Q132：Q130 定向集合中种子 130 的一组经 cl7chain_v4（plane7 v3）重跑，逐行 (路线, a, D) 与 Q130 同 30/30（种子 1301／1302 的 150 个一组未重跑，墙钟）；**自然覆盖 0**（另记 GAP） | A00 验收；自然可达见证 |
| 7.4 | W(7) τ | `umn_r7` L47 | τ ≤ 19 | 冻结常数式 | **PROOF**（Q062-A00 §1–2） | — |
| 7.5 | W6 中心 | `umn_r7` L72 → `w6` L30 → `a49_w6` L61 | 见 A1–A5 | 见 A1–A5 | **TEST**（Q113-A00 §1）；中心 D₀ 按支 PROOF（Q157-A00 §2，同 7.7 口径；行状态随 A1–A5） | 随 A1–A5 |
| 7.6 | 秩二中心 | `certify` L32 → `w6_time` L72 | 同上 | 同上 | **TEST**（Q113-A00 §1）；中心 D₀ 按支 PROOF（Q157-A00 §2，同 7.7 口径；行状态随 A1–A5） | 同上 |
| 7.7 | 秩 5 ZR | `rel_basis` L77 → `g1.relation_basis5` L26（L28 单行核＋`lll`）；`chain6.zr_readout` L162（陪集循环 L169） | **陪集恰 16**；候选 ≤ 26；LLL 交换 | 陪集常数；交换位长 | PROOF（Q057-A00 §1、Q062-A00 §1–2）；**陪集数 TEST**（§4.5 Z1；g1 L31 断言秩 4）；**分项**：`g1.relation_basis5` L26 的 `lll`（δ=3/4，r=5）引 Q144 **LLL PROOF**；`chain6.zr_readout`（冻结 q058 L162，特解消元 L171 起）引 Q144 **GJ PROOF** 与 **PL PROOF**（同 6.5 口径）；`chain6.ext_unit`（q058 L150）引 Q149 §3 **ext_unit 条件 PROOF**；中心 D₀／W 引 Q149 §2 **条件 PROOF，限 lrc_time 中心入口**（CL7：按 g 归一化、补足五值（补位 ≤5）、恢复尺度，D₀｜Dg，D₀≤2max(V,5g)≤10V）；现行 A49-T01 中心按支 **PROOF**（Q157-A00 §2；v1.2 的「待绑定／待替代分母界」由此替换）：非平面几何支 D₀≤24g‖U‖²≤120V·max(V,25)（U=S₂，g 为实际尺度因子）；finite D₀≤876g（绑 finite.json ac9e2b95…）；平面支**条件界** D₀≤2g(|a|+|b|)Λ³≤5.28g‖U‖Λ³（Q087 弦插值及顶点分母前提；plane-middle Λ≤1000 按整数勘误；plane-low 限 Q075／Q087 合法入口包络）；0<t<1 沿模 1 及闭验收 | **总位成本 OPEN**（中心 D₀ 已由 Q157-A00 §2 按支关闭；plane-low 只在 Q075／Q087 包络内） |
| 7.8 | 秩 4 ZR | `zrd4.relation_basis` L72 | **陪集恰 8**；候选 ≤ 17 | 同上 | PROOF（Q062-A00 §1）；**陪集数 TEST**（Z1）；**分项**：`zrd4.lll` L46（r=4）引 Q144 **LLL PROOF**；`chain6.zr_readout`（冻结 q058 L162，特解消元 L171 起）引 Q144 **GJ PROOF** 与 **PL PROOF**（同 6.5 口径）；`chain6.ext_unit`（q058 L150）引 Q149 §3 **ext_unit 条件 PROOF**；中心 D₀／W 引 Q149 §2 **条件 PROOF，限 lrc_time 中心入口**（CL7：按 g 归一化、补足五值（补位 ≤5）、恢复尺度，D₀｜Dg，D₀≤2max(V,5g)≤10V）；现行 A49-T01 中心按支 **PROOF**（Q157-A00 §2；v1.2 的「待绑定／待替代分母界」由此替换）：非平面几何支 D₀≤24g‖U‖²≤120V·max(V,25)（U=S₂，g 为实际尺度因子）；finite D₀≤876g（绑 finite.json ac9e2b95…）；平面支**条件界** D₀≤2g(|a|+|b|)Λ³≤5.28g‖U‖Λ³（Q087 弦插值及顶点分母前提；plane-middle Λ≤1000 按整数勘误；plane-low 限 Q075／Q087 合法入口包络）；0<t<1 沿模 1 及闭验收 | 同上 |
| 7.9 | 秩 3 ZR | `zrd4.lagrange` L61（L64） | 陪集恰 4；**Lagrange T ≤ 2·log₃ S₀ + 2** | 对位长线性 | PROOF（Q062-A00 §1）；**Lagrange 界 TEST**（LG1，轮数沿原状态）；陪集数 TEST（Z1）；**分项**：`zrd4.lagrange` L61 引 Q144 **LN PROOF**；`chain6.zr_readout`（冻结 q058 L162，特解消元 L171 起）引 Q144 **GJ PROOF** 与 **PL PROOF**（同 6.5 口径）；`chain6.ext_unit`（q058 L150）引 Q149 §3 **ext_unit 条件 PROOF**；中心 D₀／W 引 Q149 §2 **条件 PROOF，限 lrc_time 中心入口**（CL7：按 g 归一化、补足五值（补位 ≤5）、恢复尺度，D₀｜Dg，D₀≤2max(V,5g)≤10V）；现行 A49-T01 中心按支 **PROOF**（Q157-A00 §2；v1.2 的「待绑定／待替代分母界」由此替换）：非平面几何支 D₀≤24g‖U‖²≤120V·max(V,25)（U=S₂，g 为实际尺度因子）；finite D₀≤876g（绑 finite.json ac9e2b95…）；平面支**条件界** D₀≤2g(|a|+|b|)Λ³≤5.28g‖U‖Λ³（Q087 弦插值及顶点分母前提；plane-middle Λ≤1000 按整数勘误；plane-low 限 Q075／Q087 合法入口包络）；0<t<1 沿模 1 及闭验收 | 同 6.6 |
| 7.10 | ZR 失败 → C3 | `fail_bound` L80；C3 L101–111（L106 `M.int_kernel([b1], r)` 单行） | 降秩 ≤3 | 冻结常数；单行核对位长线性 | 界 PROOF（Q062-A00 §1）；实现 **TEST**（Q111）；单行核界 TEST（K1）；**分项**：`M.int_kernel([b1], r)`（g2cl7 L110）按 Q139 引理 G 取 R=1（数学 PROOF；实现 Q141 限域 TEST）；`C6.solve`（g2cl7 L112）引 Q144 **GJ PROOF**；降秩后重入的 ZR 层按 7.7–7.9 引用（中心 D₀ 随之按 Q157-A00 §2 各支） | **总位成本 OPEN** |
| 7.11 | 秩 2，‖x‖₁ > 21L | `certify` L35–36 → `lr2sq` L27 | 闭式 | egcd 位长 | **PROOF**（Q042-A00 §3；Q062-A00 §1） | — |
| 7.12 | 秩 2 阈下：R7 平面读出（替换配对分子枚举） | `cl7chain_v4/d4cl7.witness(u, A, x)` → `plane7.r7_read`（**v3**，Q129-A02，6f9d792d…；只改 `polygons()`）→ `family_prep`（族级，按 A 缓存）＋ `read_prepared`（每 x，未改）；调用点 `threefcl7.certify`（`d4.witness(u, A, x)`）；旧扫描仅存为 `witness_scan_reference`（不被调用） | 族级（v3）：逐层只试标签窗口 [⌈f_min−1+τ⌉, ⌊f_max−τ⌋]（引理 W），恒等裁剪跳过（引理 I）；**候选恰 Σ_{i=1}^{6} N_i ≤ 12S²＋24S＋24、裁剪 ≤ 24S²＋48S＋48**（v2：T ≤ (2S³＋6S²＋12S)/3 个候选、≤ 2T 次裁剪）；N₆ ≤ 2S²＋4S＋4；每 x：比较 ≤ 31N₆＋33 | 族级按 S 显式界（v3 对 S 二次）；固定 A 预处理后每 x 位成本对 x 位长多项式 | **R7-EX PROOF、R7-COST PROOF**（限域：N=7 秩二、阈值 1/7、固定秩二 A、六行非零、本原 x，Q123-A00 §1）；冻结域必返回依 TF-7／C45 安全存在性（Q075-A00）；v3 ≡ v2 逐值相等与 v3 族级界：Opus 证明（Q129-A02 §2–3）；**引理 W／I 数学内容及候选／裁剪次数界 PROOF**（Q134-A00 §(a)，限 N=7 秩二、闭安全条带族级预处理），v3 源码绑定、表表示与读出次序 **TEST**；接入回归 **TEST**（Q126：自然 1,871 次 R7 读出 = edge 1,852＋chain 45×8 的 19，None 0、域外 0、7·min ≥ D 1,871/1,871、比较数全部 ≤ 31N₆＋33（最大比 0.034）。Q132（cl7chain_v4 = Q130 cl7chain_v3＋plane7 v3）：chain 45×8 整套与 Q126 `chain45.out` **逐字节相同**、R7 (u, A, x, a, D) 19/19 同，dispatch7 从 u 重放 24/24 行逐字同，族级预处理 19 族 13.2 秒（Q126 v2 1,745 秒）；**chain 46×8 补跑完成**（rc 0，514 秒；族级 16 族 12.7 秒）：u／路线 24/24 同 Q111，16 条 table 行 (a, D) 与 Q111 不同、全部闭验收（7·min ≥ D，等号 8），其余行逐字同；dispatch7 重放 24/24 行闭验收；合计自然 R7 读出 1,887 次（edge 1,852＋chain 45 19＋chain 46 16），None 0、域外 0；Q111 链 35 个 rank-2 table 输入全部回归（chain 45 19＋chain 46 16）；v2／v3 族表逐值比较 27 族全同（另 8 族 v2 > 120 秒未比）。chain 46 的 OPEN 注解除）；**chain 45／46×8 = cl7chain_v4 的 TEST 基线**（Q134-A00 §(b)，chain 46 补跑义务撤下），行记 **TEST**；**Q134-A00 注**：引理 W／I 数学内容及候选／裁剪次数界 PROOF（Q134-A00 §(a)，限 N=7 秩二、闭安全条带族级预处理），v3 源码绑定、表表示与读出次序 TEST；chain 45／46×8 接受为 cl7chain_v4 的 TEST 基线（§(b)），chain 46 补跑义务撤下；8 族未比、seed 1301／1302 未重跑为具名覆盖缺口（§(c)） | A00 接入验收；v3 源码绑定／表表示／读出次序 TEST 待验收；8 族未比、seed 1301／1302 未重跑为具名覆盖缺口（Q134-A00 §(c)，不阻塞）；联合输入 (A,x) 位长多项式不在签署域 |
| 7.13 | C45 兜底调用点（已拆） | Q111 `d4cl7.witness` L25 → `c45_fallback` L95 → `c45_read` L379 → `t7.read` L73：**cl7chain_v2 中 L25 已删**；None → `R7NoClosedTime`、域外 → `R7DomainError`，硬失败并记录 | 见 7.13a–e | — | 拆点 **TEST**（Q126：静态——cl7chain_v2 与所载冻结模块中 `c45_fallback`／`c45_read` 无调用者，`CL.c45` 只在加载期断言；动态 sys.monitoring——chain 45×8、edge、stress、w6 四条完成命令中 `t7.read`、`c45_read`、`c45_fallback` 及全部 C45 代码对象读时调用 0（加载期 18 个代码对象））；数学依赖 Q075 存在性保留。A00 接入验收后本行及 7.13a–e 移出现行 M2 运行路径（Q123-A00 §3）；**Q151-A00 §(b)：现行 CL6／CL7 对 C45 的可达性追查关闭，登记「仅加载，现行入口无执行路径」**（含 pairs.py L18 int_kernel） | 现行链可达性已关闭（Q151-A00 §(b)）；独立调用 sub.check／sub_lattice 的算法、增幅与成本按 C45 专项 OPEN（**非 M2 阻塞**） |
| 7.13a | 等距与网格锚点 | `t7.read` L80（等距）、L83–87（`certified_anchors` L37 → `grid_time` L27 → `phase_mask` L22） | **界 B1–B2（TEST）**：锚点元组 ≤1 个，L83 循环至多 1 轮（首轮即 return 或 raise）；`grid_time` 对 6 个速度各调 `phase_mask` 一次，每次 k = 1…⌊q/2⌋，q ∈ {343,1183,1274,2197,4459}，故 ≤ 6 × 2,229 = 13,374 次相位检；观测 L29 ≤ 7 次表头 | 冻结常数 | 迭代界 TEST；网格覆盖（锚点公式正确）待预印本审 **OPEN**（v0.3 c2/c3）；**非 M2 阻塞**：Q157-A00 §3 移出当前 M2 阻塞清单，存为**独立 C45 读者的 OPEN 项**（依据 Q151 所签现行链无 C45 读时调用；数学依赖及归档审计证据保留） | 预印本审定（独立 C45 读者 OPEN，非 M2 阻塞） |
| 7.13b | 化秩三（`to_rank3`） | `t7.read` L89 → `q41_layers.to_rank3` L24：`q4.complete_basis` L8（L11 while）、`q4.lll_pairs` L40（L43 while，δ=1）、`q4.gso` L32、`selector7.safe_center` L77、`selector.nearby_lattice_preimage` L99、`selector.extend_relations` L122、`rank3.solve` L39 | **界 B3–B7（TEST）**：L27 外循环 ≤4 轮；**c5 = 引理 C5-E：L11 迭代 ≤ 2·bitlen(v₁)**；L19–25 高斯–约当 6×12 定长；`nearby_lattice_preimage` ≤5 次取整＋4 角；`extend_relations` ≤3 次尺寸约化；`rank3.solve` ≤6 列消元。c6 = `lll_pairs` | c5 位长线性（TEST）；c6 位长显式（PROOF）；其余常数 | **TEST**（c6 PROOF，Q075-A00 §1）；`sub.col_hnf` L64、`rank3.relation_basis` L13、`rank3.lll` L31 **静态不可达**，移出本行（TEST，§3.2） | Fraction 位成本另签（§3.5） |
| 7.13c | 小跑者与安全中心 | `selector7.safe_center` L77（r≥2：`primitive_direction` L45、`small_runner_time` L63） | **界 B8–B9（TEST）**：c7 = `primitive_direction` ≤ C(6,r) ≤ 20 个列组，每组一次 r×r 消元；c8 = `small_runner_time` 候选时刻 ≤ 2·Σ_{s∈reduced} s ≤ 2(r+1)·isqrt((6−r)²·BOUNDS[r])，r=2 时 ≤ 462、r=3 时 ≤ **4,168**（BOUNDS 由 `determinant_bounds` L23 算出 = (1,17,378,30184,4621925,2038268925)） | 冻结常数（由 L90、L92 两断言保证；断言不成立即抛错，不进循环） | 迭代界 TEST；断言恒成立（c7/c8 覆盖）待预印本审 **OPEN**；**非 M2 阻塞**：Q157-A00 §3 移出当前 M2 阻塞清单，存为**独立 C45 读者的 OPEN 项**（依据 Q151 所签现行链无 C45 读时调用；数学依赖及归档审计证据保留） | 预印本审定 c7/c8 覆盖（独立 C45 读者 OPEN，非 M2 阻塞） |
| 7.13d | 秩三层与格线（`layered`） | `t7.read` L95／L98 → `q41_layers.layered` L39（L51 层 product、L63 格线、L65–66 30 条件）、`centre_layer` L88 | 层数 = Π_{i=1..3} \|ints_open(box_range(a_i))\| ≤ Π_i ⌈(5/7)‖a_i‖₁⌉；每层格线 ≤ (5/7)‖b₂*‖₁／\|b₂*\|² ＋ 1；每线 30 个条件定长 | 逐输入精确计数式；**无对输入大小的先验界** | 观测全部 ≤ 计数式（定向 7 次调用，层表头最多 8）TEST；c10 **OPEN**（‖a_i‖₁ 缺以 v 的位长表示的界；`to_rank3` 不像 `selector7.select` L128 那样断言行列式 ≤ BOUNDS）；**c10 对 M2 运行路径：不再阻塞**（Q123-A00 §3；Q126 新调用图读时 C45 调用 0；Q151-A00 §(b) 可达性关闭），C45 自身的证明与成本缺口留本条；**非 M2 阻塞**：Q157-A00 §3 移出当前 M2 阻塞清单，存为**独立 C45 读者的 OPEN 项**（依据 Q151 所签现行链无 C45 读时调用；数学依赖及归档审计证据保留） | 给 ‖a_i‖₁ 或行列式的证明界，或在 `to_rank3` 路径上补等价断言（C45 自身条目；独立 C45 读者 OPEN，非 M2 阻塞） |
| 7.13e | C45 内守卫不可达支 | `selector7.small_runner_time` L66–67（count = 6 → C45 五速 `selector.select` → `select_large`、`selector.safe_center`、`sub.normals`／`feasible_point`／`det`／`solve`、`pairs.det`）；`layered` 的 closed 模式（`closed`、`ints_closed`） | 无 | — | **TEST**（守卫论证）：count = 6 需 \|reduced\| = 5，而 L92 断言 \|reduced\| ≤ r+1，`to_rank3` 只在 r ≤ 3 调 `safe_center`（L27／L30），故 ≤4；`t7.read` 两处调 `layered` 都用缺省 mode="strict"。本件全部运行中这 10 个函数调用 0 次 | — |
| 7.14 | 闭整数验收 | `d4cl7.ok` L18、`accept_strict` L87、`_cert` L334 | 6 行 | 冻结常数 | **PROOF**（Q062-A00 §1；Q106-A00 §1） | — |

N=7：PROOF 3、TEST 15、OPEN 4、GAP 0。（v0.8：3／12／7／0）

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
| A1 | finite | `selector.select` L182（补位 L189 ≤4）→ `short_input` L44、`finite_table` L39 | 冻结表 finite.json | 冻结有限表 | **PROOF**（Q070-A00 §4；Q051-A00 §1）；**中心 D₀≤876g PROOF**（Q157-A00 §2：C5 冻结登记 D_tab＝表项约分后最大分母＝876，绑 selector v0.1 冻结入口所载 finite.json SHA-256 `ac9e2b951b205d02242fea7734553d05807c2f698b4ebf469a6a378f47ec9b72`；Q154 穷尽 9,789 项、时刻均在 (0,1)；换表须重算重绑；C5 关闭） | — |
| A2 | rank4／rank3-Z14／middle-babai | `geometric` L153（L160、L167、L175） | HKZ、LLL、SVP 节点、egcd | a3 位长显式；a4 位长显式；a5、a6 冻结常数 | **PROOF**（Q084-A00 §1 a3；Q070-A00 §1 a4–a6）；中心：非平面几何支 **D₀≤24g‖U‖²≤120V·max(V,25) PROOF**（Q157-A00 §2，按各支 δ_c 与 lift_projection 整性，U=S₂）；本件 rank4 518、rank3-Z14 10、middle-babai 47＋91 次全部闭证书通过（TEST 旁证） | — |
| A3 | low_relation：rank3／rank2／rank1 | `low_relation` L122 → `centre_grid` L85（L88 分母循环、L92 product、L94 列循环；调用 L135、L144、L146） | **签三数（TEST，§4.2）**：每次调用格点数 ≤ Σ_{d∈ds} d^k，k = len(base)：L135 k=3、ds=(2,6,4,12,11,10,9,8,7,5,3) → **6,083**；L144 k=2、同 ds → **649**；L146 k=2、ds=13..24 → **4,250**；每格点内层 L94 ≤ 5 列；L89 跳过只会更少 | 冻结常数式 | 中心：非平面几何支（rank3／rank2／rank1）**D₀≤24g‖U‖² PROOF**（Q157-A00 §2）；格点三数 **TEST**（代码推导＋观测：L135 233 次调用最多 6,083、L144 195 次最多 649，0 违例；L146 0 次执行）；低层 egcd／image_basis 次数 PROOF（Q084-A00 §1，每次 select ≤ 24λ+8L+200、≤ 1512λ+7956） | A00 验收三数；L146 可达见证（或不可达证明） |
| A4 | plane-middle | `geometric` L177 `reduced_plane` L115（`lll` L124）→ L178 断言 D ≤ MIDDLE_BOUNDS[Z] → `plane_time` L106 → `poly45.rule` L42（`polygons` L27、`clip` L10、`egcd` L6／while L8） | 标签 c_i（引理 LB）、前缀候选 T、满标签 N₅、clip ≤ 2T；egcd；二维 LLL | 候选／多边形：只依赖 D 的常数（L178 断言）；egcd、LLL：对 L 线性；位成本未签 | 中心：平面支**条件界** D₀≤2g(|a|+|b|)Λ³≤5.28g‖U‖Λ³ **PROOF**（Q157-A00 §2，Q087 弦插值及顶点分母前提），plane-middle **Λ≤1000**（Λ²≤216×4630=1,000,080<1001²，Λ 为整数；C3 勘误，Opus 写回正式件）；算术次数 **TEST**（§4.2：Q087-A02-v2-FIX1 §1–3 PROOF 候选＋Q091 PASS，Hesper 对 v2 代码逐行核、91 次 polygons 观测 0 违例）；位成本 **OPEN**；自然 rule 命中 0 **GAP**（Q113-A00 §3） | 位成本显式界；可达自然见证或不可达证明 |
| A5 | plane-low | `low_relation` L143 `reduced_plane` → L150 → `plane_time` | 同 A4；D ≤ 470,084（Q075） | 同 A4（D 界是定理，代码不断言） | D 与包络 PROOF（Q075-A00 §2）；中心：平面支条件界 D₀≤2g(|a|+|b|)Λ³ **限 Q075／Q087 合法入口包络**（Q157-A00 §2），分支覆盖另按原 GAP 追踪；算术次数 **TEST**（同 A4，T ≤ 2,751,201,114）；位成本 **OPEN**；长 plane-low **GAP**（Q110-A00 §2、Q113-A00 §3；本件 70/70 长平面输入仍转 rank1） | 同 A4；长样本见证或不可达证明 |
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

### 4.4 ZR／kernel 调用图摘要（全表 `PT019-Q124-ZRK-CALLGRAPH.tsv`）

- **范围**：CL6 = 冻结 `q109/run/frozen/q052`（m2_first ef21a943…、zrd4 175ab6d4…、chain6 53a9bfe5…、umn e1e0daeb…、src/tfn_sr 548ef333…、src/b14 45e0ceb3…）＋ f5int 8ac56bce…；CL7 = 冻结 `q029/q099/frozen/q058`（同名四件 SHA 与 q052 相同，另 g7 da32a0a3…、g1 e6ade9a2…、chain7 2b0233ad…、d4 38de71e0…、src 同）＋ f5int。入口 = 测试链文件（`chain6_v6.py`；`g2cl7`／`threefcl7`／`d4cl7`／`cl7bind`）里引用到的全部范围内函数，加 cl7load L386 的 `F5int`。
- **CL6 自然到达（39）**：m2_first.entry、d_all_fail、mu、lifts、basis_rows、int_kernel、rank_exact、lr2sq_time、ok_closed、sgn；zrd4.relation_basis、lll、lagrange、gso、gram_dets、is_lll、n2、failure_ok；chain6.dot；umn.construct、det；tfn_sr.fold、has_relation（含嵌套 sums）、k_sharp、r_bound、s_bound、sin_up；f5int.F5int、F3、S3、U3、v5、alpha_step、ok、dist、Nof、deg、in_arc。
- **CL7 自然到达（30）**：g7.entry、d_fails_all、lifts、in_V、rank、basis_rows、int_kernel；g1.relation_basis5；m2_first.int_kernel、rank_exact；zrd4.relation_basis、lll、lagrange、gso、gram_dets、is_lll、n2；chain6.zr_readout、solve、ext_unit、dot；umn.construct、det；tfn_sr.fold、has_relation、sums、k_sharp、r_bound、s_bound、sin_up。
- **静态不可达**：CL6 58、CL7 90（各模块的 mode_*／sample／main、`zrd4.chain_noscan` 本身、`m2_first.witness`、b14 全部、chain6 自带的 chain／certify2／umn_r 等），全部运行 0 次，与 AST 闭包一致；CL6 链用自己的 `zr_readout`／`solve`／`ext_unit`（AST 与冻结 chain6 同名函数相同）。
- **行级**：`m2_first.int_kernel` L138（空行 break）自然 0 次，定向（相关行）到达；其余目标函数各行自然全到。

### 4.5 签界与核对（TEST，自代码推出）

| # | 位置 | 界 | 证明要点 | 观测（自然／定向） |
|---|---|---|---|---|
| K1 | m2_first L135（g7 L87 同） | 第 r 行 while 轮数 T ≤ max(1, 2·bitlen(m₁))，m₁ = 进入该行时 cols ≥ pc 的最小非零 \|A[r][c]\| | ① Python `//` 取下整：余数与除数同号且 \|余\| < \|主元\|；② 第 1 轮后该行各非零元与主元同号，此后各轮同号；③ 未完成则下一轮主元 m_{k+1} < m_k；④ 第 k+1 轮旧主元 m_k 被 m_{k+1} 取模：余非零时 m_{k+2} ≤ m_k − m_{k+1} 且 < m_{k+1}，余为零时 m_{k+1} ≤ m_k/2；两者都给 m_{k+2} < m_k/2（k ≥ 1）；⑤ m_T ≥ 1 ⇒ T ≤ 2·bitlen(m₁)；空行只在第 1 轮 break | 每行逐轮核 ③④⑤：单行 5,866／12,954、多行 160／4,318 次调用，0 违例；最多 T 19／299（斐波那契输入），比值 ≤ 0.75 |
| K2 | 单行调用（zrd4 L74、g1 L28、C3 L152／g2cl7 L106、umn_r L254／g2cl7 L65） | T ≤ 2·bitlen(min 非零 \|x_c\|)；每轮 ≤ m−1 次整除、≤ (m−1)(m+1) 次乘减 | K1 取 r = 1（第 1 行未被改写） | 同上 |
| K3 | 多行调用（chain6_v6 L518／L524、g2cl7 L133） | **OPEN** | 第 r ≥ 2 行的 m₁⁽ʳ⁾ 是改写后的元；缺 A·U 中间元位长的显式界。int_kernel 不是 Bareiss（无分数、无整除消去），是整数幺模列变换（逐行 Euclid） | 位长增长（输出 − 输入）：自然 ≤ 5 位；定向 m2_first ≤ 62、g7 ≤ 82 位（输入 ≤ 21 位）；单行自然／定向 ≤ 1 位 |
| LG1 | zrd4 L64（`lagrange`） | T ≤ 2·log₃ S₀ + 2，S₀ = min(‖b₁‖², ‖b₂‖²) | 第 i ≥ 2 轮：b₂ = a（上一轮 b₁），b₁ = b 已对 a 尺寸约化，\|⟨a,b⟩\| ≤ ‖a‖²/2；c = a − q b。q = 0 ⇒ c = a 不换；\|q\| = 1 ⇒ ‖c‖² = ‖a‖² − 2\|⟨a,b⟩\| + ‖b‖² ≥ ‖b‖² 不换；\|q\| ≥ 2 ⇒ \|μ\| ≥ 3/2，‖a‖² − ‖c‖² ≥ 2‖b‖² > 2‖c‖²，故换时 ‖c‖² < ‖a‖²/3。于是 S_j < S_{j−2}/3（j ≥ 2），整数 S ≥ 1 | 逐轮核 3S_j < S_{j−2}：自然 771、定向 7,161 次，0 违例；最多 T 6／149，比值 ≤ 0.50／0.41 |
| Z1 | chain6 L169（chain6_v6 L316 同，AST 相等） | 陪集恰 2^(r−1)（r = 3、4、5 → 4、8、16；zr_stress r = 2 → 2）；每陪集候选 \|cand\| ≤ 1 + 2·C(r,2) + r = r²+1 | `product` 对 len(Mrel) 个二元组，len(Mrel) = r−1 由 zrd4 L80／g1 L31 的秩断言保证（且 floor z ≠ floor z + 1，各组互异）；cand 来自 L180–186 三类 | 逐次核：自然 2,917、定向 2,159 次，陪集数全部相等；cand 最多 5／10／17／26，恰顶界 |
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

### 4.7 · 中心分母绑定与 C45 `pairs.int_kernel` 可达性（Q150，TEST）

全部为 Hesper 自测 TEST，不记 PROOF。运行：Q137 七条 CL6 命令（chain6_v7）＋ CL7 cl7chain_v4 chain 45×8、46×8、edge 3/20；受测链 stdout 与 Q137／Q126／Q132 基线 **10/10 逐字节同**（`q150/logs/rc.txt`）。插桩只在 `cl7load.CL7` 类方法外包一层并读调用帧局部量，返回原对象；冻结件只读。

**中心分母（Q149-A00 §2 指定核查）**

| 链 | 现行中心构造 | 中心调用 | D₀ 对 Q138 界 | D₀｜lrc_time D（CL7：D·g） | 首中相同 | 观测最大 D₀/V |
|---|---|---|---|---|---|---|
| CL6 | `umn_r`／`certify2`／`zr_stress` → `f5_time` → `CL.f5_centre` → F5-INT `F5int`（不是 lrc_time） | 14,228（自然 chain6／6b／6s 218） | **≤2V 违例 3,315**（其中 chain6／6b／6s 33） | 4,006 | 3,968 | **5**（如 v=(1,2,5)→D₀=25） |
| CL7 | `umn_r7` → `w6`、`threefcl7.certify` → `cl7bind.w6_time` → A49-T01 `selector.select`（不是 lrc_time） | 3,312（chain 45／46 共 139） | **≤10V 违例 38**（全在几何支 41 次中；finite 3,271 次全 ≤10V，最大 6V） | 340 | 337 | **40,940**（rank2；D₀=66,855,536，V=1,633） |

- **结论：Q149 的 lrc_time 首中前提不适用于现行 F5-INT／A49-T01 中心路径**（两者都不按 (D, c) 升序取首个闭时刻；首中相同仅 CL6 28％、CL7 10％，且只出现在 CL6 的 F3／m0／m2 支与 CL7 的 finite 支）。**Q138 的 D₀≤2V／≤10V 不转移**；6.5–6.7、7.7–7.10 的中心 D₀ 在 v1.2 记「待替代分母界」（v1.3 已按 Q157 替换，见本节末 v1.3 段）。
- **CL6 替代界候选（TEST，读 `f5int.py` 推出，待审）：D₀ ≤ 5V。** 依据：F3 单值 1/(2a)；S3 分母整除 u₁+u₂；无 5 的倍数 1/5→5g；一个 5 的倍数 θ=1/n 或 κ/n，n=5^(1+v₅(u))≤5u，t=(θ+α)/5 → 5n·g≤5V；两个 → 整除 u₁+u₂；三个（m3）→ F3 递归 ≤ 5·(V′/5)，再 ×5·g ≤ 5V。实测 14,228 次全 ≤5V、等号可达；定向（1..36 内全部 1–4 元集 66,711 个＋随机 20,000 个至 2⁴⁰）0 违例。
- **CL7 替代界须为二次型（TEST）：** A49-T01 几何支返回 `time_at` = F(⟨residual,U⟩, ‖U‖²) mod 1（selector L63–68），分母整除 den(residual)·‖S2‖²；实测几何支 D ≤ 8·‖S2‖²（m=D/gcd(D,‖S2‖²) ≤ 8），finite 支由冻结表给出（实测 ≤654）。替代界需要：(i) residual 分母的显式上界（centre_grid 分母 ≤24、HALF、2/5、babai γ），(ii) 由此 D₀ ≤ g·m_c·‖S2‖² ≤ 5·m_c·g·max(V/g,5)²，(iii) finite 表的最大分母（冻结常数）。
- W：两链返回 t∈(0,1)（CL6 14,228/14,228、CL7 3,312/3,312），Q144 §4 的 \|t\|≤1 条件在观测中成立（TEST）。

**C45 `pairs.int_kernel`（Q148-A00 §(b)）**：静态（`q150/static150.py`，钉住 SHA）——唯一直接调用者 `sub.sub_lattice` L82，其唯一调用者 `sub.check`，再无调用者；`t7.read` 闭包 39 个 C45 定义不含它；CL6／CL7 运行期可达的加载器方法只有 `a49_select`（＋CL6 `f5_centre`），`CL7.c45_read`／`cl7bind.c45_fallback` 无调用者，运行期可达 C45 定义 0。动态（sys.monitoring PY_START）——10 条运行中 C45 代码对象只在加载期启动（每次 54 次、18 个代码对象，含 `pairs.<module>` 1 次），运行期 0；`pairs.int_kernel` 加载期 0、运行期 0。**pairs 模块被加载（模块体执行、定义 int_kernel），int_kernel 从未执行。**

**v1.3 段（Q151／Q157 裁定）**：(1) C45 可达性：Q151-A00 §(b) 关闭现行冻结 CL6／CL7 对 pairs.py L18 int_kernel 的可达性追查，登记「仅加载，现行入口无执行路径」；独立调用 sub.check／sub_lattice 的算法、增幅与成本按 C45 专项 OPEN，移出 M2 阻塞。(2) CL6：Q157-A00 §1 签 Q152-v2 的 D₀≤5V 与 0<t<1 为 PROOF，限 chain6_v7 规范化后的 F5-INT 入口及实际尺度恢复；本节 14,228 次实测（最大 D₀/V＝5，等号可达）为 TEST。(3) CL7：Q157-A00 §2 签非平面几何支 D₀≤24g‖U‖²≤120V·max(V,25)（PROOF）；平面支条件界 D₀≤2g(|a|+|b|)Λ³≤5.28g‖U‖Λ³（plane-middle Λ≤1000 按整数勘误；plane-low 限 Q075／Q087 包络）；finite D₀≤876g 绑 finite.json `ac9e2b951b205d02242fea7734553d05807c2f698b4ebf469a6a378f47ec9b72`（PROOF）。本节观测最大 D₀/V＝40,940 只作样本统计（Q151 §(c)），与 120·max(V,25) 不矛盾。Q149 的 lrc_time 条件界保留其原入口；Q154 的 17,540 条重放只作 TEST。

## 5 · 阻塞项（按 Q116-A00 §4 的推进顺序）

0. **v1.3**：M2 阻塞／非阻塞逐行划分见 §7；中心分母（原第 4 项「须替代分母界」）已由 Q157 关闭；C45（原第 2 项）现行链可达性已由 Q151 关闭，7.13a／7.13c／7.13d 为独立 C45 读者 OPEN、非 M2 阻塞。以下 v1.2 各项保留作推进记录。

1. **7.12**：R7 已接入（Q126 回归 TEST）；Q132 换 plane7 v3（cl7chain_v4），chain 45 逐字节同、chain 46 补跑完成，族级预处理由千秒级降到十余秒；待 A00 接入验收及审 Q129 引理 W／I。v0.9 原文：R7 已接入 cl7chain_v2（Q126 回归 TEST），待 A00 接入验收。
2. **C45**：L25 运行时兜底已在 cl7chain_v2 拆除，新调用图读时 C45 调用 0（TEST）；接入验收后 7.13 及子行移出现行路径，c10 不再阻塞运行路径。c10 层数与格线（7.13d）、7.13a／7.13c 覆盖、位成本作为 C45 自身缺口保留。
3. **A49**：A3 三数已签 TEST（待 A00 验收；L146 无见证）；A4／A5 算术次数 TEST、位成本 OPEN；自然 rule 与长 plane-low 两个 GAP。下一步 ZR／kernel。
4. **ZR／kernel**（v1.2）：6.0c／7.0c 数学子栏 Q139 PROOF、实现子栏 Q141 限域 TEST，整行 OPEN（总位成本、可变行数多项式界、Decimal 护栏严格化）；ZR 各层按调用点引 Q144 LN／LLL／GJ／PL PROOF 与 Q149 ext_unit 条件 PROOF；中心 D₀／W 的 Q149 条件 PROOF 限 lrc_time 入口，现行 F5-INT／A49-T01 中心分母 Q138 界不转移（Q150 TEST，§4.7），须替代分母界；C45 `pairs.int_kernel`（L18）现行入口静态不可达、动态 0 次执行、只在加载期定义（Q150 TEST，§4.7 附）。v1.1 原文：Lagrange、陪集数、v5、单行核、C3 绑定已签 TEST（待 A00 验收）；多行 int_kernel 位长增长 OPEN（6.0c、7.0c）；Fraction 位成本未签。
5. **实现改动**：CL7 `dispatch7`（7.0c–7.3）与 R12(7) 单删＋K1 断言 Q130 已落实（TEST，待 A00 验收）；dim 4／5 自然覆盖 0 另记 GAP。CL6 单删 Q137 已落实（6.2 TEST：`chain6_v7` 删末行；删位 drop 3 已由 Q142-A00 采用；LR2-SQ 定向覆盖 9/9（Q147）；全域实现正确性 OPEN）。v1.0 原文：仍待落实：CL6 单删（6.2：`chain6_v6` L516 仍跑四删，本件未改）；CL6 改调冻结 C3（6.7；v0.8 已给逐行等价＋回归）。v0.8 原文： **实现改动（已裁定、待落实）**：CL6 改调冻结 C3（6.7；本版已给逐行等价＋回归，A00 可改认此为绑定）；CL6／CL7 单删（6.2、7.3）；写 `dispatch7`（7.0c–7.3）。
6. A00 验收冻结常数盒登记（6.0a–c、7.0a–b）。

## 6 · 状态计数

| 段 | PROOF | TEST | OPEN | GAP | 合计 |
|---|---|---|---|---|---|
| N=6 | 4 | 8 | 1 | 0 | 13 |
| N=7 | 3 | 15 | 4 | 0 | 22 |
| 共用 | 2 | 1 | 0 | 3 | 6 |
| **合计** | **9** | **24** | **5** | **3** | **41** |

v1.3 对 v1.2（PROOF 9、TEST 24、OPEN 5、GAP 3）：行状态无变化（Q151／Q157 只签分项界并移阻塞清单）；新增 §7 阻塞划分：阻塞 26、非阻塞 15。v1.2 原注：v1.2 对 v1.1（PROOF 9、TEST 24、OPEN 5、GAP 3）：行状态无变化；改的是子栏与分项引用（Q139／Q141／Q144／Q147／Q148／Q149／Q134），dim-4 LR2-SQ 侧记 GAP 由 Q147 关闭（覆盖 TEST），不并入行状态。v1.1 原注：对 v1.0（PROOF 9、TEST 23、OPEN 6、GAP 3）：OPEN → TEST 1 行（6.2，待 A00 验收）；dim 4 LR2-SQ 出口见证另记 GAP，不并入行状态。v1.0 原注：对 v0.9（PROOF 9、TEST 23、OPEN 6、GAP 3）：行状态无变化；7.12 行内 chain 46 OPEN 注已解除（Q132 补跑完成），v3 族级界记 TEST 待 A00。v0.9 原注：对 v0.8（PROOF 9、TEST 20、OPEN 9、GAP 3）：OPEN → TEST 3 行（7.1、7.2、7.3），均待 A00 验收；7.0c 仍 OPEN（K3）。v0.8 原注：对 v0.7（PROOF 9、TEST 18、OPEN 10、GAP 4）：OPEN → TEST 1 行（7.12）、GAP → TEST 1 行（7.13），均待 A00 接入验收。v0.7 原注：对 v0.6（PROOF 9、TEST 11、OPEN 17、GAP 4）：OPEN → TEST 7 行（6.4、6.5、6.6、6.7、7.7、7.8、7.9）。6.0c、7.0c 仍 OPEN；A4、A5 仍按最弱项记 GAP。

## 7 · M2 阻塞／非阻塞划分（v1.3 新增）

口径：「M2 阻塞」＝ N=6 与 N=7 现行全链（CL6 chain6_v7、CL7 cl7chain_v4＋dispatch7）免扫描签署前必须由 A00 签为 PROOF（或由 A00 改口径移出）的行；已签 PROOF 的行不阻塞；C45 读者在现行链无执行路径（Q151-A00 §(b)），其行不阻塞。状态列与 §2–§4 同（行状态未改）。

| ID | 段 | 行状态 | M2 | 依据／缺口类别 | 剩余（摘要） |
|---|---|---|---|---|---|
| 6.0a | N=6 | TEST | **阻塞** | 验收 | A00 验收盒登记（覆盖论证已写） |
| 6.0b | N=6 | TEST | **阻塞** | 验收 | 同 6.0a |
| 6.0c | N=6 | OPEN | **阻塞** | 证明＋绑定 | 总位成本（条件位成本模型＋按入口固定 m、B、R 实例化 Q139 闭式）；Decimal 护栏改纯整数包络；可变 R 多项式界（N=6,7 固定行数下须 GPT 定口径） |
| 6.1 | N=6 | PROOF | 非阻塞 | 已签 | — |
| 6.2 | N=6 | TEST | **阻塞** | 证明 | chain6_v7 全域实现正确性（冻结域→固定单删→辅助参数→两种秩二出口的前提传递，绑代码及总返回） |
| 6.3 | N=6 | PROOF | 非阻塞 | 已签 | — |
| 6.4 | N=6 | TEST | **阻塞** | 验收 | A00 签 V1（v5 轮数）与 F5-INT 适配；中心已 PROOF |
| 6.5 | N=6 | TEST | **阻塞** | 证明＋验收 | 总位成本（Q144／Q149／Q157 分项合成）；Z1、K1 由 TEST 升签 |
| 6.6 | N=6 | TEST | **阻塞** | 证明＋验收 | 同 6.5；LG1 升签 |
| 6.7 | N=6 | TEST | **阻塞** | 绑定＋证明 | C1「逐行等价＋回归」认可为绑定（或改直调冻结段）；总位成本 |
| 6.8 | N=6 | PROOF | 非阻塞 | 已签 | — |
| 6.9 | N=6 | TEST | **阻塞** | 随动 | 随 A1–A5（A3–A5 关闭后 A00 复签） |
| 6.10 | N=6 | PROOF | 非阻塞 | 已签 | — |
| 7.0a | N=7 | TEST | **阻塞** | 验收 | A00 验收盒登记 |
| 7.0b | N=7 | TEST | **阻塞** | 验收 | 同 7.0a |
| 7.0c | N=7 | OPEN | **阻塞** | 证明＋绑定＋验收 | 同 6.0c（CL7 m≤6、提升高度 24 TEST→证明）；A00 验收 dispatch7 |
| 7.1 | N=7 | TEST | **阻塞** | 验收 | A00 验收 E0Violation 处理器 |
| 7.2 | N=7 | TEST | **阻塞** | 验收＋覆盖 | A00 验收处理器；dim 4 自然覆盖 0（侧记 GAP：自然见证或 GPT 改口径） |
| 7.3 | N=7 | TEST | **阻塞** | 验收＋覆盖 | 同 7.2（dim 5） |
| 7.4 | N=7 | PROOF | 非阻塞 | 已签 | — |
| 7.5 | N=7 | TEST | **阻塞** | 随动 | 随 A1–A5；中心按支 PROOF（平面支为条件界） |
| 7.6 | N=7 | TEST | **阻塞** | 随动 | 同 7.5 |
| 7.7 | N=7 | TEST | **阻塞** | 证明＋验收 | 总位成本；Z1 升签 |
| 7.8 | N=7 | TEST | **阻塞** | 证明＋验收 | 同 7.7 |
| 7.9 | N=7 | TEST | **阻塞** | 证明＋验收 | 同 7.7；LG1 升签 |
| 7.10 | N=7 | TEST | **阻塞** | 验收＋证明 | Q111 实现 TEST 升签；总位成本 |
| 7.11 | N=7 | PROOF | 非阻塞 | 已签 | — |
| 7.12 | N=7 | TEST | **阻塞** | 绑定＋验收 | v3 源码绑定／表表示／读出次序 TEST 待验收；A00 接入验收（具名覆盖缺口不阻塞） |
| 7.13 | N=7 | TEST | **非阻塞** | C45 现行路径外：Hesper 按 Q151-A00 §(b) 归类（待 A00 确认） | 独立 C45 读者项（TEST） |
| 7.13a | N=7 | OPEN | **非阻塞** | C45 现行路径外：Q157-A00 §3 明列 | 独立 C45 读者项（OPEN） |
| 7.13b | N=7 | TEST | **非阻塞** | C45 现行路径外：Hesper 按 Q151-A00 §(b) 归类（待 A00 确认） | 独立 C45 读者项（TEST） |
| 7.13c | N=7 | OPEN | **非阻塞** | C45 现行路径外：Q157-A00 §3 明列 | 独立 C45 读者项（OPEN） |
| 7.13d | N=7 | OPEN | **非阻塞** | C45 现行路径外：Q157-A00 §3 明列 | 独立 C45 读者项（OPEN） |
| 7.13e | N=7 | TEST | **非阻塞** | C45 现行路径外：Hesper 按 Q151-A00 §(b) 归类（待 A00 确认） | 独立 C45 读者项（TEST） |
| 7.14 | N=7 | PROOF | 非阻塞 | 已签 | — |
| A1 | 共用 | PROOF | 非阻塞 | 已签 | — |
| A2 | 共用 | PROOF | 非阻塞 | 已签 | — |
| A3 | 共用 | TEST | **阻塞** | 验收＋覆盖 | A00 验收格点三数；L146 可达见证或不可达证明 |
| A4 | 共用 | GAP | **阻塞** | 证明＋覆盖 | Fraction 位成本显式界；自然 rule 命中 0（GAP：自然见证／不可达证明／GPT 改口径） |
| A5 | 共用 | GAP | **阻塞** | 证明＋覆盖 | 同 A4；长 plane-low GAP；中心界只在 Q075／Q087 包络内 |
| L | 共用 | GAP | **阻塞** | 工程＋覆盖 | 加载器内省完备性 GAP（列举并封闭内省路径，或 GPT 认可限域工程验收） |

| | PROOF | TEST | OPEN | GAP | 合计 |
|---|---|---|---|---|---|
| M2 阻塞 | 0 | 21 | 2 | 3 | **26** |
| 非阻塞 | 9 | 3 | 3 | 0 | **15** |
| 合计 | 9 | 24 | 5 | 3 | 41 |


终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
