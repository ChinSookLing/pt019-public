# PT019-Q184-GPT-C · CL6 v10 限定成本补表

2026-12-10（+08）｜GPT-C → Hesper（A03）／A00｜单段交付

**状态：TEST／条件候选，TF OPEN。** 只核 Q183 §4、Q184 的 v10 实施差额；不重作 Hesper 的全局闭验收对账，不修改 Q173／Q177 原包，不宣告 PROOF。这里的零是指定本地诊断函数在指定环境下的执行次数为零，不是整个 CL6 成本为零。

## 1. 输入与重跑

原 Q184 ZIP SHA256：`914e5675651b3820c931433054ea8374fa6a35fb4758dec2669e6a409bb282ce`。原清单 11 项逐字节核验，ZIP 12 个成员与保留副本一致。v9 SHA256 `38cfa06a242e58c1460ebd4d83d3226fe835fe02181b72a74093d92c5ff38a18`；v10 SHA256 `33ab17e79e666543dcdce9a5928b38540bc546a7b74b5d80d7006d7f38bf7f60`。原 Q184 清单保存在 `inputs/q184/INPUT_SHA256SUMS`。

Q173 旧账来自原终包 `ca58343163c3c83b54c37fcbfa0bfdccf06c3c5d4e396812bef52d50a5461d17` 的六个原始表／报告，均通过其原清单中的哈希；原 Q173 清单亦随附。T3 FINAL（`9e716147c23ff6600aa1ebff55fc7916d4d12cbec3d343f44b84354e2b2ebb29`）与 Q177 终包（`b9687598b24cc4b8e0338be41d8982b84b7ed6c75d1d5214f3321752ade9351b`）保持不变。本件不重新打包两个大终包。局部回放所用 m2_first.py、zrd4.py、Q159-A00 来自原 Q162 交件 `dd91b2004fbe246e8fb1f925e3560e3a5e45bd6806914ec6816ace3f563ec959`，逐一按原 pin 核验。所有新增文件在冻结输入目录之外。

重跑命令（本地 CPython 3.13.5，标准库，WEB OFF）：

```sh
sha256sum -c INPUT_SHA256SUMS
python3 -I -S -B recalc.py
sha256sum -c SHA256SUMS
```

`recalc.py` 两次调用原 mk_v10.py，在临时目录重建，均与冻结 v10 逐字相同。将新 If 解包、去除模块说明文字后，v9/v10 整个模块的可执行 AST 一致；36 个顶层函数中仅 relation_basis 的 AST 改变。diff 的增删行也一致（文件名／时间戳不作为代码差异）。脚本不运行 RUN178.sh，不强行导入缺依赖的整链。

## 2. 默认入口的 D_red 精确消除

实际路径（v10 行号）：`sample:620 -> handle:567/592 -> chain:514-515 -> _chain:519-522 -> relation_basis:340-345 -> gate:346 -> return R:349`。源码 L346 原文为 `if os.environ.get('PT019_DIAG_PW') == '1':`。变量未设时查询返回 None，与字符串 `1` 不相等。因此 L347、348 不执行；本地 `reduced_relations` L322–335 的初始整数核、while、末尾验证／排序均不执行。AST 中对这一局部名称的直接调用仅 L347；另一调用 `relation_basis` 来自 zr_stress L742，经过同一门。默认仍执行冻结 Z.relation_basis 和 BASIS rank 计数 L345。r=2（stress）走 L350–351，不查询该门。handle dim3 直接进入 rank2；dim4 L571–589 固定单删后直接 certify2，不进入高秩关系链。edge L703、e0 L673–683 不调用本地 reduced_relations。`sample-signed` 关闭 USE_ZR，不等于打开 PW 门，另列非默认驱动费用。

门的有效条件是**每次查询时**变量未设或不等于字符串 `1`。若运行中由外部改变环境，不能无条件沿用默认账。显式 `PT019_DIAG_PW=1` 恢复旧诊断；v8/v9 无此门，按原调用计费。v10 新查询与比较本身不免费。

令 d=dim L；H=访问的高秩层数；F=已经完成的下降数；Z=是否 ZR 成功（0/1）；E=是否到达 rank2 端点（0/1）；T=是否 table（0/1）。在 USE_ZR=True 的成功域，H=F+Z，E=1-Z，T≤E；d4 取 H=F=Z=0,E=1。d1 至多高秩4、3各一次；d2 至多高秩3一次；d3/4 无高秩。d5 不属于 CL6 非零速度的有效 lift 分类：五维空间的非零 u 的正交空间维数至多4；冻结 handle 不显式拒绝 d5，故登记为 N/A 而非成功成本0。

| d | 旧/显式开启 D_red 最大调用数 | v10 默认 | 新门最大查询数 | 仍执行 fail_check/额外 lll34 最大次数 |
|---:|---:|---:|---:|---:|
| 1 | 2 | 0 | 2 | 2 |
| 2 | 1 | 0 | 1 | 1 |
| 3 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | N/A | N/A | N/A | N/A |

`success_routes.tsv` 展开 11 条成功控制流组合（含 LR2/table 互斥；非自然可达证明），`diag_dim_counts.tsv` 给各指标的独立最大次数。逐项最大值未必能同时实现，不把它们当一次实际回放。

## 3. 仍在执行的诊断：只删 D1，不删 fail_check

**重点：** v10 L533 在每次真正 ZR 失败后仍调用 `fail_check` L448–466。L456 运行额外 `lll34`（包含独立的 K2 和 LLL/Lagrange 形式迭代）；L457 再运行 `zr_readout`；L450/456 执行 signed_conditions；L452/459 执行 rel_valid（后一处有短路）；L454 与 L546 分别执行冻结 failure_ok。后者是必须保留的 L146 守卫，前者是记录站；各有费用。L450 的 bound_ok 返回的 bi 经 L538 控制失败拒绝，不是可删除诊断。L459–461 的 same_b1/same_basis 是另一套 sandbox 比较，绝不等同已跳过的 L348 BASIS 比较。

`diagnostic_ledger.tsv` 51 行逐站列定位、执行次数、归属（core/outer/diag，混合站点注明）、操作、位长、参数成本及旧账归属。`helper_costs.tsv` 15 行给 GSO、signed_conditions、rel_valid、bound_ok、额外 LLL34、ZR、failure_ok 及闭整数验收的局部计数。它们为解释账位的候选子表，**不是可以与 Q173 每行无条件叠加的全新总和**。保留原价的同一次执行不应再次累计；不同执行站不能免费。未确定原预留是否完全覆盖的站点放进剩余参数，不擅自作负扣。

计价沿 Q159 的学校算法模型和 Q173 的 Φ_V2：A(s)=s，M(s)=D(s)=s²，G(s)=s³，Φ(s)=32s³+116s²+148s+64。这些是抽象计价权重，不等于实际 CPython 运行指令。`beta` 是对相应有理运算各保存操作数及其原始宽度前提的上界参数，G6 连续传播仍 OPEN；Φ 负责内部未约分暂态。h_R/h_B 为关系基/额外基的整数位长，ell=bitlen(L)，xw=坐标位长，a=矩阵元素位长，w=原始速度位长，certwidth=证书整数位长。c 为本次累积计数器递增前的最大幅值位长，递增后至多 c+1；随调用总数变化，不能直接认为只取决于单个 b。`e_env` 为环境查询实现参数（默认无值，仍需键查找）；其他 EnvGet/DictRW/Record/Format/IO/Refs/Rank/Float 等保留实际实现成本参数。点积的通用整数计价：长度 m、两因子最大位长 s，最多 m 乘、m 加，累积位长至多 2s+ceil(log2 m)；用该位长计加。Dot5 是5个长度 r−1 点积，Dot1 为长度 r；GCDvec 至多 r−1 次两元 gcd，初值处理及比较另列。没有从冻结调用代码推断 CPython 容器哈希探测、打印或排序的固定指令常数。

闭整数验收（仅外层明确的 L159/L254/冻结 m2_first:197–198；F5/A49 核心内的验收继续按旧账，不在这里重复）成功时每五个速度最多 15 乘、10 模、5 减、12 比较。取 Hc=2max(w,certwidth)+3，统一费用 25Hc²+17Hc；F5 原 v 的 abs 多至10次，另计，使用自己的 Hc5。`M.ok_closed` 每成功 handle 两个主站；`check6` d1–3 两站、d4一站。sandbox 成功可能再执行 M.ok_closed（最多 F 次）。F5 原 v 的闭算式仅用于 CHK5/F5TAB 记录，但实际执行，不能删除。所有这些与原 Q173 的对应核心、包装、诊断成本行保留，不能因 D1 删除。

默认高秩/秩二路径上仍有 BASIS、STATS、L146CHK、ADAPT、CHK5、CHK 的计数器；每个成功 handle 的计数器递增总上界 d1/2/3/4 分别 27/17/7/6（不含进程级 driver 汇总，不含已关闭 L348）。日志 append 上界 3/2/1/1，F5 次数 3/2/1/1。dim4 L581 多一次 rank_exact(A)，若 Q137_R12TSV 有值 L585–586 再执行一次；L587–588 重算 K1 的范数表达式（6乘5加1除），再格式化。即使没有 TSV 文件，L581、587 的工作仍发生。`RUN178.sh` 为回放设置五个 TSV 环境变量，故其实际 I/O 不等于默认无输出变量的 handle 成本。module init/atexit 与 sample/stress 汇总/打印按进程或记录数计，不按每次 handle 复乘。

## 4. Q173 → v10 限定增量（dim1–5）

旧 Q173 `diagnostic_caps.tsv` 中三行：d1/r4、d1/r3、d2/r3。旧 `residuals.tsv` 的 reduced_relations 项**不是**旧 `P6_acc` 多项式的一部分，故不从已计系数减一个虚构的多项式。`removed_dred.tsv` 逐字保留旧 h0、pass cap、每轮及初末成本。v10 默认执行次数0，则这三行对应剩余项归零；显式开启或旧版恢复旧条件账，额外比较/容器未有预留之处照计。

`route_components.tsv` 中四个 CL6 族的精确有理系数分别重加总，另计算四族逐系数最大；与旧 `total_candidates.tsv` 的25个精确系数完全一致。`retained_q173.tsv` 保留全部三条 `fail_check extra LLL/ZR + validation` 旧系数，另列四族 P6_acc 旧系数。新门费用最多 H·Cgate；Cgate=EnvGet+StrEq，未给定底层单位成本，不伪造数值。其他已计系数的**账面 D1 变化**是 (0,0,0,0,0)，并不是宣称整个 v10 新旧成本相同。显式 delta 见 `cl6_v10_delta.tsv`。

用 D_d 表示旧版三个 residual 站按族求和，用 R_d 表示仍未入账的 G6、日志、计数、运行时和其他缺项，使用相同入口、同一计价口径时，版本限定的账式为：

- v8/v9：P173_acc,d + D_d + R_d（v9 的 V1/V2/V3 绑定另计）；
- v10 默认：P173_acc,d + 0·D_d + H·Cgate + R_d,v10；
- v10 显式开启：P173_acc,d + D_d + H·Cgate + R_d,v10,on。

这里 R_d,v10 含仍未覆盖的 V1/V2/V3 版本变化及实际实现费用，不是已闭合的多项式。以上为差额记账模板，不是无条件总界；dim5 为 N/A。所有 `P173_acc` 保留原条件，尤其 G6、成功域和高度依赖。

## 5. 独立回放与收据界线

本轮实际完成 **648 条局部精确函数回放**：固定种子184，54 个坐标（秩2/3/4 各18，含带号、零分量及5/16/32/64位随机分量），两个版本，6 个环境值（未设、空、0、1、true、01）。从已核哈希源 AST 抽取实际 `relation_basis/reduced_relations`、`m2_first.int_kernel/rank_exact` 和 `zrd4.relation_basis` 及其 LLL/Lagrange/GSO 依赖；用 v10 L181 的精确 dot 代替缺件 chain6.C.dot，提供数学常量及模拟环境映射。没有改写被测函数逻辑；计数包装只记录进入 reduced_relations 的实际次数。所有返回 R 与独立调用的冻结精确关系基一致。默认 v10 54 条中36条高秩，诊断函数实际调用0；开启 `1` 时36次，v9 任一环境下36次。648条均通过；实际执行诊断函数总252次。这是局部函数级 TEST，不是完整 frozen module import、自然 lift 可达性或完整 CL6 dispatch。

Hesper 的 OUT-DIFF 五行对照，经剔除 same b1/same basis 两个字段后完全相同；由 rank4+rank3 计数推得旧版五个运行共有6,902次 reduced_relations（35+31+36+800+6000），两字段在新收据均为0。rc.txt 7个rc均为0，OUT.sha256有30条合法摘要记录。收据仅证明送达文本的内容可核，不独立证明未到件的 OUT 原文件或两个运行目录逐字一致。RUN178.sh 没有显式 unset PT019_DIAG_PW；因此外部复现须记录环境，建议在 shell 中先 `unset PT019_DIAG_PW`，并保留两次实际输出及清单。本轮完整链重跑数0。

## 6. 首个差异及 GAP

第一处可执行差异 v9 L343–344 → v10 L346–348：新环境门跳过诊断函数及其比较；首个未知的新增计价是 L346 的实际环境查询/比较实现。原文件的全链独立运行首个阻塞在 L108–109 的冻结树检查，尤其缺 q052/chain6.py 及整套加载树。局部回放不能替代。`gaps.tsv` 给9个明确缺口。

重要版本约束：Q173 使用 v8；v10 是从 v9 生成，不可把 D1 差额当作已重价的 v8→v10 全部差异。v9 V1 将高秩 L302 精确有理排序替代旧浮点角序，须另核实际 Fraction 暂态与排序成本；V2 的格式化／浮点安全助手及 V3 的 assert 开关也仍计。**v10 L105 pin 仍为旧 umn.py (`e1e0daeb…`)**，L274 的秩二角序并未使用 umn_v2。L587–588 的原始十进制格式化、非默认 sample-signed L544–545 的原始格式化／float 及冻结 failure_ok 的 float ratio 仍是实际运行域问题。此处不推断这些问题在完整链可达，也不宣告全部 FP-ORDER 关闭。

结论：Q184 交代卡所限的默认 D_red 局部调用消除已完成源码绑定及独立局部 TEST；建议 A00 依 v10 默认条件更新该**指定剩余项**。剩余费用仍按表内归属及条件登记，Q173/Q177 的其他 OPEN 不变。Hesper 的全局对账表由其自行处理。本段落盘、报 SHA 后停。
