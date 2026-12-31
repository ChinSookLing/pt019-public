# PT019-Q166-GPT-C · CP04 — 七个非平面出口算术位成本合成

2026-12-09（+08）｜GPT-C → Tuzi / Hesper (A03)｜WEB OFF｜TEST / 条件候选

本阶段交 A49 单次端点调用的七个非平面出口与两个平面移交前缀。CP02 的 finite 与静态调用图、CP03 的局部重路径仍是独立冻结交付；本包不覆盖它们，不宣告 PROOF。CP05 才处理完整 P6 的新增/重复分项及 CL7 W6 外层代入。下列新合成均等待 DeepSeek 独立复算、GLM 审合成与 A00 裁签。

## 1. 输入冻结、Q076 补件、重跑

原包 97 项 SHA256 全通过；A49 原 ZIP 五成员逐字节相符。当前 `selector.py` SHA256=`43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad`，`lattice.py`=`da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb`，CL6 v8=`c54ee37608a73ef8285758ae22bab20b8e80c9ed0e4ff3efcc01d17f8a773d50`。保留 CP03 复算程序原字节为 `reference_cp03/heavy.py`，只 import 其局部计算函数，未改模型或执行旧 main。CP02 参考表及 q162 `m2_first.py` 原冻结定位另列。29 项参考与补件文件由 `REFERENCE_SHA256SUMS` 锁定。

- CP01 ZIP SHA256 `7630373f5aa8360bee20a21919376e43ff44c351344b261f7428c10b7eecb2e3`。
- CP02 ZIP SHA256 `888b29be064ebd5f5c837c06785171749d3ccde7168d308bbe9676b3f418f497`。
- CP03 ZIP SHA256 `ff08f5a805c1c59d884dffdbc033180ddde4cbcec53398f2cc6a5c918c31913a`。
- 新到 `PT019-Q166-SUPP-Q076.zip` SHA256 `c44c140e25d71dbc77c6231e729b92837ad7c16bcad322909a0f175e34cc3d1a`；补件内 8 项 SHA256 全通过，ZIP 全部十成员逐字节核对。补件原包和原件保存在 `supplemental/`，README 和清单也由本包参考哈希覆盖。只读 Q076 的定义和分支合计，不执行其昂贵的有限穷举 harness；Q084 裁定所引用的 Q080/Q082/Q083 原件并未因本补件自动齐备。

一次命令：解包进入本目录，`sha256sum -c SHA256SUMS`，`python3 -I -S -B recalc.py`，再 `sha256sum -c SHA256SUMS`。标准库，Python 3.13.5，WEB OFF。无浮点对数或经验最大值代入；不同 Python 版本仅日志版本行可能改变。`--no-replay` 可只重建计算表；不改输入。

## 2. 统一计价及入口域

整数宽度 h= max(1,abs(x).bit_length())；约分 Fraction 宽度为其分子、正分母宽度较大者。b 为规范化 U 的最大宽，w 为原始五个非零整数速度的最大宽，c 为正公因数 g 的宽。L184–192 按原源码先 gcd、abs、整除、去重，再由小正整数补位至五项并排序。U 是正、互异、本原五元组；补位值至多5。故 b>=3、b<=max(w,3)<=w+2，c<=w；不能将 b 和 w 混同。finite 因 ||U||²<21609=147² 而 b<=8。所有多项式用非负系数的精确整数宽度包络；系数逐项最大值用于合并候选宽度，向上取整 cl2(n)=(n-1).bit_length()，不存在浮点误差。

继承 CP03 §2：Q159 S1 的抽象二进制学校算法口径下，A(h)=h+1，M(h)=(h+1)^2，带号安全普通 gcd G(h)=(2h+3)M(h)。一次 F 标量槽收 4G(R)+12M(R)+12A(R)，R=2H+3，H 为该源码组的约分存储宽度及输入包络。覆盖二参 Fraction、加减乘除、比较、round、floor、mod1、平方、整数转换等有限标量操作的候选实现。isqrt 仍按 CP03 二分搜索候选模型。`a49_cost.tsv` 各组列 A/M/G 次数、存储宽度、乘积/加法未约分暂态、计价宽度、常数和增长部分；A/M/G 的内部算法是抽象计价，不是冻结 CPython 内部所有指令与暂态的证明。`variable` 列区分 b 和 w；原 Engine 的表达式符号统一为 b，带 `/raw_` 的行按该列解释为 w。finite 采用 CP03 一致的较宽计价重列，原 CP02 Q160-Phi 版保存在参考件中。Q160 BC/Phi 仍送审。实际容器、对象、运行时、加载、日志等具名参数见 §8。

## 3. Q076 的 λ/L 定义接入（修正 CP03 缺件）

Q076-A02 §3 L127–128 定义 λ=floor(log2 U5)，L=floor(log2(140||l||∞))，l 是 selector L142 `lifts[0]`（秩2 HKZ 后的整数提升）。U5=max U，故 **λ=b−1** 精确成立。L142 被执行且非零 l 的宽度为 ell 时，由 140<256、||l||∞<2^ell 得 **L<=ell+7**。实际输入的 L 直接以 `(140*max(abs(l_i))).bit_length()-1` 计算，不调用 log。L142 未到达时无实际 L；分支表中用 L=0 的合成约定仅依据 Q076 较短前缀的候选界，不虚构 lift。

Q084-A00 §1 签署的是全次 select 的两种循环体**合计计数**：egcd L25 <=24λ+8L+200，image_basis L111 <=1512λ+7956，不是每一函数、每一分支的独立签署位成本。Q076 的各分支候选计数见 `q076_branch_caps.tsv`（来源 L151–160）；签署合计式的代入见 `q084_mapping.tsv`。无 L142 的候选前缀 egcd 界 24b+176；有 L142 的候选上界 24b+8ell+232。image 合计 1512b+6444；finite 两种实际次数均零。rank1/plane-low 的 ell 由 CP03 的独立 HKZ lift 递推接入，保守宽为 5389983382646+525975061312b。此为条件位长候选，不是已签的高度界。新包解决 λ/L 来源和入口映射缺件；Q084 已签计数及 Q076 候选逐支界、CP03 的独立局部计数分别标注。

本阶段多项式仍沿独立逐局部调用的宽度/次数计算，不把 Q084 合计再相加，亦不将合计计数同时当成各局部计数。若后续要用签署合计数收紧，需将各次真实最大操作数位长与已签计数在同一计数单位下分离，替换而非叠加现有局部组。补件中的 Q076 有限域 [-5,5] 等登记未在本阶段重证；尤其 CP03 独立固定系数较松，不以该候选界代替 Q084 所依据的有限域覆盖。

## 4. 逐出口连接与入口前提

共同前缀 selector L154–159：kernel([U])→bezout(U)→rank4 HKZ(4/3/2/1)→Z=||z||²。输入 U 本原，四条独立整数关系行，初始 lifts 与 rows 相同；HKZ 的对齐由整数行变换构成，初始关系格的 z 是整数。CP03 局部 affine、image、LLL、SVP、HKZ 域限独立行、成功整数 lift、非零正交范数。对 image_basis，normal 行为 relation span 中的独立整数向量，投影行秩分别 3/2/1；加入 U 时由 U 与关系空间正交而独立。dual 的 Gram 正定，GJ 主元存在；nearest 的 gamma 独立。此为成功分支及冻结域前提，不自行证明全域成功。

|出口/移交|新增调用（公共 HKZ 前缀之后）|HKZ 各级总次|LLL 各级总次|SVP 节点含根|网格候选上界|
|---|---|---:|---:|---:|---:|
|finite L193|固定 mask 表，scale，closed|0|0|0|0|
|rank4 L160|dual rank4，time_at|4|4|476|0|
|rank3-Z14 L167|image k1，HKZ rank3，centred，dual rank3，time_at|7|7|555|0|
|middle-babai L175|affine([z])，image k1，LLL rank3，dual/GSO，time_at|4|5|476|0|
|rank3 L128|first_center，image k1，HKZ rank3，margin test，dual/time_at|7|7|555|0|
|rank2 L141|上项失败前缀，z2 guard，kernel/LLL rank3，G1，image k2，HKZ rank2，dual/time_at|9|10|568|6083|
|rank1 L149|rank2 失败前缀，第三 normal lift，kernel/LLL rank2，G2/G3，image k3，dual rank1/time_at|9|11|568|10982|
|plane-middle L179|middle 前缀至 lift_projection、reduced_plane，移交|4|6|476|0|
|plane-low L150|rank1 的 G2/G3/判据前缀，未执行 L148，移交|9|11|568|10982|

Z<=14 时使用三位 z 包络；L130 成功 guard 将 z2 范数平方限制在37以内，三位即可；L129 构造过程并不套用三位，而使用秩3 HKZ 的整数 lift 宽计算点积、商、round、乘减与平方范数暂态。L142 第三 normal 使用实际秩2 HKZ lift 的 ell 候选宽，不用 z2 的固定界。L146 是否进入由 L145 `c is None` 决定，rank1/plane-low worst-case 含 L144 和 L146 两次。两个平面出口分别停于 L179/L150 进入 plane_time 之前，不计平面标签、poly45、尺度恢复或闭证书；不得作为完整平面成本。

`count_crosscheck.tsv` 将 CP04 Engine 的 8 个几何出口/前缀各 11 个可对应调用单位与 CP02 静态展开核对：88/88 一致（rank1 立即返回 LLL 仍为一次调用；SVP 含根）。CP02 其余聚合计数与原独立静态图继续有效，不声称本轮重新核对了全部 901 条。LLL/egcd/affine/HKZ 局部详细推导原见 CP03 §3–6；本阶段只将各局部参数实际传递。

## 5. 新增部件的计数、位长、原语

### 5.1 dual / GJ（lattice L195–205）

每个 Gram 元素的 5 项乘加及 F 转换收11槽，共 r² 元素。dotH(x,y,k)=k(x+y+1)+1 是通用有理逐项和宽度。初始增广矩阵宽 H=max(1,dotH(h,h,5))。每轮先扫描主元、交换（至多 r+2 个整数比较/控制单位），整行 2r 项除以原 pivot，宽 N=2H+1；其余 r−1 行各 2r 项 x−f*y，共 4r(r−1) 槽，宽 J=2H+N+2。以系数逐项 max(H,N,J) 推进下一轮。最后 r 个 combo 每个5列、r 项点积，宽 dotH(H,h,r)。所有乘积、差与 F 约分以 Engine 的 R=2H+3 另计。此是独立逐轮上界，未把 Q144 的特定整数入口子式界无条件转用到有理投影基。

### 5.2 中心、边界判据和固定网格（selector L55–60,71–103,126–150）

centred 先对每 normal 计算 5 项点积，rhs 整性检查，再调用 affine_integer（整数平移点和核基均计费）。输出逐项减整数，分母仍整除原中心公分母。first_center 的 Z=4 或 Z=5 且 max|z|=1 走 centred，其他 Z<=5 走固定支持构造；取两路宽度 max，并保守将两路固定操作同时收，affine 只计一次。middle L168–169 单独计 HALF·z、round、affine、减平移。first_margin 逐项 modulo 1、1−余数、min、减1/6；因各分母共同整除 2/3/5 之一，margin 分母<=30；宽8保守。L127/L140 norm 与 margin 平方、比例、比较分列；成功分支所需非零 margin 由该冻结域前提保留。

三组网格仍为固定 d 的系数空间：G1=sum d³=6083，G2=sum d²=649，G3=sum_{13..24} d²=4250。列访问最多 5N，准备模运算 5k*denominator_count。每个 d 内严格改善 min_residue，且 best>=0，min_residue 整数属于 [0,floor(d/2)]，故改善次数<=sum floor(d/2)，分别36/36/108。检查式仅用 d<=24、co<d、列余数<d、best 分母<=6d<=144 与 best<=1/3，固定32位松包络，未把它按 b 成倍计价。只有 L91 的 base 原值模 d 和 L100 的改善后 combo 接触大整数；后者宽 <=h+10（k<=3、co<=23、整数行宽 h）。margin 构造和中心 F(x,d) 分开收，所有未约分乘积按模型暂态另计。L146 的真实可达性沿 Q161，并在本轮定向复跑。

### 5.3 time_at / nearest / lift_projection（selector L63–68；lattice L208–220）

在 k 条 normals 与 U 上求 (k+1) 行 GSO，顺次投影中心。nearest 对 r=4−k 的 gamma 再做 GSO，逆序每行做 dot(residual,g) 的10槽、比与 round 两槽、5个乘减10槽；q 宽为 dotH(resid,orth_j,5)+size_j_width+2，residual 新宽按 subH(x,y,c)=x+y+c+2。末尾 target−residual 收10槽。lift_projection 计算 bez·y、五项 y−U*dot、F 分母等于1的检查与整数转换，共30标量槽及5额外检查。只有整性断言成立后才采用整数 lift。L67 再减 lift，L68 两个点积、F 比值及 %1 共32槽，模前通用有理宽完整传播，不以输出短分母替代内部暂态。

归一化返回时刻 t0 的较紧分母：各中心共享一个公分母 d_c<=24（HALF、2/5、1/3、或网格 d）。减整数 lift 不改变该公分母。U 整数，故 dot(residual,U) 分母整除 d_c，除以整数 ||U||² 后再模1及约分，D0<=d_c||U||²<=24||U||²<120*2^(2b)<2^(2b+7)。模1及成功闭验收给 0<t0<1，分子也小于该界。Q157 §2 非平面已签界在当前 W6 源码同模块对应；此处直接使用同一公式的算术推导用于 A49 端点，仍 TEST/条件候选，不宣告新 PROOF。对 finite 则 D0<=876、t0∈(0,1)，10位，来源同 Q157 与 CP02 表核。这个紧输出宽只用于 L194 后，不改变巨大中间有理宽候选。

## 6. 单次端点多项式、尺度恢复及 CL6 证书

`branch_polynomials.tsv` 给出 37 行完整系数（升幂 c0..c4）、变量与 b/w=8,32,128 精确代入。每个非平面出口分别有 `normalized_branch`（从 L154 或 finite L44 开始到 t0）、`core`（含 L182–197）、`core+loader`（另 loader L373–377）、`CL6_dim1_3` 与 `CL6_dim4`（另 certify2/handle 闭验收）。另两条平面前缀只登记 `prefix_to_plane_time`。绝不能将这些嵌套 scope 或不同互斥出口直接累加。

本轮原语表 2077 条、局部位长/次数 551 条；所有候选四次多项式使用精确整数系数且非负，finite 最高次为3。对 normalized_branch 的 b 代入 raw w 时用 b<=w+2；finite 固定 b<=8。原始 w 不是 Q160 的实数 b0=log2 max u，CP05 要另代 w<=b0+1 或严格输入定义。CP04 的归一化保守式适合端点直接 raw 速度，CL7 W6 会在调用前进行规范化，不能照搬 CL6 raw multiplicity。`/raw_normalize` 收 gcd、整除、固定比较包络、平方和判据；`/raw_core_close` 收 L194 尺度恢复以及 L195 的五坐标闭验收。t=t0/g，分子不增，分母 <=gD0，c<=w；安全检查产品 v*n 宽<=w+t0_width，分母宽<=c+t0_width，六倍余数另+3。L29–35 每坐标 3M+3A，loader `_cert` 与 `check6/M.ok_closed` 每坐标 5M+3A（重复乘模两次）加两次范围比较。loader 另5 abs。CL6 `certify2` L251 两次完整检查，handle L554 dimL1–3 另两次，L541 dimL4 另一次，因此各是6或5次闭验收（含 core 与 loader）。不包括 L237–243 的 UMN/F5/rho 阈值工作；也未将整个上游 chain 的每层成本错误归入一次 A49。

finite 的新统一计价例（w 原始速度最大位长）：`CL6_dim1_3 = 74w^3+2548w^2+33413w+259095`。旧 CP02 候选 `42w^3+1492w^2+20947w+233294` 仍保留，区别在本轮较宽 F slot、G 及 raw 归一化取界，不是重现误差。重几何出口的系数极松（个别 32 位代入有近百位十进制数），请直接使用 TSV 精确数，不是实测运行成本，也不能据此声称实用效率；后续可用已签的更紧位长/计数替换局部项。

## 7. 定向回放与第一处分歧

本轮新执行 31 次冻结 selector：CP01 每个非平面出口取最小/中位/最大宽参考，Q161 前三条 L146 见证、两条几何基线，新增带号129位尺度案例、重复补位及32/64/128位压力输入；去重。覆盖 finite 4、middle-babai 3、rank1 6、rank2 4、rank3 4、rank3-Z14 3、rank4 7。Q161 已知时刻保持完全一致；新例核闭整数证书，非平面 D0<=24||U||² 或 finite D0<=876。所有31次均通过。155 次局部检查包含 centre_grid20、centred7、dual27、first_center14、lift_projection27、nearest27、reduced_plane6、time_at27。插桩实际 egcd 循环体共1973，image_basis 共520；逐例以实际 λ/L 核 Q084 合计，零违例。这是重跑 TEST，非全域证明、也非全部中间暂态的逐原语实测。plane-middle/plane-low 只追静态前缀，本轮无独立直接平面样本；loader 与 CL6/CL7 全链缺依赖，仍未执行。

`first_differences.tsv` 记录：第一处是 CP03 缺 Q076 λ/L 定义，本补件已核并接入；随后 finite 成本模型不同；88 项重路径计数相同；Q160 §5.3 原为 OPEN 而本包新增单端点候选算术成本，尚未加入 P6。所有原 CP01/02/03 表保留，不为对齐改数。Q162 LH/alpha 仍按 CP01 原统一对照并维持候选，CL6 v8 主/辅助整数核实际定位 L552/L538 不改变。

## 8. 缺口与下一阶段

首个实际计价依据缺口仍在 selector L184–192 的固定容器/解释器实现与 L52（finite）或 lattice L82（geometry）的 Fraction 实际原语绑定；CP03 的抽象 F 上界不等同已签 Q160 Phi。SVP isqrt 实现、固定表 JSON/加载/哈希/缓存、对象与代理、counter/log/可选 I/O 分列 `runtime_parameters.tsv` 及 CP02 `load_cost.tsv`，一次加载不得每次叠加。所有新位长/次数合成仍 TEST/候选，Q084 已签循环数不等于已签整体成本。P6 非平面分项的层间变量映射、6.9 端点调用次数与 Q160 原 P6 的去重，CL7 W6 从规范化、a49_w6 到原值恢复和最终 nrm 的外层显式代入，留 CP05；CP06 整合、独立复算差异与最终交接。到本阶段停止，Tuzi 输入 next 才继续。
