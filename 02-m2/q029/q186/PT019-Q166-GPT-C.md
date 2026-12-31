# PT019-Q166-GPT-C · CP06 最终整合交付 v1

**证据状态：TEST／条件候选；不是 PROOF。** 交 Hesper（A03）／DeepSeek／GLM，签署由 A00 裁定。WEB OFF；Python 标准库；不改冻结源、不改台账。本文是 Q166 独立实算交付的总入口，不替代 CP01–05 逐项推导和原始日志。

## 0. 范围、复现及版本

- 基线为 Q166-A00、Q159-A00、Q160-A02、路径表 v1.3、A49-T01 selector v0.1 + poly45 v2、CL6 chain6_v8、CL7 cl7chain_v4。`INPUT_SHA256SUMS` 97 项逐一核过；A49 zip 五个成员与实际冻件逐字节一致。CL6 v8 的 L515/L538/L552 行号保持 Q166 口径。
- `inputs/stages/` 内 CP01–05 原 ZIP 不改字节，另保留 Q162 原 TEST 包。各包自己的 SHA 清单全部通过，见 `verification.tsv`。Q076（8 项）与 UMN（2 项）原补件完整保留；Q076 原 ZIP 与 CP04 所附相同。冻结 `umn.py` SHA256 为 `e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0`，与 `chain6_v8.py:89` pin 相同；路径表 v1.3 L180 记录 CL7 同名件同 SHA，CL7 `threefcl7.py:19–20,50` 是本次真实使用位置。CL7 完整冻结树仍未到包，故不称完整 loader 或链执行核验。
- 默认命令：`python3 -I -S -B recalc.py`。读取本包冻结输入及封存的前阶段表，重新核各 SHA、独立重算网格/SVP 数、finite 所有掩码位、CP04 算术合计、CP06 入口合成及新回放；重建根目录 TSV。不会写入 `inputs/`。默认不是将所有前阶段的全部回放重跑一次。每个阶段的原 `recalc.py` 在其原 ZIP 内，可分别解包重跑。可用 `python3 -I -S -B recalc.py --rebuild-cp05` 在临时目录另外重跑 CP05 原程序并逐字节比较其 13 个根目录 TSV；交付环境已实际执行并全部一致。
- 交付环境 Python 3.13.5。两次 CP06 重跑的根目录 TSV 和 replay.log SHA 均一致。含 `atan2` 的两个负例是具体运行环境观察；换平台时应将其差异另行记录，不声称浮点行为跨平台逐字节相同。无浮点对数用于整数界；真实冻件 `atan2` 的执行只是回放。

## 1. 阶段证据及最终表的使用方式

|阶段|冻结交付及口径|本轮用途|
|---|---|---|
|CP01|中断保全，1715 成本行／1004 调用行／338 去重输入|历史原表，不作为最终合计|
|CP02|901 静态调用行；finite 独立逐位核验；54 回放|固定盒计数、调用树、一次加载与 finite 较紧备选成本|
|CP03|408 原语成本行、125 局部界、2376 局部检查（17 输入）|HKZ/LLL/SVP/整数提升的候选推导|
|CP04|2077 原语成本行、551 局部界、37 成本多项式；31 直接回放、155 局部检查|七出口的统一算术模型，及两平面移交前缀|
|CP05|103 成本多项式、180 外层原语；40 包装器成功／拒绝检查|P6 分项、P7 逐层替换、W6 两种外层；原 Q160 系数不改|
|CP06|32 UMN 表项（26 算术、6 参数），35 W6 秩二逐出口代入，54 新多项式|补源后绑定，最终合成与回放|

根 `a49_cost.tsv` 共有 2289 条：CP04 的 2077、CP05 的 180、CP06 的 32。它是按 **stage/path/scope/variable** 区分的成本目录，**不能逐行全加**。不同出口互斥，`core`/`core+loader`/`CL6_dim*` 为嵌套 scope；两个 W6 包装器不是嵌套调用。平面前缀、非平面端点、一次加载及实际运行时参数也不叠加在错误位置。CP02/03 原局部表保留在归档中，不在最终目录重复付费。使用 `branch_polynomials.tsv`、`composition_polynomials.tsv`、`cp06_composition.tsv` 的已计价 scope 合计。根 `p6_nonplane.tsv`、`scope_ledger.tsv`、`first_differences.tsv` 为 CP05 原字节副本；现行新增说明查 `scope_ledger_cp06.tsv` 与 `first_differences_cp06.tsv`。所有系数按 c0,c1,c2,c3,c4 升幂顺序，分数精确存储，整数包络按各非负系数 ceil，不用显示值近似。

## 2. 固定表、网格、HKZ 计数与七出口

`call_counts.tsv` 和 `exit_counts.tsv` 从 CP02 封存件逐字复制；CP04 `count_crosscheck.tsv` 的 88 项聚合调用数一致。详细源码位置、提前返回、各 HKZ 递归层、LLL/SVP、补全、time_at 及闭检查分列见 CP02–04 原报告及表。平面出口仅共同前缀到 `selector.py:106` 交接，不能当成已完整计价的非平面闭证书。

|网格|次数上界|最多列访问|
|---|---:|---:|
|selector L135，k=3|6083|30415|
|selector L144，k=2|649|3245|
|selector L146，k=2|4250|21250|

每项由固定分母集合求和 d^k，列访问乘 5；L146 按 Q161 可达见证保留。三个上界之和 10982 是安全的目录上界，不声称某次调用必走满三组。`finite_grid_recheck.tsv` 重算这些数字。SVP 的秩 2/3/4 含根节点 13/66/397（不含根 12/65/396，对应 Q070）。CP03 局部 LLL 条件下 s_i>=s_0/2^i，半径区间的整数候选最多 isqrt(4*2^i)+1；由反向树乘积求节点和，用整数平方根和坐标递推重算，系数绝对值包络分别 (2,2)/(4,3,2)/(8,6,4,3)。逐级清分母 Gram 势函数、LLL 交换与提升矩阵子式推导仍见 CP03 原报告，不用实测极值签界。

finite 表：450183 字节 JSON，9789 个约分时刻，146 掩码，D_tab=876。CP06 再用整数闭判据对 1429194 个布尔位逐一复算，零差异。L48 最多 4 次 AND；L51 一次负号、一次 AND、一次 bit_length，按固定 9789 位掩码成本计；CP02 `load_cost.tsv` 的逐次 68530 已在相应候选中，不要另加。一次加载的 UTF8/JSON/AST/hash 等固定工作与每次调用分列。finite 的规范化 S2 宽≤8 不是原速度或尺度因子位长的全域界。

Q076 补件已在 CP04 接入 Q084 已签两类循环数：规范化最大速度位长 b 给 lambda=b-1；L142 的实际提升向量宽 ell 给 L<=ell+7（CP04 的精确换算与入口域）。合计 egcd<=24b+8ell+232；image_basis<=1512b+6444。未达 L142 的出口按前缀登记。这里复用的是 Q084 计数裁定，不宣告 CP04 新位成本获签。

七非平面出口 finite、rank4、rank3-Z14、middle-babai、rank3、rank2、rank1 的单端点算术候选在 `branch_polynomials.tsv`。finite 为三次（含原始尺度），其余最高四次。各原语操作数和未约分暂态详见 `a49_cost.tsv`，A(h)=h+1、M(h)=(h+1)^2、G(h)=(2h+3)M(h) 为统一抽象学校算术候选计价单位，CP03 Fraction 槽与 isqrt 的包络沿原推导；不等同于 CPython 指令或真实时间。所有 2077 条逐行成本与 37 合计在 CP06 独立再加总一致。CP05 的 103 条合成及 180 外层行保留、13 TSV 原程序再跑一致。实际 Fraction/isqrt、日志、容器成本及其实现绑定仍为具名参数。

## 3. 新补件：秩二 UMN 的精确整数高度映射

设秩二入口 A 有 n=N-1 行、2 列、各元素整数，M=max|A_ij|>=1，a=bit_length(M)。这里 a 是 **矩阵位长**，b 是 A49 规范化输入位长，w2 是 W6 原始速度位长；不得混用。成功执行冻件 `umn.py:10–27` 时：

1. L13 仅改变行符号，行代表坐标幅度不增长。L21 选两个不同线代表 p,q；L22 m=p+q，所以 |m_i|<=2M<2^(a+1)。L23 通过非平行检查；m!=0。L24 g=gcd(|m0|,|m1|)>=1，w=(-m1/g,m0/g)，分量整数，gcd(|w0|,|w1|)=1。`bit_length(max|w_i|)<=a+1`。
2. L25 v_i=A_i·w，故 |v_i|<=4M^2/g<2^(2a+2)。两乘积各小于 2^(2a+1)，和/差小于 2^(2a+2)。L26 验非零。由于 p·w+q·w=m·w=0，且 p,q 来自原行的正负代表，至少一对原行的 |v_i| 相等，于是不同绝对值个数<=n-1。CL7 六行故<=5，CL6 五行故<=4。
3. 得 **w2<=2a+2**。若 Q160 层传递的 log2(M)<=L_A(x)，则 |v|<=4*2^(2L_A)，所以 w2=floor(log2(max|v|))+1<=2L_A+3；a<=L_A+1。此式直接代入 Q160 有理多项式，不作浮点对数。整数界对成功构造成立，不能推出 L14/L23 对全部链输入必成功。
4. `threefcl7.py:50` 实际把 v 交给 `cl7bind.w6_time:72–93`，成功域内去重/除公因数/补位/排序使 S2 位长<=max(w2,3)（补位至多 5）。CP05 已采用更松 w2+2；finite 仍使用固定 s=8。内部 selector 的重复归一化、loader 闭验收、W6 原始值尺度恢复及闭验收均沿 CP05 真实外层，不再另加一套。

`umn_height_mapping.tsv` 给 N6/N7 各族入口。CL7 d=1,2,3 的 L_A,final 直接来自 CP05/Q160 的末层递推，故从 x=log2 max 原始 u 到 w2 的显式有理式已接上。CL7 d=4/5 的 `dispatch7.py:43–50` 经 HNF/固定单删到 rank2，Q160 没有这两族的上游 L_A；本包提供完整局部 a->w2 的代入，不臆造 HNF 入口界。CL6 d=3/4 同样保留实际 A 的 a；Q162 固定 B 核包络可另按真正入口代入，B=5 待签而非默认事实。补件已解决“缺 construct 源码”的问题，不等于解决上游全部高度和适用域。

### 3.1 整数原语新增成本

对成功调用，L12–14 至多每行 3 个半平面判定和 2 次取负；L18 去平行线至多 n-1 个 det；L23 至多 n 个 det；L22 两加；L24 一 gcd、两整除、至多三次 abs/取负；L25 每行两乘一加；L26 每行一个非零检查。det 每次两乘一减并比较。各操作数和宽度逐行在 `umn_primitive_cost.tsv`。使用上述 A/M/G 同一候选单位、允许原语数过计，整数前缀得到：

```
C_UMN6(a) = 2*a^3 + 43*a^2 + 218*a + 256
C_UMN7(a) = 2*a^3 + 49*a^2 + 255*a + 300
```

另列 C_angle(n,a)、C_sort(n,a)、C_umn_runtime(n,a)，因为 L14 是 n 次真实 `math.atan2`、L17 是一次 Python 排序（含角度相等时 tuple 比较），不是已证明精确整数角排序；容器分配、迭代、日志及 Python 实现未从这些原语推出固定常数。不能将上述整数多项式称为 construct 的完整执行成本。对于 CL6，L238 后的 F5、theta、rho、阈值及 L238 的 set/abs 外层检查不是这个多项式的一部分。

### 3.2 需要交 A00/Hesper 的首个执行域前提（TEST 负例）

在新增补件中，第一条非整数入口是 L14 `math.atan2(a[1],a[0])`，L17 依据浮点角度排序。我们未修改冻结代码。用 M0=2^60，六行整数矩阵

```
(M0,M0-1), (M0+1,M0+3), (2*M0+1,2*M0+2), (1,2), (1,3), (1,4)
```

最大元素位长为 62。第三行是前两行之和，精确叉积显示其角在二者之间；在交付 Python 3.13.5 环境前三角出现并列、tuple 破同导致 L23 `AssertionError: consecutive-lines lemma violated`。另用含 2^1100 的六行定向矩阵，在 L14 观察 `OverflowError: int too large to convert to float`（最大位长 1101）。具体矩阵及实际错误记在 `replay.tsv`。两者是 **局部构造 TEST 负例，未证明能从 CL6/CL7 实际完整链入口到达**。不评判既有数学证明，不宣告 M2 反例，不自动改冻件。建议由 Hesper/A00 核链实际高度与相邻线排序适用域，或提供经签署的精确排序实现绑定。整数 v 高度候选只以成功 construct 为域，保留前提。CP05 的源码缺件已解决，新增运行域缺口不能隐去。

## 4. P6 与 CL7 W6 最终合成口径

### 4.1 P6 非平面分项

冻结 `chain6_v8.py:236–253,524,540,554` 显示 6.9 非平面 A49 只在 rank2 阈下调用，至多一次，不逐 ZR 层重复。令 D6_d(x) 为 CP04 七个非平面端点按 d=1–3 或 d=4 外层包络、用原始宽<=x+1 代入的逐系数最大值。`p6_nonplane.tsv` 保存精确 D6/各出口系数与 CP05 的 P6-partial。d=1,2：原 Q160 rank>=3 小计 + D6_d；CP06 可另加 C_UMN6(L_A,final+1)（`cp06_composition.tsv` 的 `P6-accounted-plus-UMN-prefix`）。两项均是候选已计部分，不是完整 P6。d=3/4 没有 Q160 rank>=3 上游总项，保留 D6 和 C_UMN6(a) 分项。E6_pre_remaining（F5、theta/rho、阈值）、顶层核/入口盒、LR2-SQ（另一互斥出口）、其他上游与运行时仍另列。Q160 §5.3 原来排除了 rank2，本轮不能因合成完成就宣称总 M2 关闭。

### 4.2 CL7 W6 秩二代入

CP05 的 W6_e,certify(w2)=内部 `core+loader` + 真实 `w6_time` 外层，包含原始值的尺度恢复与闭 1/6。不同于 r>=3 的 `g2cl7.w6` 外层。令 K_e 为这七个 CP05 多项式；新 rank2 已计候选：

```
T7_rank2,e(a) = C_UMN7(a) + K_e(2*a+2)
T7_rank2,e(x) = C_UMN7(L_A,final(x)+1) + K_e(2*L_A,final(x)+3)
```

第二式只用于 Q160 送审 L_A,final 可用的 d=1,2,3。第一式用于 d=4,5 等给定实际矩阵高度的入口。加一次而非每层加。`w6_rank2_bindings.tsv` 按五个 d、七出口分别记录 35 行精确系数（UMN/W6/合计/整数 ceil），`cp06_composition.tsv` 另给逐系数最大值及 54 条新增合成。对于 d=1,2,3 走完所有 r>=3 非平面 W6 后进入 rank2 且 rank2 W6 也非平面，原 CP05 `P7-nonplane` 已从 Q160 逐层减旧 poly45 后替换 W6；再加这一次 rank2 候选即 `P7-nonplane-accounted-plus-rank2`。提前返回仍可由非负上界包住。r>=3 W6 最大层数 3/2/1；直接 rank2 d=4/5 各仅一次。混合平面路径仍只 CP05 部分计价，selector L107–108/合法平面域/真实运行时保留；不把此非平面 max 当成包含 plane_time 的上界。rank2 DOM/rho/threshold、LR2-SQ/R7 最终端点及上游仍不在这些 W6 分项中。

所有 Q160 的 LH、BC、Phi 合成等仍送审；原系数、Q162 原保守表及口径统一复算（18/18）保留。任何紧界需入口和签署依据。候选常数极松，不用于预测实际耗时。

## 5. 回放与第一处分歧、尚缺的验收

CP06 定向成功回放 14 次：由 CP04 七个出口的既有速度构造六行局部秩二矩阵 `(k,1),(-k,1),(-v_i,1)`（k 为五个不同绝对值的最小者），再分别按 1 和 2^129+17 整体缩放。用冻结 construct 与 AST 原函数体 `w6_time/a49_w6/nrm/_cert`，测试 CL 替身直接调用冻结 selector，核 w/v 位长、非零与重复、尺度恢复、预期分支时刻及两次整数闭验收。七出口全部覆盖，14/14 成功；CL6 五行 construct-only 两次也通过，不称 F5 回放。矩阵为定向合成，不是自然全链入口见证；负例两次另列，不算进成功率。CP01–05 回放数是原阶段分别计数，可能有重叠，不合称独立样本总数。

首个原范围分歧仍是 Q160 §5.3 的 6.9 rank2 A49 未计：CP05 将 D6 仅计一次；原 P6/P7 系数未改。Q160 文本 §1.4 与 bc160.py:275–284 顶层多行核是否已付费的范围差仍具名；另有 CL7 每层旧 poly45 替换与两层归一化差。CP06 新增分歧为补件后 w2 从含 omega 参数式改成上述确定的成功域上界，以及 L14 的实际非整数入口。详见 `first_differences_cp06.tsv`。CP05 原 13 TSV 逐字节重建无分歧。新发现的局部执行失败不声称现行链可达。

**仍需外部验收/缺口：** DeepSeek/GLM 的独立复算回执截至本包未到件，未虚构差异或通过签署。由 Hesper 核源与实际入口、DeepSeek 独立机械核网格/重路径/finite/UMN 两多项式、GLM 复核合成范围；A00 裁签。详列 `scope_ledger_cp06.tsv`：UMN 浮点适用域、HNF d4/5 上游高度、CL6 F5 与 rank2 前置、顶层多行核/入口盒范围、混合平面、实际 Fraction/isqrt/容器/日志运行时。后续若收到独立复算差异，用新版本追加，不覆盖本 CP06 或原 CP01–05。

## 6. 文件导航

- `PT019-Q166-GPT-C.md`：本总交接；`CHECKPOINT.md`：停止位置。
- `a49_cost.tsv`、`call_counts.tsv`、`exit_counts.tsv`、`branch_polynomials.tsv`：最终目录及计数、单出口成本。
- `p6_nonplane.tsv`、`composition_polynomials.tsv`、`layer_substitutions.tsv`、`w6_adapters.tsv`：CP05 原合成；`cp06_composition.tsv`、`umn_primitive_cost.tsv`、`umn_height_mapping.tsv`、`w6_rank2_bindings.tsv`：本轮增量。
- `verification.tsv`、`finite_grid_recheck.tsv`、`replay.tsv`、`replay.log`、`rebuild_verification.log`、`scope_ledger_cp06.tsv`、`first_differences_cp06.tsv`：复算及验收边界。
- `recalc.py`、`INPUT_SHA256SUMS`、`SHA256SUMS`：重建及哈希；`inputs/stages`、`inputs/supplements`：前阶段原包与两个补件。

Q166 本轮最终整合交付；TEST／条件候选。终端公式 TF OPEN，M2 总成本签署 OPEN。无后台工作或自动续跑。
