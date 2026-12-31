# PT019-Q199 · GPT-C S2C / Q205 非作者交叉核对（本席 A 类属作者自检）

**状态：TEST／条件候选；不宣告 PROOF；WEB OFF。** 本轮只处理 `threefcl7.py` 的55站和 `d4cl7.py` 的41站。DeepSeek Q205 的 cl7bind 31站留用 S2B 既有结果，本轮不重做；Qwen 的 g2cl7 77站不审，留下一次到件。Q207 不在本轮，也未替 Opus 执行或发送。

## 1. 冻结入口与回放口径

- Q199 S2B 原 ZIP SHA `95c17aa53279bf10f20faf6093278b00ed7d61a2d7789e98b7a4409125d17c8d`。嵌套 S2A、S1、Q166 CP05 与 Q190 CP2 原清单逐项通过。Q190 CP2 ZIP `c284c6e8337912f0d3a3b0ca8a84160d36a1d0853364cdf5af5f940527a3818a`。
- Q201-A00 全文收件 SHA `8245932143d234260120aec0b0b95293f3bf339ac68c133892449b1a98f5319d`；Q205-A05 草稿收件 SHA `682f732369ab4c04b24912d500faff5ff081f666ce8fca7f73beac87c4110c80`。两者到件未附私库原始校验清单；不宣称独立源件认证。
- seven CL7 源件逐字节等于 S1 的对应副本。按稳定 `site_id` 对 Q190 CP2 g6_sites/counts 和 Q194 的 ordinal，不以原 TSV 行号代替站号。A96 的源码跨度、版本及汇总实测次数 96/96 相符；DeepSeek 草稿逐站集合 96/96 一致。嵌套清单及两补件收件核对共297条，详 `result/input_verification.tsv`。Q173 的表使用 S1 冻结的原表字节，不宣称再次核验全部私库树。
- 断言启用、实际合法入口、成功 dispatch 为静态次数上界的适用范围；失败的异常路径、日志及 Python 实际运行时单列。一次加载独立，不乘每次 dispatch。只用 Python 标准库，无网络、无安装包、无冻结件修改。

## 2. 逐站归属及第一处分歧

`audit_96.tsv` 每站给源码、调用域、次数、原语、操作数位长、最简存储及未约分暂态、旧槽及条件。DeepSeek 最终自纠后的行表是 threefcl7：50 OLD / 4 EDGE / 1 DIAG，d4cl7：35 OLD / 5 EDGE / 1 LITERAL。初始自述的21/6/3/11/3/11不是最终表，不拿它合成。复核分类如下（站数不是原语数）：

| 文件 | 旧算术槽条件覆盖 | 预留条件分配 | 一次加载算术 | 调用边界 | 常量模型 | 合计 |
|---|---:|---:|---:|---:|---:|---:|
| threefcl7 | 33 | 11 | 7 | 4 | 0 | 55 |
| d4cl7 | 36 | 0 | 0 | 4 | 1 | 41 |
| 合计 | 69 | 11 | 7 | 8 | 1 | 96 |

第一处按 ordinal 顺序为103（d4cl7 L22）：草稿只写 x-floor(x) 的 Fraction 输入宽同槽；需独立指出最简小数部分的分母仍可很大、floor 是精确整数除法，不能把小数绝对值≤1当作1位整数存储。104、105、106与之联动。`draft_differences.tsv` 共76条修订或口径补充，不等于76处数学错误；逐站审计为条件归属。其余20站按表中的原归属接受。保留草稿原字节。

主要实质差异：

1. 107、109、463、464：R7 witness 可从 dim1–3 的 C3 下降后调用，也可从 dim4/5 调用；464 对 LR2 与 table 两个成功端点均执行。`g2cl7.py:117-118`、`dispatch7.py:46,50,55-57` 为入口及外层。设 T 表示到达 certify，R 表示 table、J 表示 LR2，则 T≤1，成功端点 T=R+J；早期 ZR 命中 T=0。单次 table 为 R7 内部、witness、certify、dispatch 各1次闭验收，dim1–3 再加 g2cl7 的1次，共5/4次；LR2 仅 certify、dispatch 及可选 g2cl7，共3/2次。最后 minsafe/eq 另列，所有入口不得重复收费。Q194 S3 旧表210个原语行逐值核对，30组（含 dim4/5 g2 的0次行）不重收。
2. 104、119、146：CPython 3.13.5 本地 `Fraction.__floor__` 返回 numerator // denominator，`__ceil__` 返回 -(-numerator // denominator)，因此是整数除法及符号操作；不是浮点角序。floor/ceil 的真实 C 算法成本仍条件，UMN 的 atan2 GAP 与之无关。
3. 414–424：15对是 L39–40 行列式试探上界。L42 在 `if D` 后构造两个 Fraction 随即 break，所以四个分子乘、两个减、两个构造最多各1次执行（按对应 AST 站）。分子≤w+a+1位、分母≤2a+1位，Cramer 坐标 pre-threshold 使用 k_pre≤w+a+1；不提前使用 table 的26位界。429 列表等式是一次 AST 比较，内部至多6元素比较；L44 的 Ax 复验和 L45 的 DOM 复验分配不同槽。
4. 440、402、136：max/ sum 仅计自身的比较/加法；子表达式另有站，避免重复。136 仅外层模，137乘、139模逆、140内层模；139 保留旧 INV 抽象模型，不把模逆计成一个普通乘。129/132 是 sgn 边界，110–112 内部另计。141 是 -1 常量（本地字节码 LOAD_CONST），不是 -k 动态取负。
5. 444–456：rho/guard 的 27/26 位限 dim4/5，前三族保留原参数。456 `F(1,7)` 位于六行生成器内部，成功 certify 构造六次，不是一次。Fraction 小数部分、两项相加及右侧减阈值必须分别跟踪分子/分母；见下节。
6. 392–398：七个模块常量算术站只加载一次，398 在断言启用时真实比较，不是可随意删除的诊断。抽象小额成本候选165（3M(5,5)+M(3,5)+3A(10)），独立一次加载子账，不宣称全加载模型已经关闭或与原加载费净额对账完成。

## 3. 宽度、次数与旧槽逐系数覆盖

约定 b 是原 Q173 的 log2(max u) 上包络变量，w=b+1。a 是矩阵元素最大绝对值的 bit_length 上界；所有 Fraction 宽度指最简分子绝对值及正分母的最大位长，不是数值绝对值或小数位数。M(h,k)=(h+1)(k+1)、A(h)=h+1、G(h)=(2h+1)(h+1)^2、Phi(h)=32h^3+116h^2+148h+64。整数除法/模按同一抽象乘除价格，构造与二元 Fraction 运算沿 Q173/Q167 条件模型；若两个实参宽度≤B，通用先交叉相乘的加减原始乘积≤2B位、和差≤2B+1位；乘除原始分子/分母同理，约分不增宽。GCD 内部及运行时不据此签 C 实现。没有使用 Q201 的实现专用紧 TR 覆盖这些不同函数。

### 3.1 K1 与 R12 坐标（仅 dim5）

冻结 `threefcl7.py:32–33`：6次 gcd 折叠，6整除、6平方、6求和加法（包括初始0）、1次阈值比较；K1NORM=954，954^5 为50位，固定幂用4次抽象乘法保守覆盖。以 w=b+1 计，K1 候选为 `6G(w)+12M(w,w)+6A(2w+3)+4M(50,50)+A(2w+53)`。原 Q173 row185 的独立池 `12G(w)+100M(2w+100,2w+100)+200A(2w+100)` 在预留 S2A 的24控制费用后仍逐系数非负；三份 domcost 已独立分配，不再当余量。

Q192/Q193 dim4/5 HNF 最终高度 a≤20；Cramer 的两项整数乘各宽≤a+w，减法≤a+w+1，除以非零整数 D 后整数坐标≤a+w+1。L40 30乘、15减、15 truth-test，L42 4乘、2减、2构造，L43 两个分母比较、两个整数读出，L44 12乘、6加、至多6比较。Q173 row183 的通用 solve+dot 槽逐系数覆盖本组；站410的额外 rank(four)、key_L、L45的 DOM 检查不占本组。生成器与 list/tuple 运行时仍 OPEN。

### 3.2 秩二共享中心（dim1–5）

用原 Q173 旧高度作原槽覆盖，不以 Q193 的 R7 阈下参数替换前置 W6：D0 表示 W6 恢复后 t 的位宽上界（本表 D0_bits=2V+65，不是分母数值），W≤a+1，T0=D0+W+1，V0=a+T0，Q0=2V0+1。乘积的最简分子/分母≤V0；两项相加≤Q0；nrm 的精确 floor、减、1-x、min 仍用 Q0+1 的操作数，proper Fraction 存储≤Q0。减 F(1,7) 后≤Q0+4。L≤2(2^a-1)，42L≤2^(a+7)，21L≤2^(a+6)，rho*行绝对和=(行绝对和)/(42L) 最简存储≤a+7。

旧 Q173 `after7` 的 H=a+W+D0+13，Bc=4H，逐项证 Bc≥Q0+4，覆盖所有本组 Fraction 实参。两次 theta 乘和一次 rho 构造、六行每行7次 Fraction（含比较及1/7构造）、每行 nrm 的两减+一比较，总63 Phi；nrm 的6次整数 floor 另以6M(Bc,Bc)计；行绝对和、max 等41 A(H)、一次 M(6,a+1)。旧行 123Phi(Bc)+100A(H) 全覆盖。高秩的 g2cl7.nrm 费用在 S2B，不能挪来支付本组。中心角序成功域仍条件。

### 3.3 阈值前检查与 LR2-SQ

x_pre 使用 Q173 Cramer 的 b+offset（原表 `height_substitutions.tsv`），不是 Q193 的 k_table。guard 两abs、加、比较、乘 21L，分配到 `rank2 domain and threshold` 末项100A(x+a+32)，不重复用3 domcost 预算。LR2 的15条变量位宽逐族复算：L1=x+1，theta=D0+W+1，rho=a+9（沿旧粗界），f0=2(theta+x)+1，q=rho+L1，lo=f0+q+1，ceil k=lo+1，tau=ceil k+f0+1+L1，theta'=theta+tau+2，tpre=theta'+2x+2，tpost=2tpre+2；其余原表项详 `lr2_width_recheck.tsv`。75/75精确匹配。保守算术公式采用18Phi(beta)+5M(beta,beta)+15A(beta)+INV(x+1)，含一个非A96的 s=0备用分支费用作保守余量（实际不重复触发），INV 仍按 Q173 抽象带号 Euclid 价格，非 C `pow` 签署。旧公式64Phi(beta)+G(x+1)+INV(x+1)+32M(beta,beta)+64A(beta)逐系数覆盖。LR2 另用 Q173 旧5闭验收池覆盖3/2实际 ok 与最终 minsafe/eq；R7 使用 Q194 原表另分支，不混计。

**站144**：本来 GAP_UNOBSERVED；142仅 s≠0 的 L46，L48 是另一个站。由实际 certify 的本原坐标与严格 |x|_1>21L（L为正整数），s=0 推得 |p|=1，严格阈值不可能。作为待裁定的局部不可达理由，原状态未改；直接 helper 的四次 s=0 探针采用 rho=1/2 等号域（不代表链级可达）。

22个旧槽/子池的精确多项式、分配与剩余在 `slot_coverage.tsv`。全部逐系数余额非负。上述余额不是净节省；未审控制、runtime、G6 仍须统一对账。没有把所有96站再次加到 P7，也没有删减 P7 旧系数。

## 4. Q201 全文接入（不重新裁签）

- Q201 §2 的 MR/FR 存储界及 TR 仅限其定义的 dom7.rank 范围和经核算术实现。当前 Python=3.13.5，`fractions.py` SHA `58f7750133f2e23999ba3f634d1b14edfec6dc48bf8bb00a9911262cd7198f63`；本轮不用版本号推定实现，floor/ceil 本地源级证据见 `local_environment.tsv`。原粗界仍可用。独立以 Q201 §7 矩阵做消元，第四主元时零基1行3列两项相等，模拟未交叉约分两原始积均277位（8a+8=264），与 Q201 一致；这是指定旧算术路径的反例，不声称当前解释器真的生成277位暂态。
- §4 站319 已签绑定与次数，实际秩五 k 仍独立变量，不套 k_table；不是本轮96站。
- §5 站410 单列 beta105，复算 220Phi(105)+A(3)=8,434,470,884；原粗值17,952,440,920,484不覆盖改写，20A(3) 控制另核，实际计价待签。R12坐标预算未吸收此独立槽。
- §6 站407枚举295,240保留，排序比较最坏常数 OPEN；浮点角序290/436仍 GAP，等待 T6。没有用本轮成功局部 UMN 回放关闭角序。

## 5. 冻结实测与独立局部回放

Q190 CP2 八个记录组，96站逐组重新对条件事件计数，共768项；总计19次 certify=15 table+4 LR2，114次 nrm floor、114次 F(1,7)，15次 witness 读出及15次 witness 内闭验收，2次 reduce12。逐站次数与 S2 记录相等、各组不超按事件给的条件上界；这不是重新动态执行94例或证明最坏次数。`event_counts.tsv`、`event_count_checks.tsv` 可复核。

新增实际局部回放：从 CP2 的 dir4/dir5 冻结日志解析 A,x,u，执行真实 `threefcl7.certify`、`d4cl7.lr2sq/witness`、`dom7`、`umn.construct`、`cl7bind.w6_time`；A49 以冻结 selector 直接接入，未执行真实加载器。60次端点逐项与旧记录的出口/a/D相同：dim4 17 table、13 LR2；dim5 30 table。另3个 dim5 输入使用实际冻结 g7.lifts、basis_rows、rank、kernel、hnf2 及 reduce12，输出 A,x 均与记录一致，固定单删未强改路由。其余50次 floor/ceil/nrm 带号 exact helper 回放，24次 LR2 direct helper（20严格区间条件、4个 s=0 等号域外探针）通过。输入参数最大压力位长大于1024的 helper 样例不是合法完整 CL7 链见证。完整 dispatch 回放0次；未跑 g2cl7 或做 Q207。未做全部 G6 动态插桩。本轮无新全链 PROOF。

## 6. 重跑、交接与 OPEN

解压后进入本目录执行：

```
sha256sum -c SHA256SUMS
python3 -I -S -B recalc.py /tmp/q199-s2c-run1
python3 -I -S -B recalc.py /tmp/q199-s2c-run2
diff -r result /tmp/q199-s2c-run1
diff -r /tmp/q199-s2c-run1 /tmp/q199-s2c-run2
```

同版本解释器用于逐字节复现（不同解释器可能环境记录或局部结果不同，需登记）；不改 inputs。`SHA256SUMS` 覆盖本包脚本、输入ZIP、报告、生成表。当前 A268 已审 40+55+96=191站，剩余77站全部 g2cl7，见 `remaining_A77.tsv`，待 Qwen 回件后再做，不在本轮启动。Q205 草稿只就指定两模块核对；既有 cl7bind不重审。持续 OPEN：Phi/G6 实现与连续暂态全覆盖，C gcd/pow 运行时、容器/排序、控制全局余额、历史诊断、角序，站410计价及整链 P6/P7 总界。A类为作者自检，仍待独立机械和逻辑复核；签署权归 A00。TF OPEN，不上墙、不改台账。
