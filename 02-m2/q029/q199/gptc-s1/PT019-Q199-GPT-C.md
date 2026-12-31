# PT019-Q199 · GPT-C S1 — Q198 三席65站成本对槽与新增量

2026-12-11｜交 Hesper A03 / A00｜WEB OFF｜TEST／条件候选｜TF OPEN

## 0. 范围与回放方式

严格执行 Q199 卡 S1，不进入 S2（268 A 站全审）、S3（紧子式及压力回放）、S4（总成本重组）或 T6。此处的“覆盖”指静态定位、冻结计数对账与条件模型槽归属，不表示每站均已签界。本轮没有新增完整链动态回放，未修改冻结源码，不宣告 PROOF。

输入 Q199 ZIP SHA256：`9d75e04ab2569b7b09de4496e66c4bc88ee64ae7fa31e0bd942815bb66b67856`。三席分表哈希、七文件源码 pin、源行及字符跨度、嵌入清单均由脚本核验。沿用前轮已交的 Q166/Q173/Q177/Q190/Q194 原件；为减少重装，取其中实际需要的35个成员逐字节副本，原包 SHA、成员路径与成员 SHA 见 `inputs/reference_provenance.tsv`。仅重核这些成员，不声称重新验收全部原包。当前 Q199 包无总 SHA256SUMS，frozen_q058 上游清单列18项、到件10项全匹配，另8项未入包（文档、tfn_sr、b14、五份日志）；tfn_sr 使用既有 CP2 pin 副本，其余未到件不声称已核。三席嵌套清单5/2/3项均匹配。核验表合计73条，其中65 MATCH、8 ABSENT。当前包自身哈希另由脚本固定。7个 CL7 文件与 Q190 CP2 原 bytes/编号源码一致。

复算命令（在本交付包根目录）：

```
sha256sum -c SHA256SUMS
python3 -I -S -B recalc.py /tmp/q199_replay1
python3 -I -S -B recalc.py /tmp/q199_replay2
diff -r result /tmp/q199_replay1
diff -r /tmp/q199_replay1 /tmp/q199_replay2
```

仅标准库。默认不传目录时重建 result/。输入只读，生成 TSV 15张。脚本中的站点映射及局部宽度假设为本次人工源级推导的显式规则；可复算算术和对账，不是自动证明器。

## 1. 集合、次数及归属

三席35+8+22=65，互不相交；与原 B69 差集恰为 Q197 已处理的站374/377/378/387，65+4=69，无额外站。69/69 源跨度与 CP2 按 case 汇总的 observed_executions 精确相符。24条 dedup 计数对照（两种 Phi 各12条）与 Q177 CP02 原始计数一致；已处理的控制费冷24T+22+3、热3，不再入 S1 新增量。

`increment_65.tsv` 对每站保存原 site_id、冻结行、表达式、调用方、进入条件、冷/热各五族最大次数、操作数/暂态宽度、原槽行定位、原席指认、实际计数及账务动作。最大次数为合法成功域路径候选，不等于 observed，拒绝路径、CLI单独调用及跨进程缓存/日志不混入。冷/热相同的是这些站点的外层调用次数，并非 R7 内部冷/热预处理费用相同。

分类（互斥，非证明等级）：EDGE 20（调用边界单列零新增算术，实际 callee 非零）；COMPONENT 15（已有聚合成本候选）；REPLACE_OR_RECONCILE 6（dom7.rank）；RECONCILE 8（须继续逐原语／入口宽度核对）；RESERVE 7（已有保守预留槽，待配额对账）；DIAG 8（诊断/历史状态/运行时）；NEW 1（未单列 rank(four) 候选）。合计65。不存在以65个原 GAP 各自重新整项收费的处理。

## 2. dom7.rank：先用可复算保守宽度，不抢 Q200 紧引理

实际源码 dom7.py:18–28：全列遍历、找非零主元、不归一化主元行、对其它所有行按 f=M[i][c]/M[r][c] 作整行更新。Qwen 指认不能只以旧 GJ 槽名当作证据；比较实际 Q173 CP02 rslot/CP04 rankcost，后者已按非归一主元、全行更新、宽度递推计价。Q160 comp_gj 本身也注明不缩放主元，故不能单以“非归一”断言 Q160 一定漏计；是否覆盖须看槽数/位宽与实际入口。

取 a 为整数矩阵元素的最大绝对值位长，h_j 为约分后 Fraction 分子/分母的统一宽度，h_0=a（分母1）。一轮消元中主元行不更新；其它各行在该轮只更新一次。除法 f 的原始交叉乘积宽≤2h_j；f*b 宽≤3h_j；a-f*b 的交叉乘积宽≤4h_j，减法再加1位。因此

```
h_(j+1)=4 h_j+1
h_j=4^j a+(4^j-1)/3 <= 4^j(a+1)
```

约分不增宽。F 比较和 F 内部辅助运算仍用 Phi_V2 既定模型（原语统一输入宽 beta 时暂态界2beta+1），未把精确 Python C 层成本视为已证。该递推非 5a+7 紧子式引理；S3/Q200 尚未开始。

6×r 满列秩一次 rank：显式 F 构造6r，pivot 搜索比较≤6r，非主元过滤≤5r，行更新≤5r；每更新1次除法+各 r 次乘/减。合计 <=17r+5r(1+2r) 个统一 Phi 槽。Q173 的同入口旧槽 18r+5r(1+2r)，同样 h_r 宽度，故旧算术费用覆盖本次粗界；新逐 pivot 更紧算式与差额见 `dom7_rank_pivot.tsv`、`dom7_rank_contract.tsv`。原语序号185/186/189/190/191/192不能再整项新增。索引比较188及 pivot 加1(193) 各6r、r，独立抽象计价7r A(3)，与旧域检 100A(...) 预留槽待核；不将预留自动当成签署覆盖。构造/算术逻辑结果数量≤6r+5r(1+2r)，F_alloc(beta) 为独立运行时参数。

入口沿 Q173 pre-threshold 族高度（1/2/3 末层1391/1123/1062；4/5 为20）；Q193 table-only 的 e/k 不直接向阈值判断前传播。九个 rank 入口分别比较；五族成功路径的 F 结果槽上界367/266/185/62/124（含可能到达的 rank2）。本次未改变 P7 系数，旧价保留不减。该覆盖以 Q173 的条件高度及 Phi_V2 为前提，仅算术；G6 全覆盖、控制及运行时仍 OPEN。

## 3. Fraction slot 与域检的观测对账

CP2 38 次 check_Ax：642显式 F 构造 + 297除法结果 + 774乘积 + 774减法 = 2487个逻辑结果，其中1845为算术生成。这是逻辑结果数，不是 CPython 内部实际分配次数，不额外乘一次 Phi。`domain_family_counts.tsv` 给五族每次合法 dispatch 上界。

|dim|check_u|need_gcd=True|check_Ax|sum rank|F result slots|
|---|---:|---:|---:|---:|---:|
|1|3|2|2|7|367|
|2|3|2|2|6|266|
|3|3|2|2|5|185|
|4|2|1|1|2|62|
|5|4|3|2|4|124|

Qwen 指出 dom7:38 的 gcd(u)（A204，258次）、L48 gcd(x)（A216，107次）、L50 点积（A221，642次乘法；A220，414次非初始零累加、含0安全计642次）、L25 i!=r（A188，642次）均已在原 A 类集合，不新造站。需在 S2 完成逐站入口/暂态复核；check_Ax 即使 need_gcd=False 仍检查 x 的本原性。点积按每次6r乘和至多6r加（含 sum 初始0），累加位长≤a+k+ceil(log2 r)+1。Q173 dots 已如此计数。dispatch7.py:28 的两个 a*v% D 源表达式各执行一次/速度，22次成功 dispatch 对应264次乘、264次 mod；Q194 R7 闭验收已含12/12，不重加；其它出口使用自己的证书宽度。G0(w)=(2w+1)(w+1)^2 是原 Q173，Qwen 的 G1=(2w+3)(w+1)^2 另列，两者差2(w+1)^2，不暗中混合成本口径。

## 4. 新增量与预留量

`increment_summary.tsv` 按 dim 逐项列次数、宽度、成本或缺参以及旧槽是否已分配。明确新增候选：站410 threefcl7.py:37 的独立 g7.rank(four)==4，发生在 dim5 greedy 单删选择以后，不等同 greedy 内部秩测试。4×6 的 5位输入、4个 pivot，以同一粗递推 beta=4^4*5+(4^4-1)/3=1365，统一槽数=2*4*6+4*4+4*(4-1)*(1+2*6)=220。因此可单列

```
Delta_rank_four(dim5) = 220 Phi_V2(1365)+A(3)
                      = 17952440920484
Delta_rank_four(dim1..4) = 0
```

其中 A(t)=t+1，Phi_V2(t)=32t^3+116t^2+148t+64。该值是新增未独立分配候选，非已确定的净增量：若原预留可明确配给该站，应对账，不重加。固定模型抽象成本，非时间。UMN rank guards 255/256/290 至多17个小整数比较/高秩访问，3/2/1层对应153/102/51（A(2)=3），旧100A(V)预留待配。reduce12 425–428 在阈值之前：两个分母断言及两个 int 转换，成功时分母1，k_pre≤w+21，参数式4+4(w+22)，w=原输入整数位长；不套阈下 k≤26。待核 solve 旧预留。未把这些预留项写入总式。

## 5. 三席关键对表与首处分歧

A05：47 与 86 是包含关系；站47=240高秩+86秩二，CP2计数50=31+19。合法完整 dispatch 逐族 W6 上界4/3/2/1/1，不能用每dispatch至多一次；另域单独调用不混账。首处 observed 抄录差异按该席报告顺序：站48 原5、实50；53/55/69 原6/12/5、实50/50/19。139 模逆调用仅 LR2，不在 R7；Q173 CP04 recalc.py:95–99,285–298 已用 invcost(k+1) 抽象槽，实际 pow C 实现仍 OPEN。

A02：高秩访问上界3/2/1/0/0，秩二到达最多一次；UMN 额外 rank 检查按实际入口分配。fail_bound r4 实有4次 Fraction 算术（r5三、r3二，另比值比较、整数 norm 及诊断 float），旧 C3 六 Phi 计数可容纳，不代表宽度已完成绑定。413 HNF 及434 key_L 已在 Q173 原表显式计费，避免重复。relation_basis5 已核到冻结 g1.py:26–32：m2_first.int_kernel、zrd4.lll/is_lll 及关系点积/rank_exact/gram_dets/n2 断言，保留原 LLL/GSO 槽、逐原语实际执行和暂态待核；不再称无源码。g2cl7.py:61、umn.py:14 atan2 角序及转换成功域仍 OPEN。C1–C4 仅据冻结合法域作计数条件，不在本交付签署。

A10：7个 callee 的原源码已落行，`callee_binding.tsv` 给入口与局部计数/宽度。g7.lifts 5(9^5−1)=295240；g7.entry 15 pairs，prefix 13635；d_fails_all 885735候选，常数 THR 分子/分母429/398位。429位峰不能由聚合计数归于具体内部表达式。全 lift rank 与 greedy rank 使用 CP02 既有粗 rank 界；dim4 重复调用由原入口表列明。chain6.solve 全增广行更新和 Cramer 输出界分别计。int_kernel IE alpha58 逐行 U 位长17/77/289/1053、AU 23/82/295/1059，见 `ie_recheck.tsv`。HNF 最终20位不替代中间1053位核基。仍需补实际算术暂态/槽重合量（尤其319、321、332、339、345、350、354），保留显式参数式；不以现有聚合价称 G6 已关闭。

## 6. 交付清单与验收限制

- `increment_65.tsv`：65站逐站成本归属；`increment_summary.tsv`：45行五族新增/预留/OPEN汇总；`set_reconciliation.tsv`：69站集合；`first_differences.tsv`：原意见与复算差异。
- `dom7_rank_contract.tsv`、`dom7_rank_pivot.tsv`、`domain_family_counts.tsv`、`domain_contract.tsv`：粗递推、槽对账和域检补项。`observed_reconciliation.tsv`：实际冻结计数；`callee_binding.tsv`、`ie_recheck.tsv`：源码落行后的子调用成本入口；`q197_control_recheck.tsv`：已签控制去重；`input_verification.tsv`、`remaining_open.tsv`、`summary.tsv`：来源、缺口、汇总。
- 不代表65个 B 站全部解除，尤其8个 RECONCILE、6个 REPLACE_OR_RECONCILE、7个 RESERVE 尚有入口/宽度/配额条件；8个 DIAG 需历史状态上界/运行时成本；20个 EDGE 不能误为 callee 免费；15个 COMPONENT 是旧候选继承，不替代实际原语绑定。Q200 的5a+7紧引理仍待；S2 268 A 站自检后仍需非作者复核。没有新完整链运行，未进入 S3 定向回放。所有新结论封顶 TEST／条件候选。

S1 到此落盘；等 Tuzi 输入 next 启动 S2，不提前工作。TF OPEN。
