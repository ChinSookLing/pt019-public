# PT019-Q166-GPT-C · CP03 — HKZ / LLL / SVP 重路径

2026-12-09 (+08) | GPT-C → Tuzi / Hesper (A03) | WEB OFF | TEST / 条件候选

本阶段只交局部重路径，不宣告 PROOF，不做他人证明的逻辑审稿，不覆盖 CP01/CP02。CP02 已交 finite 完整算术分支与静态调用图；本包给出独立的局部算术次数、整数与 Fraction 位长传播、秩4几何公共前缀的连接式。七出口合成、time_at/dual/nearest 与完整 P6、CL7 W6 代入留 CP04/CP05。A00 裁签尚未进行。

## 1. 冻结版本、文件及复现

原始 97 项 INPUT_SHA256SUMS 全部通过，另核 A49 原 ZIP 的 5 个成员逐字节一致。lattice.py 完整 SHA256 = `da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb`；selector.py = `43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad`。本包 reference_cp02 含 CP02 计数表、CP01 原 replay 及复算脚本副本，仅作参照，非重跑旧脚本。参考件另核 6 项哈希。

- CP01 ZIP SHA256: `7630373f5aa8360bee20a21919376e43ff44c351344b261f7428c10b7eecb2e3`。
- CP02 ZIP SHA256: `888b29be064ebd5f5c837c06785171749d3ccde7168d308bbe9676b3f418f497`。
- `a49_cost.tsv`: 408 行算术成本项；逐项给定位、调用次数、操作数宽度、原始暂态、A/M/G 展开、成本及常数/增长部分。
- `heavy_bounds.tsv`: 125 行局部次数/位长，`height_summary.tsv`、`heavy_polynomials.tsv` 为可重用局部包络（b 的意义见每个域）。`svp_constants.tsv` 固定节点与系数界，`first_differences.tsv` 口径对照；`local_replay.tsv` 与 `replay.tsv` 是本轮新回放。
- 解包后进入目录执行 `sha256sum -c SHA256SUMS`，再 `python3 -I -S -B recalc.py`，再核 `sha256sum -c SHA256SUMS`。Python 3.13.5；其它版本的日志版本行可能不同。`--no-replay` 只重建计算表。冻结输入只读，运行不联网，仅标准库。参考件与输出不互相覆盖。

## 2. 统一的位长和抽象成本

h(x) 取整数绝对值 bit_length 与 1 的最大值；有理数取约分分子、正分母两者的最大位长。所有递推的宽度变量至少为1。b 在 local_* 表是局部输入的统一位长（行和整数提升同时不超过 b）；rank4_geometry_prefix 的 b 专指 L193 之后规范化速度 U 的最大位长。原始速度位长 w、公因数位长 c 与 b 不混用（CP02）。

所有上界多项式的系数非负。向上取界只用整数：ceil(log2 n)=(n-1).bit_length()，n 为正整数；不同仿射界取系数逐项最大值（对 b>=0 不小于逐点最大）。对两个有理存储值宽度 x,y，乘、除的约分结果不超过 x+y 位（非零除数），加减不超过 x+y+1 位；比较按交叉乘积计。dotH(x,y,k)=k(x+y+1)+1 是 k 项逐项乘加、整数 0 起始的通用宽度；subH(x,y,c)=x+y+c+2 约束 x-c*y。GSO、projection、combo 的每一步先按这两式传播，不用浮点，也不把数值范数直接当成有理数分母界。

Q159 S1 签学校算法计价口径；取 Q160 §2.1 的候选归一化 A(h)=h+1，M(h)=(h+1)^2；对有符号 Euclid 用 G(h)=(2h+3)M(h)。这里 F 表示源码的一次有理标量运算，不是 Python 指令。为兼容加减乘除、比较、二参 Fraction 构造、floor、round、模1、平方及整数转换，采用比 Q160 Phi 更宽的候选抽象算法：每槽至多 4G(R)+12M(R)+12A(R)，R=2H+3，H 已包括各组中计算出的宽度。普通构造/加减可用交叉乘积、一次 gcd、两次约分除法；乘除使用两次乘积及同样约分；比较用两次乘及一次比较；floor/round 可用 divmod、两倍余数比较、奇偶和进位；模1由分子余数与分母构造；平方按一乘。这是可独立实现的抽象算术上界，故宽于 Q160 Phi；不是冻结 CPython 实际原语数的证明。G 的带号开头多留两轮。对 isqrt 另列抽象二分算法：宽 H 的非负输入，在 [0,2^H] 搜索最多 H+2 步，每步收 2M+8A，作用宽 R=2H+3（含候选平方）。整数 A/M/G 与原始暂态分别计；整数乘积宽度至多 2H+1。对象构造、容器操作、解释器调度、具体 C 实现的内部位成本等未纳入，沿 CP02 runtime 参数。第一条实现计价缺口仍是 Q160 BC/Phi 送审及运行时绑定；本包不宣告已闭合。

## 3. 带号 Euclid、affine_integer 与 image_basis

### 3.1 Euclid（lattice:22–38）

对一对最大绝对值位长 h 的整数，带号 floor-divmod 后非零余数绝对值小于除数。至多首步处理符号，然后两步至少折半，故 T(h)=2h+3 为循环体数上界，包含零输入/最后余数归零。一次 divmod 松收两次除法，每轮还有两个乘和两个减。系数更新 p,q,r,s 不得套用余数位长：每轮最大绝对值至多乘 (1+|q_i|)。因 |q_i|+1 <=3 max(1,|a_i|/|b_i|)，非零除数绝对值单调下降（首步 a<b 时比值取1），各比值连乘至多 2^h，故系数连乘 <=2^(h+2T)；3<4。包括乘减原始暂态用 E(h)=8h+20，留出 q_i 本身 h+1 位、符号及末次系数余量。每调用收 (4T+3)M(E)+(4T+4)A(E)。bezout 的 k 次 egcd 输入仍在 h 位，因中间 gcd 不增；前缀系数最多 k 次乘，宽 kE+1，另收 k(k-1)/2 次乘和 2k 次控制/符号比较。所有这些是新独立候选，未引用未经入口映射的 Q084 数值。

### 3.2 affine_integer（lattice:41–69）

域：n<=5，r 个线性无关整数等式、求解成功；核的 rhs=0，点始终为零。入第 j 行前活动列 k=n-j（从 j=0 开始）；若要推广至依赖行或异常路径，须改用每行 k=n 的保守界或另立域。令 B 为 base 宽、P 为 point 宽、h 为行宽、v 为 RHS 宽，初始 B=P=1：

```
W=h+B+ceil(log2 n)+2
want=max(v,h+P+ceil(log2 n)+2)+1
co=k E(W)+1; step=co+B+ceil(log2 k)+2; q=want+1
B'=B+(k-1)(E(W)+2)
P'=max(P,step+q)+2  # homogeneous 时精确回置 1
```

W 约束 row·base 以及每次消元中权重 gcd；后续 k-1 次 egcd 的两个参数不超过原权重界。每次二列组合增宽不超过 E(W)+2（含负商和双项和）。逐行 k 次前缀 egcd、k-1 次成对 egcd 分计。除去内部 egcd，保守乘除数 2kn+2n+2+(k-1)(4n+3)，加减比较数 2kn+2n+10+4k+(k-1)(4n+4)，覆盖 L46–68 的点积、want、余数、商、step、point、两列组合、固定扫描控制。每组宽度见 TSV；不将有符号 Euclid 更新的系数或未约分暂态当成 W。L154 的 kernel([U]) 实际只需一行，输出基统一位长 281+32b，非紧界；point 宽度 1。

### 3.3 image_basis（lattice:95–115）

域：四条独立整数关系行、k=1/2/3 条独立且位于关系行空间的整数 normals，输出秩 r-k；一般表以 r=4,a=5。先求 normals GSO、r 个投影。设投影有理宽 J，则固定公分母 factor=lcm(all denom) 的宽不超过 r*a*J+1；清分母后整数 pts 宽 J+factor+2。lcm 每个分母收 gcd 及两乘除，原始整数 lifts 独立传播。每个 pivot pair 的两个当前主元在 H 位整数内，按上节 T(H) 计 Euclid；作用于其他坐标及 lifts 的二行变换矩阵系数总增宽至多 C=H+2T(H)+3（同样的商乘积界），故 pts' 宽 H+C+1，lifts' 宽 L+C+1；每轮 2a+1 次乘/除，2a+4 次加减比较。r-k 个成功主元时 pair 数不超过 sum_{j=0}^{r-k-1}(r-j-1)，分别6/5/3；若发生 rank loss 则须调整入口。最后 F(x,factor) 重建，约分只减小，输出宽 max(H,factor)。固定的 pivot scan 另收 4ra 次比较。Q084 的 `24lambda+8L+200` 和 `1512lambda+7956` 是有签署范围的合计循环上界；但 Q076 的 lambda,L 定义不在包中，故没有把它们直接当 b。本候选不用这两条签界数值，待 Hesper 补映射后可收紧。

## 4. 精确 LLL：分离循环与存储/暂态（lattice:118–137）

适用域：独立有理行 r<=4、ambient a<=5，整数 lifts，delta=3/4；允许逐级正交投影所得有理行。r=1 直接返回，无 GSO、无循环。Q070/Q159/Q144 签相关势函数及整数域结论；以下是对本冻结源码的新候选连接式。令局部行宽 h、整数 lift 宽 l。数学上取所有分母乘积 D0 清分母（不新增实际源码运算），设 D=ra h+1、H=D+h+1，则 D0 宽不超过 D，缩放后每坐标宽不超过 H。X=2H+ceil(log2 a)+1 约束初始行平方范数的二进指数。设整数缩放 Gram 前缀行列式 d_i，i=1..r（d_0=1）。由 Hadamard 初值 d_i<=2^(iX)，势函数 Phi0=prod d_i<=2^P，其中 P=r(r+1)X/2；包含不变的 full determinant 只是更保守。每次精确 size-reduction 不变，每次严格 Lovasz swap 乘小于 3/4；所有 d_i 为正整数，故整个运行 d_i<=2^P。由于 (4/3)^3=64/27>2，交换次数 S<=3P，无浮点对数。while 体 I<=2S+r-1（成功前进 r-1 次加回退数，k=1 交换不后退只会更少）；非零约化 <=(r-1)I；GSO <=1+rI。各次调用局部参数由递归入口传播，不以原 b 直接代替。

独立位长传播：缩放后的 GS 平方范数 s_i=d_i/d_{i-1} 落在 [2^-P,2^P]。完成一次从大 j 到小 j 的 size-reduction 后，该行的全部先前 GS 系数绝对值 <=1/2，所以平方范数 <=r*2^P；交换只重排两行。因此在外层每轮起点、退出时的行范数宽用 J=P+ceil(log2 r)+3。轮内约化当前行 v，|round(mu)| <= ||v||/||b_j*||+1 <=2^(vwidth+P+2)，其它行范数仍在 J 包络；一次更新增宽至多 P+J+3。故轮内缩放行宽 V=J+(r-1)(P+J+3)，系数宽 C=V+P+3。原有理行存储宽 max(V,D)，完成输出 max(J,D)，并非把缩放值界直接当有理分母界。

提升行的独立控制：选初始缩放矩阵的一个非零 r×r 整数列子式，行变换矩阵每个系数为相应 Cramer 子式比，分母绝对值>=1，分子绝对值 <=r!·2^(V+(r-1)H)。故 T=V+(r-1)H+bit_length(r!)+2，提升行宽 L=T+l+ceil(log2 r)+2；在退出时将 V 替换 J。L128 的整数 lift 乘减原始操作数另用 L+C+2。这个控制不把循环中系数乘积直接连乘 I 次，因而仍是 b 的一次界。精确 GSO 内部逐步使用 dotH、subH；每个前驱 4a+1 个有理槽，每个平方范数 2a 槽，(1+rI) 次 GSO 全计。L125–130 另计 round、行更新及 Lovasz 运算 `(r-1)I(2a+1)+5I` 槽。

例：local LLL r=4,a=5,h=l=b 时，S<=240+1260b，I<=483+2520b，GSO<=1933+10080b，退出行宽 85+420b，退出 lift 宽 102+484b；轮内行宽 589+2940b、lift 宽 606+3004b。各级的更大连接数见 heavy_bounds.tsv。Q144 已签整数域结论未直接移植未核的分母常数，本段是独立向上包络。

## 5. SVP 固定树与系数（lattice:140–166）

LLL 返回后的精确 Lovasz 与 size reduction 给 s_i >= (3/4-1/4)s_{i-1}=s_{i-1}/2，故 s_0/s_i <=2^i（0 起始）。初始 bound=s_0，之后只缩小，spent 非负。每层整数区间半径 <=sqrt(2^i)，分支宽上界 w_i=floor(2sqrt(2^i))+1=isqrt(4*2^i)+1。树根及每层乘积累加如下：

| rank | 子节点宽 i 递增 | 根及逐层节点 | 合计 | 系数绝对值界 i 递增 |
|---|---|---|---:|---|
| 2 | 3,3 | 1,3,9 | 13 | 2,2 |
| 3 | 3,3,5 | 1,5,15,45 | 66 | 4,3,2 |
| 4 | 3,3,5,6 | 1,6,30,90,270 | 397 | 8,6,4,3 |

Q070 登记 12/65/396；本表独立含根保守计数（去根数相同），不更改签署口径。由 center=-sum(mu[j][i]*c[j])、|mu|<=1/2，向上递推 C_i=ceil(sum_{j>i} C_j/2)+ceil(sqrt(2^i))，其中 ceil sqrt 由 isqrt 及平方比较实现，包含初始 e1，得上表系数界。r=4 的每一系数均至多4位，独立于 b。这是相较 CP01 的重要收紧。

为避免 bound 在每次改善时被机械地重新乘大，使用不变量：bound 始终是某个上述固定系数向量的平方范数（或初始行平方范数）。其存储宽由 combo 点积再平方范数约束。center 由 GSO 宽和小系数界传播，spent 是至多 r 个 size_i*(c_i-center_i)^2 项和；radius=(bound-spent)/size_i，sqrtarg 再乘 center.denominator^2 并 floor，low/high 按整数分子、spread 与分母计算。这些公式在 svp() 中逐项实现，逐节点收 2r+24 个有理槽、一次 isqrt、另 16A+6M 整数端点操作，包含边上 spent 更新、叶测试、早停的保守超计。不是以测得的最大节点数替代解析界。

## 6. HKZ 递归、补全和连接

lattice:169–188：每一级先 lll（含 rank1 的早返）；rank>=2 则 SVP、bezout(c)、kernel([w],r)（单行齐次整数核）、r 个有理 combo + r 个整数 lift combo、r-1 个投影；递归秩 r-1，以 identity(r-1) 为提升输入；返回后 r-1 次组合与一次每行的正交对齐。Q070 的参考补全16个操作单位不等于现行 kernel/bezout 的计数，本包按实际整数操作追。投影后的有理宽 J、递归返回的整数变换宽 RC、外层 lift 宽 Y 均分别传递；L183/184 combo 的项数 r-1；L185 两个点积、比与 round；L186/187 有理减乘与整数 lift 减乘分列。递归后对齐输出宽覆盖初始首行与对齐后各行。核心算法不因多层递归重复计算同一表项。

因此 rank4 geometry 公共前缀 selector:154–159（kernel→bezout→4/3/2/1 级 HKZ→Z 判定）显式计 4 次 HKZ、4 次 LLL、3 次 SVP、3 次补全，SVP 含根合计 476。`heavy_polynomials.tsv` 的 rank4_geometry_prefix 为本阶段连接式：五个精确非负整数系数按升幂给出，最高次为4，亦给 b=8/16/32/64 的精确代入值。不是完整 rank4 出口，L160 的 dual、time_at、尺度恢复和闭验收未计。各 local_* 多项式同为局部调用，不与包含它们的连接式再相加。候选常数故意极松（例如 rank4 前缀 HKZ 退出行宽 76073381818169906+8291541030528000b）；不得把这些数解释为实际运行最大位长或用来声称实际效率。收紧方向是清分母共用、Gram 子式精确分母及固定补全向量界，当前优先交可检查的有限递推。

## 7. 实算回放与第一处差异

执行冻结 selector 17 次：CP01 每个几何非平面出口的最小/最大位长各取一例、Q161 两条已知基线，另用固定 SHA256 seed 构造 32/64/128 位三例（无先验时刻或出口，独立核闭证书）。六个几何非平面出口均覆盖（rank4 五次、rank3-Z14 两次、middle-babai 两次、rank3 三次、rank2 三次、rank1 两次）。旧参考时刻/分支全部相同，新压力例均 rank4 且闭证书通过。局部函数检查 2376 条：LLL117、HKZ108、SVP76、GSO1125、affine107、egcd824、image19。对 LLL 记录轮数、swap、非零 reduction、GSO 次数、轮内 row/lift 实际位长；对 SVP 核含根节点数及输出系数；对其余相关函数核返回宽度及可见循环计数。全部通过，但回放不覆盖每一种未约分中间整数；不等于全域证明。未重跑真实 loader/CL6/CL7（冻结树依赖缺件），未回放平面分支，本阶段仅重路径非平面域。CP02 finite 不重复计为新回放。

第一处统一局部输入 b 后的数值差异：CP01 `recalc.py affine` W=2max(b,2)+5；CP03 L46 入首行的 W=b+1+ceil(log2 5)+2，b=8 时 21 vs14；两者皆是向上包络，CP03 分离初始 identity 宽1 与行宽，实际首行 weights=U。后续 LLL 势函数（CP03 包含不变 full determinant）和 SVP 系数界（CP01 G+10，CP03 rank4 固定4位）不再同口径，原表保留。Q070 根节点口径一致。Q084 的 lambda/L 映射仍缺 Q076 定义；不声称与其合计常数直接可比。见 first_differences.tsv。Q162 与 Q160 的 LH/alpha 对照沿 CP01/CP02；CP03 未重新签署 LH 或修改前一任务表。

## 8. 本阶段的边界与接力

CP03 的算术上界均为 TEST/条件候选，待独立复算与 A00 裁定。实际 Python 实现、固定容器/内存等运行时成本仍为参数；Q084 lambda,L 需补 Q076 入口定义才能代入已签合计界。所有独立行/正交投影/整数提升入口条件必须在 CP04 的各出口连接逐项传递。CP04 下一步只做七出口算术合成与两个平面前缀交接（含 dual/nearest/time_at、grid、closed 检验），CP05 再做 P6 非平面分项、CL7 W6 外层及与 Q160 已计部分的去重；CP06 最后整合、差异复核。Tuzi 输入 next 才启动下一阶段。
