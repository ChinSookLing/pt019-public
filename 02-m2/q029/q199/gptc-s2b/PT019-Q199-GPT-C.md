# PT019-Q199 · GPT-C S2B — W6 适配与归一化逐站审计

状态：TEST／条件候选 · WEB OFF · TF OPEN。按 Q199 老规矩一段一包。作者自检，不替代 DeepSeek/GLM 非作者复核；不宣布 PROOF，不改冻结件，不改 P₆/P₇ 系数。本段只处理 W6 / nrm 相关的 55 个原 A 类站，未启动其他批次。

## 1. 冻结输入和集合

- S2A 原 ZIP SHA `a2bc39c1ea17d04122425224533cb85247f2bc90988f5d5169cbdfd552fb75a3`；内含 S1 原包。重新核其各自清单；原 Q199 ZIP pin 不变。
- Q166 CP05 原 ZIP SHA `93c6f8eb625c208894473de352c5061d6e73daa9435c6f66c749703073ddad1e`；核其全清单。cl7bind.py 与 g2cl7.py 在 S1 / CP05 中逐字节相同，并匹配原 G6 站点版本 SHA。
- 另选取 Q173 CP04 的 height_substitutions / route_components / selector_substitutions / recalc，以及 CP03 的 primitive_cost / mixed_plane_composition / plane_cost / recalc；逐件与原包内清单核对。为了小包交付只保留这些选件及其清单和父包 SHA（见 inputs/provenance.tsv）；本阶段的独立重跑不声称核验整个 Q173 父包。
- Q204-ERRATA.md 到件 SHA `655e796c2a946a2fb095ed6cddec45b039b0c39f4a4a41ae63a91550a0104e00`。Q201-A00 全文未随本段到件；以 Q204 勘误及 Tuzi 转述的裁定状态为限，不伪造原签件认证。

225 条输入核验记录见 result/input_verification.tsv（含跨包匹配和到件 pin，并非225个独立原件）。

集合：A268 = S2A 40 ⊔ S2B 55 ⊔ 剩余173。S2B 具体为 cl7bind.nrm 4、a49_w6 6、w6_time 21、g2cl7.nrm 4、w6 20。逐站检查原 ordinal / site_id / 源码切片 / SHA / CP2 实测次数。结果 52 旧槽条件覆盖、2 调用边界、1 常量索引模型项。归属和候选费用审计不是关闭数。剩余173站见 result/remaining_A173.tsv。

## 2. 实际入口、次数和共享 helper

合法成功域：断言启用，真实调用给6个非零整数，至多5种不同绝对值。g2cl7.py:33–48 在 r≥3 层使用 w6；threefcl7.py:50 通过 cl7bind.py:72–93 使用 w6_time。两个包装器分别且只一次进入 cl7bind.a49_w6:61–70。后者不是一个第三独立 W6 外层。A49 核心 selector 与 loader 已计槽保留；本段只审适配器算术。

按 dim1/2/3/4/5，所有高秩均失败时，高秩 W6 次数最多 3/2/1/0/0；达到秩二再付一次，因此全路最多 4/3/2/1/1。提前 ZR 成功截断后续调用。所有 r≥3 层的 g2cl7.nrm 有两个不同 caller：L47 对原六速度验收，L77 对六行 centre safety。故每层 helper 共最多12次，不是6次。rank2 走 cl7bind.nrm 六次；d4.nrm 的其他调用在下一批。

冻结 CP2 八组样本：31次高秩 W6、19次 rank2 W6，共50次。高秩 L47 186次，g2cl7.nrm 四站各372次 = 186原值验收 + 186中心安全检查；cl7bind.nrm 四站各114次。分组均相符。result/observed_caller_split.tsv 仅为冻结数据对账，不冒充新增动态完整链验证。

## 3. 位长传播与原语计价

记 w=bit_length(max |v|)，c=bit_length(g)，g=gcd(|v|)>0，s=规范化五元组最大位长，t=规范化选择器返回已约分 numerator/denominator 的最大位长（在本节 t 表示位长而非时刻；时刻写 τ）。所有宽度为绝对值位长。由于 |v|<2^w、g≥2^(c−1)，每个非零整商 |v|/g<2^(w−c+1)。补位按最小正缺数，从1到5已足以凑满5，c_fill 最终≤6。因此 s≤max(w−c+1,3)≤w+2。finite 冻结入口 s≤8、t≤10；几何非平面沿 CP05 条件 t≤2s+7；plane-middle / plane-low 沿 Q173 CP03 条件 t≤s+34 / s+58。这里不重新证明 A49 核心及 Q157 的适用域。

**尺度恢复：** 若 τ′=a/D，τ=Fraction(a,Dg)，约分后 numerator/denominator 位长≤t+c≤t+w。由于 g|v，精确 τv=a(v/g)/D，约分后 numerator/denominator ≤t+w，分母整除 D。这是存储界，不声称交叉约分前的任何原始积都已收紧。设 q=t+w，统一 Fraction 逻辑输入 β=q+1，覆盖带号 floor、补数和比较，普通未约分乘加/交叉比较暂态采用 2β+1=2q+3。底层 gcd/除法费用按 Φ_V2 的已交模型；不将 Q204 的专门 TR 紧界移植至任意 W6 站点。这个通用宽度也覆盖在未核实现下保守地先乘后约分的逻辑结果暂态，但不声称其 C 实现成本已绑定。

进一步，使用实际 c 与补位界，可以把恢复后时刻的宽度覆盖在 2w+65 之内：finite ≤w+10；非平面 ≤2w−c+13≤2w+12；两个平面 ≤w+37 / w+61。于是 Q173 after7 采用的 D=2V+65（V 为 raw v 位长候选，非幅值）与本段继承的出口宽度相容。对高秩 theta=t_scaled*w_vec、共同分母 D_scaled、行点积使用同一分母；r 项相加最多再增 ceil(log₂r) 位，沿 Q173 H=a+W+D+ceil(log₂r)+12 包络。g2cl7:nrm 在 L77 的4个逻辑操作×6行=24个槽，在独立 `theta/rho safety after W6` 预算中预留24Φ(4H)。六个高秩层的原预算逐项复现，余额仍留后续 UMN/点积审计，不作跨槽借款。

### 3.1 归一化控制

设 m≤5 为原绝对值去重数量。raw gcd 折叠≤5次（含0初值），raw // 高秩≤5次。cl7bind L87 的 `len(S)<5 or S2 != [s//g for s in S]` 只有 m=5 时才执行后半、重算5次整除，所以低秩 raw // 总≤10；站80 已明确计在旧槽，不另记一遍。L87 的日志计数器和 L88 比较不能全当无成本；整数比较分配到控制槽，历史计数器另列 OPEN。

padding 循环≤5次，条件检查≤6次，成员测试≤5次且每次至多5个整数比较。两个长度≤6/≤5 的排序留固定比较模型候选（15+10）及 set 两两 equality 15个预留，不将其宣告为已钉 CPython sort/hash 实现界。result/normalization_controls.tsv 给高/低秩85/96个控制逻辑单位（含这些条件预留），用100A(w+3) 覆盖；旧150A(w+3) 保留。实际哈希、排序比较调度、对象及容器运行时 OPEN。域检 `math.gcd(*S2)` 是一次外部调用，保守拆为≤5次二元折叠（至多4次非初始折叠）；不能将站点访问次数再乘5。域检包括1长度、1正性、4顺序、4个 k+1、1 gcd 比较及5类型判断，旧24A(s+1) 比候选16A(s+1) 保守；类型/对象实现另列。

### 3.2 逐槽合成

采用 Q159/Q160 抽象算术 A(h)=h+1、M(h,k)=(h+1)(k+1)、G(h)=(2h+1)(h+1)^2、Φ_V2(β)=32β³+116β²+148β+64；CP05 遗留槽使用 G_old(h)=(2h+3)(h+1)^2、Fslot(h)=4G_old(2h+3)+12M(2h+3,2h+3)+12A(2h+3)。CP03 两个平面尾段使用其冻结 G_old 和 Φ_V2。均为抽象学校算法，不声称 Python C 实现的常数。

十个不重叠的 W6 外层计价槽（每次成功包装调用）：

| 槽 | 本轮候选 |
|---|---|
| raw gcd | 5G(w) |
| raw divisions | 5M(w,w) 高秩；10M(w,w) 秩二 |
| normalization controls | 100A(w+3)，固定比较模型条件 |
| S2 domain gcd | 5G(s) |
| S2 domain controls | 16A(s+1) |
| S2 closed integer M | 5[2M(t,s)+2M(t+s,t)+M(t,3)] |
| S2 closed integer A | 5[2A(t)+A(t+3)] |
| scale D*g | M(t,w) |
| scale Fraction | Φ_V2(q+1) |
| original six closed nrm | 42Φ_V2(q+1) |

五个规范化闭验收中每个速度实际执行两个 a*v、两个 %、一个乘6、一个减、一个 min、一个 ≥。原速度六验收每个有7个逻辑槽（t*v，floor，x-floor，1-x，min 比较，F(1,6)，>=）；nrm call edge 不再付一次 Φ。已逐站记录源码、入口条件、最大站点访问次数、原语展开单位、存储宽度、暂态、旧槽表行。

result/slot_coverage.tsv：14个非平面包装范围来自 Q166 CP05 a49_cost.tsv；4个混合平面包装范围来自 Q173 CP03 primitive_cost.tsv 的10个外层槽。18×10=180组旧系数从模型独立重建并全部与冻结表一致，每一槽旧减新逐系数非负。非平面14个旧 outer 多项式也精确重现。11个实际层×9出口=99组完整旧系数代入精确匹配 Q173 selector_substitutions.tsv；11个 nine-exit coeffmax 原组件均匹配。例：高秩 finite 外层候选为 1386w³+50426w²+615729w+2518706；几何非平面统一外层为 37172w³+490913w²+2162814w+3178306。它们不是整个 A49 / W6 总成本，更不是 P₇。保留旧总式，不在未审整链上扣减旧余量或调给其他站。

五族入口使用旧 Q173 实际 raw V 参数（各层表见 family_substitution.tsv），W6 在 table/LR2 阈值前执行，**不能以 Q193 阈下 R7 的 k 或固定高度替代上游 raw W6 宽度**。dim4/5 候选上游高度仍沿已给 HNF 绑定。

### 3.3 诊断与模型边界

站56 `S2[-1]` 在本机 CPython 3.13.5 为 LOAD_CONST -1，函数内无 UNARY_NEGATIVE（local bytecode TEST），不加动态取负。MAXIN 的比较本身和 CNT/REC 及格式化仍有费用，前者须看历史输入最大值，计数器须看历史次数；非当前调用 w 的函数。一次加载保持独立。所有旧 B/C/D 与其他 A 站保留其原 OPEN/候选状态，不因局部 slot 覆盖被关闭。

## 4. Q204 勘误接入

result/q204_errata.tsv 逐项登记 E1–E5。E1：7a+7 存储界及子式比引理依转述为已签；5a+7 反例与277位原始积依 Q204 记录，不重新声称独立复现。TR 限具体交叉约分及分母 gcd 实现，不使用其紧界覆盖本段所有操作。E2：站319仅按已签绑定/计数，秩五 k 数值保留参数；不使用 table k≤1348。E3：独立复算站410，220Φ(1365)+A(3)=17952440920484，220Φ(105)+A(3)=8434470884，另 ≤20A(3)=80 的控制候选待核；dim5专属，未直接改 P7。E4：站407 枚举295240保留、排序具体比较上界 OPEN。E5：站290/436 atan2 GAP 仍 OPEN，umn_v2 实施件到件后 T6 另跑。源件不改；Q204 的裁定/勘误只作登记。

## 5. 局部回放与首处分歧

使用从已核冻结模块提取的原函数定义（不执行其工程加载初始化），在临时目录直接加载 CP05 冻结 selector/lattice/poly45/finite.json；CL.a49_select 仅转接真实 selector.select，未运行 cl7load 完整实现。六种底输入、四种尺度、两包装器共48个合法局部样例，带号/重复/补位/高公因数；最大 raw v 位长520、恢复时刻531位、约分乘积26位。32 finite / 8 rank2 / 8 rank3，闭证书、规范化元组、gcd 折叠及 helper 次数、位长断言全部通过。另零元素与6种绝对值域外测试4/4通过、selector未调用。未测试空输入或完整任意 API；自然平面出口未命中；本段完整 CL7 dispatch 动态回放0。回放不能替代全域上界或证明。

首处归属差异见 result/first_differences.tsv：g2cl7.nrm 的两调用方分别占不同槽；其次 L87 的重复整除已有旧槽；站42 外部调用与二元折叠次数分离；站56常量索引不是真实动态取负；尺度恢复后存储界比旧通用暂态窄；Q204 410新值另列。没有发现180个冻结旧系数重算差异或99个旧完整代入差异。

## 6. 重跑和后续

Python 3.13.5（本地）；标准库；无需网络或安装包。

```
sha256sum -c SHA256SUMS
python3 -I -S -B recalc.py /tmp/q199s2b-run1
python3 -I -S -B recalc.py /tmp/q199s2b-run2
diff -r result /tmp/q199s2b-run1
diff -r /tmp/q199s2b-run1 /tmp/q199s2b-run2
```

S2B 只在输出目录写表。剩余173站：下一包建议 UMN-r/coords 与中心安全（高秩及秩二前置），再拆 LR2 与 C3/ZR/选行。每包等 Tuzi 的 next；不后台执行。不将测试覆盖率当作 PROOF 完成率。
