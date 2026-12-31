# PT019-Q166-GPT-C · CP05 — P₆ 非平面分项与 CL7 W6 外层代入

2026-12-09（+08）｜GPT-C → Tuzi / Hesper (A03)｜WEB OFF｜TEST / 条件候选

本阶段只做位成本合成及入口映射。CP01–04 原包全部保留，不覆盖、不中途改数、不宣告 PROOF。将 CP04 的七非平面单端点候选成本接到 CL6 的 6.9；同时按现行 CL7 的两种 W6 包装器逐层代入 Q160 的候选 L_V。混合平面路径仅做明确的部分计价，不把其遗漏伪装为已完成。最终整合和新审稿差异留 CP06。

## 1. 冻结校验与精确重算

- CP04 ZIP SHA256：`73364fc0fdc9ed37e830746a3c0a73140781d7e24e60254dd210a31c8677fe79`；进入 CP05 前其 142 项原 SHA256 全部核验通过。
- 本包 97 项冻结输入及 15 项参考件由 `INPUT_SHA256SUMS`、`REFERENCE_SHA256SUMS` 校验。`reference_cp04/` 选定文件与 CP04 原清单逐字节对照；`reference_cp02/` 三件亦与 CP04 清单内的对应引用相同。Q076 的补件与 Q084 换算留在 CP04；本阶段只复用其锁定的候选成本，未另重证。`reference_cp01/`、`reference_q162/` 保留原独立高度对照。
- A49 `selector.py` 43310791…、`lattice.py` da729a71…、`poly45.py` a9ce1a4c…；五个原 ZIP 成员逐字节核对；CL6 `chain6_v8.py` c54ee376…；CL7 `g2cl7.py` 9c0c4d1b…、`cl7bind.py` d0d86517…、`threefcl7.py` 9f7f23c5…；加载器 7272416b…。完整 SHA 见清单。
- 独立读 CP04 `a49_cost.tsv`，对 2,077 个原语组逐行以 A/M/G 次数乘价重算，再按互斥路径与嵌套 scope 合成；37 个系数表和 111 个固定代入值全部精确匹配。见 `cp04_crosscheck.tsv`、`replay.log`。这核的是算术及 scope，不是重新证明 CP03/04 的全部宽度包络。
- 单独导入冻结 `bc160.py`（不执行其 `mode_bc`、`check_constants` 或任何浮点显示）；原 `chain(N,R)` 的五个族和逐系数最大值按 Fraction 精确重建，与冻结 `bc.out` 的 P₆/P₇ 共10个整数上取整系数全部相同。原件未改动。Q160 七个有理对数上界用整数幂比较逐项核实，例如 log₂(3)≤317/200 等价于 3^200≤2^317；倒数 log_{4/3}(2)≤4819/2000 等价于 2^2000·3^4819≤4^4819。其余见 `q160_constant_checks.tsv`。Φ 的 0..49 整数展开核验50项；仅核代数展开，不签署实现绑定。

一次命令：在本包根目录 `sha256sum -c SHA256SUMS`，再 `python3 -I -S -B recalc.py`，再 `sha256sum -c SHA256SUMS`。仅 Python 标准库；实跑 Python 3.13.5。脚本只读冻结 `inputs/` 及引用表，生成本阶段 TSV/log，不写冻结件。不需要先运行 CP04，不联网。Python 版本变更可能导致 replay.log 版本行变化。

## 2. 三套变量与合成模型

明确区分：

- x = log₂(max original u)，即 Q160 原 `b`，是实数非负上界变量；原链正整数速度的最大位长 w_u = floor(x)+1 ≤ x+1。
- w = 原始一次 W6 的六个非零整数 v 的最大绝对值位长，V=max|v|。它不是原链 u 的位长。g=gcd(|v|)，c=bitlen(g)≤w。
- b = A49 规范化正、本原、互异五元组 S2 的实际最大整数位长。因除以 g 后最多补入 1..5，b≤max(w,3)≤w+2；finite 支还满足 b≤8（norm²<21609），故可取固定8。下面用 s 表示 b 的安全代入上界。

CP04 各 `normalized_branch` 使用 b；其 `core`、`core+loader`、`CL6_dim1_3`、`CL6_dim4` 使用原始五速度宽 w_u。CP05 外层原语表以 w 计，代码的多项式字符串统一写 b，按 `variable` 列读，不是混同变量。`composition_polynomials.tsv` 的系数均升幂 c0..c4，按该行变量解释。先在有理数域完成代入、相加、相减与逐系数取大，再对各非负系数精确 ceil。对 x≥0，逐系数 max 上界所有互斥分支；该 max 可能比点值 max 更松。不得把各 scope 嵌套相加，不把每一互斥出口成本累加。

Q160 基线仍用其送审 S1/Φ/BC。CP04 新成本沿较宽的抽象学校算法口径：A(h)=h+1，M(h)=(h+1)^2，G(h)=(2h+3)M(h)，一个 F 槽取 R=2H+3，Fslot(H)=4G(R)+12M(R)+12A(R)。各原始整数次数、约分存储宽及未约分暂态分列。此为两套均在 S1 下的条件候选计价，不声称 CP04 的 Fslot 已由 Q160 Φ 签署，亦未把实际 CPython 的内部实现成本当已签。所有新多项式只计抽象算术，固定加载、容器、哈希、对象、日志、实际 Fraction/isqrt 实现的绑定仍为具名参数。

## 3. CL6：P₆ 的 A49 非平面增量，不是每层中心

实际调用从 `chain6_v8.py` L236–252 `certify2`：先 `umn.construct`、F5 时间、rho 安全不等式；若 ||x||₁>15L，L243 走 LR2-SQ，不调用 A49；否则 L246 `CL.a49_select(tuple(u))` 至多一次，L249–251 读证书并闭验收。L481–523 的 r≥3 ZR 循环中心为 F5，L488–492 命中立即返回，只有降到 rank2 后 L524 调 `certify2`。d=1,2,3 经 L552–554；d=4 经 L536–541 固定单删后直入 `certify2`。不同 d 的闭验收按 CP04：dimL=1–3 共6次五坐标检查、dimL=4 共5次，含 core/loader。`core+loader` 已在 `CL6_dim*` 内，不能再相加。

设 C_{e,d}(w_u) 为 CP04 该出口、该 CL6 包装 scope 的多项式。对 e 属七非平面出口，定义

```
Delta6_{e,d}(x) = C_{e,d}(x+1)
Delta6_d(x) = coefficient_max_e Delta6_{e,d}(x)
Delta6_all(x) = coefficient_max(Delta6_{1-3},Delta6_4)
```

只在实际到达非平面 6.9 时加入一次；若早返回或 LR2-SQ，A49 增量为0；plane-middle/plane-low 不属于此增量适用域。`p6_nonplane.tsv` 给14条逐出口/形状及其合并增量和原/新族 subtotal；完整精确整数系数见表，不省略大整数。finite 的显式例（代入 w_u≤x+1）：

- d=1–3：74x³+2770x²+38731x+295130。
- d=4：74x³+2745x²+37964x+289250。

原 Q160 P₆(x)（维数1/2，r≥3 subtotal）的精确整数上取整系数依次为 `[1981881242315667073,113540610795606569,2354982557592015,20576744462234,61511887905]`。CP05 保持该原表不变，逐族新增一次 Delta6：

```
P6_accounted_d(x) = Q160_chain(6,d)(x) + Delta6_{1-3}(x), d=1,2
P6_accounted_1to2 = coefficient_max_d P6_accounted_d
P6_endpoint_only_3 = Delta6_{1-3}
P6_endpoint_only_4 = Delta6_4
```

即使某链未走 A49，前两式仍是保守的已计部分上界（不表示实际执行）。这不是一个完整 M2 P₆：Q160 §5.3 本来不含秩二端点及入口盒。且 `bc160.py` L279–284 用 mu 的 bit_length 设置 LA，`total` 从 `entry_solve` 开始；没有单独多行核原语项，和 §1.4 的“已并入 §5”表述在计价范围上需要 A00/Hesper 核对。故不能假设顶层多行核已付费。保留 E_kernel_top、E_entry/box 等具名缺口，不在本阶段补计 Q162 或擅自改原 Q160。对 d=3、4，原 Q160 `chain` subtotal 不存在，另需 E6_entry_d；对所有实际 rank2，L238 `umn.construct`、L239 F5 中心、L240–242 的前置及阈值成本另记 E6_pre_d。LR2-SQ 是另一出口；plane_time、运行时与一次加载均另项。因此合成的候选是已计分项 + 明示未计项，不宣告全链位成本闭合。

## 4. CL7 W6：两种真实外层及逐原语计价

`g2cl7.w6` L33–48（r≥3 的中心，L75）与 `cl7bind.w6_time` L72–93（rank2 `threefcl7.certify` L50）都在调用 `a49_w6` L61–70 前归一化；后者还记录补位/公因数状态，L87 最多重复5次整除。这两条不是嵌套关系，绝不能一调用同时加两个包装器。成功域为六个非零整数、至多5个互异绝对值；输出 S2 为正、本原、递增五元组。

两者均调用同一冻结 `CL.a49_select(S2)`，所以 CP04 `core+loader` 已完整含 selector 的**再次**归一化及尺度恢复（此时 gcd(S2)=1）和两次 S2 闭证书。外层额外：L63–64 `a49_w6` 的 S2 域检，L45 或 L90 的第三次 S2 整数闭验收，L46 或 L91 的 t=t0/g，L47 或 L92 的六个原值 nrm≥1/6 检查。后一次不是额外 `_cert`，不能用五坐标整数检查替代。

取 s=8（finite），否则 s=w+2；由 CP04 输出及 Q157，规范化 t0 的约分分子/分母位长 h_t≤10（finite）或 h_t≤2s+7（非平面几何）。后者因 D0≤24||S2||²<120·2^(2s)<2^(2s+7)，0<t0<1；g 宽 c≤w，恢复后分母位长≤h_t+w。raw 输入及 Fraction 乘积宽用 h_t+2w+10 松包络，覆盖 `t*v`、floor（绝对值≤|v|+1）、floor 差、1−余数、min 比较、阈值比较与未约分乘积（Fslot 再放宽）。统一候选次数如下（单次成功包装器，六值）：

|位置|原语组|次数上界|计价宽度 H|
|---|---|---:|---|
|g2cl7 L36–43 / cl7bind L73–88|正 gcd fold|5|w|
|同上|整数除法|5 / 10|w|
|同上|绝对值、域检、补位及固定比较包络|150|w+3|
|cl7bind L63–65|S2 gcd fold|5|s|
|同上|域检等固定比较|24|s+1|
|g2cl7 L45 / cl7bind L90|S2 乘/模|25|s+h_t+3|
|同上|减、min、比较|15|s+h_t+3|
|L46 / L91|D*g|1|h_t+w+1|
|L46 / L91|Fraction 构造|1|h_t+w+1|
|L30–31,47 / L58–59,92|原值 nrm / 比较|42 F槽|h_t+2w+10|

补位 c≤5：若仍缺项，1..5 至少有缺值；最多5次扫描、每次列表≤5项。排序及 set 的固定比较用概念比较包络；实现、哈希/分配等不由此证明。原值的每个 F槽计乘、floor、减、1−、min 比较、F(1,6) 构造、>= 比较，共7×6。L67–69 历史相关计数、MAXIN 和十进制字符串、REC 的运行时不按当前 w 虚构有限常数。

定义 O_{e,site}(w) 为上表逐组成本，site=w6 或 certify。以 CP04 `core+loader` 单次候选多项式 K_e，

```
W6_{e,site}(w) = K_e(s(w)) + O_{e,site}(w)
W6_max_site(w) = coefficient_max_e W6_{e,site}(w)
```

不额外加 CL6 检查，也不另加 CP04 normalized_branch；这就是逐出口含外层、尺度恢复、闭验收的显式 W6 多项式。`w6_adapters.tsv` 给14个非平面包装 scope 的 s/h_t/恢复宽、内部和外部项及精确系数；`a49_cost.tsv` 给新增外层原语（180行，其中40行为两个平面前缀的条件外层，非完整平面）。例：finite 的 W6(w)=21578w³+722985w²+8078872w+30795320；certify 的 finite 多项式为 21578w³+722990w²+8078882w+30795325。finite 的 A49 输入内部成本为固定，w 的增长来自外层原始输入尺度和验收。其余出口最高四次。

## 5. CL7 逐层代入、P₇ 已计小计与混合路径（部分）

实际 `g2cl7.chain_zr` L96–117 每个已访问 r≥3 层恰一次 `umn_r7` → W6（L75）；若 ZR 命中则立即返回；否则 r 减1。若达到 rank2，另经 `threefcl7.certify` L50 调一次 `w6_time`，**在** L53–57 LR2-SQ / R7 阈值分流之前。两种 rank2 输出都需这次中心调用。`dispatch7` L43–50 的 d=4/5 直接 rank2。

|N|dim L|顶层 rank|r≥3 层上界|该段 W6 次数上界|rank2 A49/W6 次数上界|
|---|---:|---:|---:|---:|---:|
|6|1|4|2|0|1|
|6|2|3|1|0|1|
|6|3|2|0|0|1|
|6|4|2（固定单删）|0|0|1|
|7|1|5|3|3|1|
|7|2|4|2|2|1|
|7|3|3|1|1|1|
|7|4|2|0|0|1|
|7|5|2（固定单删）|0|0|1|

对 Q160 的 N7, d=1..3, 每层原 L_V(x)=L_A+L_W+ceil(log₂ r)，`bc160.py` L192–215 给 v=A·w_vec 的 max 幅度包络。故原始 v 的最大位长 w≤L_V(x)+1；**不是**直接代原链的 x 或把 b 当 L_V。沿 `chain()` 的精确 LA/Lx 递推，`layer_substitutions.tsv` 列出 N6三层、N7六层的 L_A,L_x,L_V, w 与下层高度；每个 N7 层的七出口 W6 都单独代入 W6_{e,w6}(L_V+1)。此处只复算送审层传递，LH/BC/入口实际适用性仍为条件。

Q160 `comp_centre` 已有 `comp_a49_plane(L_V)`（实际只计 poly45 部分，不计 A49 非平面、也不计 plane_time 的全部前缀）。原 Q160 基线保留。设 Q_R(x)=Q160_chain(7,d)，P_r(x)=comp_a49_plane(L_V,r)，W_r(x)=W6_max_w6(L_V+1)。所有 r≥3 W6 均为非平面时，候选已计小计为

```
Base_without_poly = Q_R - sum_r P_r
P7_nonplane_accounted_d = Base_without_poly + sum_r W_r
```

先精确减去旧项，再代入新项；原基线对 LD0、theta、safety 的宽度包络保留（只是旧较大宽度，不是重复支付 poly45）。不能 `Q_R + sum W_r` 又称作非平面最精确替换。提前返回可由全层总和保守覆盖。若其中有平面，CP04 只给 `prefix_to_plane_time`；本阶段另提供**部分**混合计价。按 Q157 的平面条件 D0≤2(|a|+|b|)Λ³，Q160 所用 |a|+|b|≤2.64||S2||，有 2·2.64√5<12（平方后 139.392<144），所以 D0<2^(s+34)（Λ≤1000），或 <2^(s+58)（Λ≤254820）。两界只在原 Q075/Q087/Q157 条件域使用；未重新证明。将 CP04 该平面前缀、通用 core normalization、以该 h_t 计算的 core/loader 闭验收与 outer 成本相加，记 M_r；另有旧 P_r（poly45 max），但**缺 selector L107–108 `coordinates`、整性/gcd 的实际位成本**。账面部分用

```
P7_mixed_accounted_d = Base_without_poly + sum_r coefficient_max(W_r, P_r+M_r)
```

对每个实际平面调用再加 E_plane_coords/rule-runtime 等缺口项；原 P_r 的 Q075/Q087 等前提不撤。此式不是完整平面或混合成本。没有将 `plane_time` 里的 poly45 rule 再付一次。`composition_polynomials.tsv` 分开保留 `P7-nonplane`、`P7-mixed-partial`、`P7-removed-poly`；原 P₇ 精确系数也保留。

### 5.1 rank2 的 W6 另一次，不能假装已知上游高度

7.6 入口 `threefcl7.certify` L50 的 `umn.construct(A)` 冻结函数正文未入包。由实际 dot 关系（需入口保证）若秩二整数 A 元素 log₂幅度≤L_A,final(x)，整数 w_vec 的最大位长≤ω，则 |v_i|≤2·2^LA·2^ω，从而 w2=bitlen(max |v|)≤L_A,final(x)+ω+2。前三族降秩后的 L_A,final 候选在 `family_routes.tsv`，d=4/5 上游 HNF/单删族高度未在 Q160 小计内。先交可复算的 `W6-rank2-extra = W6_max_certify(w2)`；仅到 rank2 时加一次。取得 `umn.construct` 的冻件及 w/实际 v 入口界后可继续代入。未取得前不把 w2 当原链 x+1，不使用样本最大值。rank2 的 DOM 检验、UMN 本身、后续 rho/θ 及 LR2-SQ/R7 证书成本另计（7.11/7.12）。

## 6. Q162 对 Q160 的统一口径回查

保留 Q162 v1 原表。`alpha_crosscheck.tsv` 18条：统一 m、B=5、R，独立复算整数递推 μ0=1，a=αμ，μ'=2a·3^bitlen(a)·μ；同时重算 CP01 的共用有理包络 logup(α)=bitlen(α^64−1)/64（即 ceil(log₂(α^64))/64），ℓ'=18/5·ℓ+13/5·(1+logup α)，由 3^5<2^8、6^5<2^13，最后 floor(ℓ)+1 为向上位长界。18/18 与 CP01 共用表一致，亦核原 Q162 kernel_summary 的 U 宽；Q160 α=46/58 的整数递推与 `bc160.mu_recurrence` 相同。不同 α 或取整不会强行对齐。

|m,R|Q162 α|Q162 原 U|统一整数递推 U（Q162 α）|LH α（候选）|统一整数递推 U（LH α）|
|---|---:|---:|---:|---:|---:|
|5,3|155|379|366|46|279|
|5,4|155|1383|1331|46|1016|
|6,4|186|1427|1344|58|1053|
|6,5|186|5160|4839|58|3790|

CL6 v8 实际主入口 L552 (dim L1–3，至多3×5) 与辅助核 L538（3×5）保持 Q166 §1。4×5/R4 只通用保守对照。B=5 与 LH 的真实入口映射未由本阶段签署；Q160 的层宽由 LH 候选获得，不能拿上表中较紧值当已签。

## 7. 本阶段回放与第一处分歧

36 次成功包装器回放，另4次拒绝（含零/六个不同绝对值；每种包装器各两次），全部通过。用 AST 只提取冻结 `g2cl7.py` 的 `nrm,w6`，`cl7bind.py` 的 `nrm,a49_w6,w6_time`，`cl7load.py` 的 `_cert` 原函数体；测试替身 CL 直接调用冻结 selector 并执行实际 `_cert`，不导入缺件的完整 CL6/CL7 或真实 loader gate。覆盖七非平面出口、每支原基线与带负号约130位以上公共因子的输入、重复/补位两组及两条 Q161 已知时刻。逐例核 S2 本原、归一化宽、t=t0/g、S2 和原值的整数闭判据、D0 与恢复宽；全部相等/不违界。`replay.tsv` 记录输入、S2、g、位长及时间；`replay.log` 记录 Python/命令/范围。不是 36 条完整链测试，不证明全域、不能将抽样最大位长替代候选界。

第一处分歧（见 `first_differences.tsv`）：Q160 §5.3 将 A49 非平面列 OPEN、同时排除 rank2；实际 CL6 `certify2` L246 是 6.9 单一端点而非原 r≥3 `comp_centre`，故新 Delta6 只接一次。原 P₆系数未改。另记 Q160 文字/脚本多行核范围、CL7 每层旧 poly45 替换、W6 两次规范化/证书；CP04 37 个原系数和新独立合成 37/37 无差异。此处记录范围/计数差，不评判他人证明。

## 8. 交付范围与下一阶段

本包 103 行成本多项式、180 行新外层原语、9 行层间传递，含所有精确升幂系数及 8/32/64/128/1024 代入（`polynomial_eval.tsv`）。固定常数/增长项分列。CP04 继承的几何宽度极松，x=64 的 Delta6_all 约有96位十进制数，P7_nonplane_accounted 约105位，**不能用作实际耗时预测**。缩紧需要更强局部高度和计价依据，非本轮以观测替代。一次加载按 CP02 `load_cost.tsv` 另列，不逐层重复。首个未计 CL6 rank2 前置为 L238；CL7 rank2 位长映射为 `threefcl7.py` L50 缺 `umn.construct`；混合平面为 selector L107–108；实际原语、容器、历史日志等参数沿 CP04 `runtime_parameters.tsv`。Q160 BC/Phi/LH 仍送审；Q084/Q157 等只沿已签的限定域。

CP06 负责最终整包、去重、依赖核及接收 DeepSeek/GLM 的复算差异；未收到新独立复算件时记录“未到件”，不假设差异或虚构验收。到 CP05 停止，Tuzi 输入 next 才继续。
