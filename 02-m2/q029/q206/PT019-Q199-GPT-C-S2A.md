# PT019-Q199 · GPT-C S2A — A268 第一批：域检、dispatch 与 R7 共 40 站

2026-12-11｜交 Hesper A03 / A00｜WEB OFF｜TEST／条件候选｜TF OPEN

## 0 · 范围、冻结与复现

按 Q199 卡 S2 的分段授权，本轮仅审 dom7.py 12 站、dispatch7.py 15 站、plane7.py 13 站（40/268），剩余 228 站另表保留，未进入 S3 紧子式或 S4 总式。该 A268 最初由 GPT-C 分类，本轮为作者自检，须另送非作者验收；不宣告 PROOF。

继承 S1 原 ZIP（2b2b1fa1070decf5e1ae2acfc08383fabaefbf6d7ad352f71c997ed9b73494b5），55 项内部 SHA 全通过；原 Q199 输入 ZIP 9d75e04ab2569b7b09de4496e66c4bc88ee64ae7fa31e0bd942815bb66b67856 不变。另取 CP03 与 Q194 S3 中五项必要成员，核对原清单，父包 SHA 及路径见 extra_provenance.tsv。未重验这两个父包的全部成员，也未重新核验 S1 已说明缺少的八项上游文件。全部 268 个 A 类站的冻结源码 pin、字符跨度、原站点表达式与 CP2 计数和已记录 observed_executions 相符；这仅为底表核验，剩余 228 站不称成本已审。

重跑命令（在本交付目录）：

```
sha256sum -c SHA256SUMS
python3 -I -S -B recalc.py /tmp/q199_s2a_1
python3 -I -S -B recalc.py /tmp/q199_s2a_2
diff -r result /tmp/q199_s2a_1
diff -r /tmp/q199_s2a_1 /tmp/q199_s2a_2
```

仅 Python 标准库，本地 CPython 3.13.5。生成 17 张 TSV，两次重跑与封存结果逐字节一致。脚本中的静态归属与推导公式为显式审计规则，不是自动证明器。冻结件只读，原 S1 与 Q194 分类/合成不覆盖。

## 1 · 首处分歧与40站归属

按执行路径，dispatch7 L55（182）与 L56（183）并非 table-only：三种成功出口 ZR、LR2-SQ、table 均调用。原 Q194 分类中“matching successful table route”口径必须拓宽，R7 费用仍只记 table 的共享闭验收，另外两个出口各用其原证书宽度。按站序，首个需要澄清的宏计数是157：`d in (1,2,3)` 一次源码表达式不等于一次整数比较，按至多3次计。

逐站结果见 audit_40.tsv：16 OLD_SLOT_CONDITIONAL（现有算术槽条件覆盖）、9 EDGE_CONDITIONAL（调用边界，callee 不免费）、5 RESERVE_CONDITIONAL（路由控制预留待全局分配）、8 DIAGNOSTIC_RESIDUAL（实际日志算术非零）、2 LITERAL_MODEL_RESIDUAL（常量索引与实现模型）。合计40。没有修改原 A/B/C/D 分类，没有宣布40站关闭。first_differences.tsv 保留全部本轮口径差异。

## 2 · dom7 实际调用与 Qwen 提出的 gcd/点积

定义 w=bit_length(max u)，与 Q173 的 b=log2(max u) 区分；重建旧多项式时以 w<=b+1 代入。a=bitlen(max|A_ij|)，x 最大绝对值位长记 k_pre<=w+offset（CP02 族高表）。使用原 Q173 的保守前阈值高度，不能把 Q193 只限 table 的 k<=e+6 向 check_Ax、LR2 前缀反推。dim4/5 HNF 输出 a<=20，坐标上包 w+21，保留旧高度条件；其余入口沿 Q173 条件。

`check_u` 在 dispatch L32 一次、chain_zr L95 的 check_Ax 一次（dim1–3）、certify L49 一次（仅到达 rank2）、reduce12 L30 和 L45 各一次（dim5）。certify need_gcd=False 仅跳过 gcd(u)，仍在 check_Ax L48 做 gcd(x)。成功路径上界（dim1–3 按全部高秩失败而到达 rank2；早返只减少调用）：

|dim|check_u|need_gcd 真|check_Ax|sum r|gcd(u)|gcd(x)|点积乘|点积加含0|Ax 元素比较|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|3|2|2|7|12|7|42|42|12|
|2|3|2|2|6|12|6|36|36|12|
|3|3|2|2|5|12|5|30|30|12|
|4|2|1|1|2|6|2|12|12|6|
|5|4|3|2|4|18|4|24|24|12|

各站：204 = 每次 need_gcd 真6次；216 = 每次 check_Ax r次；220 = 每次 check_Ax 6个 sum 宏，内部至多6r次加（含初始0），与源码221的6r乘分别计；219 = 每次 check_Ax 1个 list!= 宏，至多6次整数等值比较，不是6r次。gcd 的历史部分 gcd(g,v) 不增绝对值上界，分别以 w/k_pre 计。点积每乘输入 a,k_pre，积≤a+k_pre；部分和绝对值 < r*2^(a+k_pre)，位长≤a+k_pre+ceil(log2 r)；旧 dots 使用 A(a+k_pre+ceil(log2 r)+2)，有余量。w≤k_pre 上包，比较两列表每元素可用同一宽度。符号和约分的 C 实现仍 OPEN。

采用 Q160 §2.1/Q173 的抽象 G0(s)=(2s+1)(s+1)^2；Qwen Q198 A10 的 G1(s)=(2s+3)(s+1)^2 仅作备选。每次差 2(s+1)^2，逐族精确系数在 gcd_model_comparison.tsv，未改变主模型。以 dim1 为例，仅 dom7 gcd 的模型差额为 38w²+12672w+7816580，非已确定新增费用。其他模块 gcd 不在本段。

## 3 · 旧槽实际分配，而非仅报槽名

Q173 CP04 recalc.py L232–239：

```
rankcost(6,r,a) = (18r+5r(1+2r))*Phi_V2(4^r*a+(4^r-1)/3)
dots(6,r,a,k) = 6r*(M(a,k)+A(a+k+ceil_log2(r)+2)) + 6*A(a+k+ceil_log2(r)+2)
domcost = 6G0(w)+rG0(k)+dots+rankcost+100A(a+k+w+10)
```

旧入口 K1 and dispatch domain = 2*6G0(w)+100M(2w+100,2w+100)+200A(2w+100)+3domcost；rank2 domain and threshold = 3domcost +100A(k+a+32)。对五族共10个旧多项式独立展开、代入 w=b+1，与旧 route_components.tsv 的精确50个系数全部一致。表 old_domain_coefficients.tsv 给原行号。

明确分配每个实际调用至不同的 domcost 副本（入口至多3个，端点1个）：dim1–3 入口 dispatch / chain_zr 各一份，端点 certify 一份；dim4 入口一份、端点一份；dim5 入口 dispatch / reduce12 / reduce12.out 各一份，端点一份。u-only 调用只取所需 gcd(u) 和整数控制费，不把 rank 也当实际执行；check_Ax 调用另取 gcd(x)、dots、旧 rankcost（S1已核保守包络）、索引/增量控制。各片分配前后系数差均非负，详 domain_slot_allocation.tsv（15条）。这不是新的全局紧界，也不把未使用的片额当作已经裁定可扣减的旧成本。额外 K1 gcd、阈值、shape 检查、CNT、后续其它 A/B 站与运行时仍待全局合成核对。

具体 dom7.rank 两个 A 站 188/193：每 accepted pivot 6个 `i!=r` 比较、一个 `r+=1`；合法成功输入满列秩，r<=5，合计 7r*A(3)，占已明列的 100A(...) 控制预留，而不再额外记一次 Phi。其余6个 rank 算术站属 S1 B 类，保留原 rankcost。没有提前进入 Q200 / S3 的 5a+7 紧界证明或压力搜索。

## 4 · dispatch 路由与闭验收

五族成功路径的路由整数操作数上界（含157最多3个元素比较）：5/5/5/5/6，统一 A(3)=4，故费用候选20/20/20/20/24。原200A(2w+100)预留足够容纳本组，但其它 K1/控制尚待配额审计，不宣称最终净新增为0。

dim4/5 的日志 L47/L52 发生在 certify 成功后，LR2 与 table 均可能执行：两个 abs 和一个加法，输入 k_pre<=w+21，输出≤w+22；L≤2P，P=954²，L 位长≤21，21L 至多26位。抽象日志数值费用候选每族 3A(w+21)+M(5,21)=3w+198。与字符串格式化、append、历史计数分开；不是已签净增。见 dispatch_reserves.tsv。

L55 D4.ok 内每次成功路径：18乘（12次 a*v +6次7*min）、12模、6减、14比较，即30个 M 槽与20个 A 槽。L56 minsafe 加L57 eq：12乘、12模、6减、11个 min 比较，另1乘与1比较，即25个 M 槽与18个 A 槽。输入证书 q 位、u 为 w 位，乘积≤q+w，模余数≤q，7r≤q+3。R7 的实际五族 q_accept 和 u_bits 沿 Q194/Q195，逐行复核 L55 7个槽及L28/56/57 7个槽，5*14=70条次数、宽度、单价和乘积全一致。它们已在 shared separately，不再次加入 R7-only。非 table 分支沿 Q173 LR2 与 ZR closure 条件预算；旧 closed() 每轮30 M+34 A 的次数能容纳这两个实际检查（各用一次），LR2 的旧证书宽度来自 lr2_widths.tsv，ZR 的连续 beta/输出宽度仍未在本段独立关闭。不得把 R7 的 q_accept 套给这两个分支。

## 5 · R7 的13个 A 站

371：egcd 的带号 divmod，每读至多2k+2次，两个输入幅值≤k 位、商≤k+1、余数≤k；沿 Q177 CP03 V2 egcd 第一行，计一次 DM，不另作两次 Euclid。385 仅调用边界。该次数/系数宽度继承 CP03 条件推导，非新签。

372/375：沿 Q197 DUP1/VC，第一次裁剪 n<=4+2(i-1)，第二次 n<=5+2(i-1)（i=1..6）。L60 至多n次元组比较，L62至多2次元组比较，合计≤2(n+2)个坐标等值比较。与 CP02 十二个 V2 去重槽逐行核对，实际需要12..34，旧槽14..36，各有2个比较余量。仍使用 CP02 的 2h+4 坐标存储宽度/4h+9 暂态条件，不用 Q197 的次数签署替代 Fraction 宽度证明。两站共同占一槽，不能各自取完整去重费用。Q197 已签的四站控制费24T+25（冷）/3（热）原价保留，不重加，也不重新使用旧216T+25。

373/376：冻结源码的 `-1` 是常量索引。用本机 CPython 3.13.5 编译原 clip 函数，L60/L62 均 LOAD_CONST -1 而没有 UNARY_NEGATIVE；原 AST 插桩计数是语法站，不等于实际动态整数取负。实际索引/容器模型仍 OPEN。若 A00 另选择逐语法算子收费，则按每冷建表最多2T(n+2) 个常量索引、A(1)=2 给68T可选保守费用，不与运行时模型重复；不写进主式。不能将本机字节码核验推广到未核版本。

379/380 clip 各≤T/冷建表；383/384 check_family、polygons 各≤1/冷；386 每次 R7 一次 family_prep 查找、最多一次冷建；390 read_prepared 每读一次。均为边界；其实际算术分别归 CP02 分层槽及 CP03 egcd/scan/hit，冷缓存、热缓存和运行时另列。389 list(u)!=uu 最多6个比较，CP03 既有12个 zero/matched compares 已分别含6+6。位宽≤h+k+1，不增加整数乘减，不作二次比较收费。五族 h/k/S/T/N6 与可选常量索引费用见 r7_family_audit.tsv；采用 Q193/Q195/Q134 主参数，非前阈值高度。

## 6 · 局部回放与交付限制

实际执行冻结 dom7.py（独立命名空间，仅等价包裹 gcd/sum 收集计数），4个 rank ×6档构造参数位长(1/5/32/64/128/256) ×need_gcd 真/假 =48次 check_Ax。输入为符号交错的 Vandermonde 型满秩矩阵及本原 x；need_gcd=False 样例有刻意公共尺度2。全部成功，记录312次 gcd、288次 sum、1008个点积乘积项；每个 partial sum 不超过 a+k+ceil_log2 r，gcd 输入/输出宽度检查通过。仅证明回放中的数值与计数一致，不声称这些输入从冻结 dispatch 自然可达，也不作 rank 紧界验证。没有执行完整 CL7 dispatch；没有重新运行 CP2/CP3 大套件；没有重签既有数学引理。

最终结果：40/268 已做源级条件槽审计，剩余228在 remaining_A228.tsv。先交此 checkpoint，未进入下一个。建议 S2B 按 W6 适配/归一化组接续（cl7bind 与 g2cl7.w6/nrm），随后 UMN-r7、LR2/certify/reduce12、C3/ZR 等组；实际按 next 与到件情况执行。S3、S4、T6 均未启动。当前全部算术候选、条件位宽、控制预留、诊断及运行时区分保留，P6/P7 总系数不改。作者自检待 DeepSeek/GLM 非作者验收。

**TEST／条件候选 · WEB OFF · TF OPEN。**
