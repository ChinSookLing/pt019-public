# PT019-Q199 · S2D · g2cl7 A77 最终分段审计

**TEST／条件候选 · WEB OFF · TF OPEN。** 按 Q199 老规矩，本轮完成 S2 的最后77个 A 类站，只核 Qwen Q206 与冻结源码，原24站沿用 S2B，未启动 S3、S4、Q207 或 T6。A268 是本席原分类，仍属作者自检；A00 保留裁签权。冻结件、原分类及 P6/P7 总系数均未改。

## 1. 输入与集合

S2C ZIP SHA `baaf10e0a158c299b848b6d0d777858847e8511c3e55638777e9af97c5eae135`，Q166 CP06 `d328a31e69620892a96dec560e6b925198875d17cbd751efe3524d25b61afa1c`，Q173 CP04 `ca58343163c3c83b54c37fcbfa0bfdccf06c3c5d4e396812bef52d50a5461d17`，均逐项核验各自原 manifest。S2C 内嵌 S2B/S2A/S1 与 Q190 CP2 也复核清单；Q199 pack 由 S1 manifest 钉住，未宣称私库缺件已补全。共376条输入检查（含重复嵌套、外包钉和跨包源件匹配）。g2cl7、g7、chain6、zrd4、m2_first、g1 均由冻结包读取；源码定位按实际 AST span/stable site_id，而非物理 TSV 行号。Q206 收件 SHA `1b45b545a273bed9a86c44932a39b8ee581f8e6cc74373d6ebc544a0257de0ba`，只认证收件字节，未认证外部会话原件。用户补传的同名 (1) 文件与该字节相同，不重复入包。

Q206 101站分类集合精确对应 A268 中全部 g2cl7 站。实际收到72条逐站明细，4.3/4.4 的29条缺失；总表的分类是 Qwen 的，缺失29条的细算为 GPT-C 独立源码审计，不补造 Qwen 原文。24条属 S2B，48条有本次 Qwen 明细，29条本地补核，故 24+48+29=101，且本轮新审77。`q206_set_reconciliation.tsv`、`missing_qwen_detail.tsv`、`previous_24_crosscheck.tsv` 分别给来源、缺行和复用记录。

| S2D 归属 | 站数 |
|---|---:|
| 原算术槽条件覆盖 | 49 |
| 调用边界，callee 单列 | 8 |
| 控制预留，待全局分配 | 10 |
| 诊断数字剩余 | 7 |
| 常量模型 | 3 |
| 合计 | 77 |

A268 = 40(S2A) + 55(S2B) + 96(S2C) + 77(S2D)，集合互斥且完整；`A268_completion.tsv` 是覆盖表，不是关闭表。101/101 源码、站集合和冻结实测汇总次数相符。231条逐组条件访问上界检查通过。Q206 新发现按下述处理。

## 2. UMN-r7，四个 NEW 站的实际槽位

Qwen 三个结构收紧成立于合法满秩 r>=3 的入口：第一对独立行定义平面，至少一行在平面外，故 |inP|<=5；这对行都在 inP 内且方向不同，去重后至少两条线；L64 首元素短路，所以每层最多4次叉积去重计算。此处不推出浮点角序正确。L56 每次 coords 最多 C(r,2) 次行列式试探，L57 找到首个非零 D 后只计算两个分子、两个 F 构造；h=2a+1。L60 每行最多3次 Fraction 比较，L61 四次符号乘（两次用于转换、两次保存），最多45个 Fraction 逻辑算术槽；L64 4*(2乘+1减+1比较)=16槽，统一 4h+4 实参宽。两个 -1 索引与符号字面量经本机 CPython 3.13.5 字节码核查为 LOAD_CONST，不另计动态整数取负。转换和排序仍另列模型项。

关键：Q173 `recalc.py:248-259` 的 pre7 已明确包含 tau 搜索、幂、核基项乘加、每次试探 dot、最终 dot 与守卫（原 Q160 `bc160.py:192-211` 同有 tau_loop）。设 T=6(r-2)，I=T+1。Qwen 指出的按列重算是正确的：

| r | I | sum 调用 | 幂站／核项乘站 | 抽象幂乘法数 | 搜索 dot 上界 |
|---:|---:|---:|---:|---:|---:|
| 5 |19|95|380|285|114|
| 4 |13|52|156|52|78|
| 3 |7|21|42|0|42|

每列 r-1 项、初始0亦计一次加。q=0,1 的抽象幂求值不需整数乘，q=2需1乘，q=3需2乘；按指数逐列重算的总乘数不超过原来 I*r*(r-1) 个抽象 M 槽。实际 CPython pow 实现不由此签署。dim1/2/3 的幂站上界578/198/42，sum 为168/73/21。核高 u_E 沿 Q173 K2 旧条件界，幂高度为 bitlen(T^(r-2))，坐标绝对求和给 w_tight <= u_E + bitlen(T^(r-2)) + ceil(log2(r-1))；六个高秩层全部 <= 原 W。V 采用原 Q173 a+W+ceil(log2 r)+1。

原子池：`I*r*(r-1)*(M(W,W)+A(W)) + I*r*(r-1)*M(W,W) + (T+2)*dots(6,r,a,W)+100*A(V)`。本轮把真实乘加、抽象幂和试探/最终 dot 分开，pair abs/eq 守卫另3 A(V)。dots 已含每行比较上界。六层余额逐系数非负。Qwen NEW 295/296/297/299 改 OLD_SLOT_CONDITIONAL，**不是净新增**；298/301 callee dot 不免费、也不重复；292–294 小控制槽待全局分配。`tau_search.tsv` 与 `subpool_coverage.tsv` 给精确数值及全部余量。前置 rank/K2 旧费用整体保留，未宣称其实现级 G6 已关闭。

## 3. 中心安全、C3、ZR 失败守卫

原 Q173 `pre7`、`after7`、`comp_c3`、`ZR closure + failure checks` 六层共24个旧行逐系数复现，54个不交叉子池核对通过。C3 的六个总行保留原值，仅明确复核矩阵乘子槽，其余 callee 不冒称全原语闭合。

`after7` 用原 D0=2V+65、H=a+W+D0+ceil(log2 r)+12、B_c=4H。theta 各分量和 dot 项共享恢复时间分母；乘项分子 <= D0+W+a 位，部分和再增 ceil(log2 r)，所以不能把 L77 的比较实参误缩成 rho 位宽。nrm proper Fraction 分母仍可能大；减1/7的分母可增长7倍。S2B 已分配 24Phi(B_c) 给中心 nrm，保留该分配；余下 r+1+6(2r+4) 个逻辑 Fraction 槽含 dot 的 r乘+r加、rho*norm、右侧减、比较、F(1,7)。L76/L77 各重算6个 row sum，分别算 abs 与 sum（24r A(H)），max 五次比较与42L乘另计。总候选 <= 原 after7，未挪用原 W6 外层的 nrm 或其它分支。

C3 失败后的矩阵生成 6(r-1) 个 sum，各 r乘+r加。按 CP02 成功失败守卫的 b1 与 B 高度，以及 Q160 `comp_c3` 的 Lmu_b 原子池，六层均覆盖。C3 后 gcd(x') 必须用下一层 k_next，不得沿用旧 k 或 table 的 k。失败侧 n2(b1) 的 r平方+r加，r=5/4/3 的3/4/2次 Fraction 算术、一次比较、gcd(b1)、正交点积、gcd(x')及数字守卫在独立原 guardpool `100Phi(4Z+10)+4rG(k)+dots(6,r,a,k)` 复核，余额非负；不借用 ZR 成功的四闭验收槽。额外2rankcost预留保留原数，不拿来当已实现绑定。浮点 sqrt、诊断累加/日志、rank/solve 全部暂态、内核与 LLL/GSO/ZR 逐原语及底层实现仍 OPEN。站319 Q201 绑定与次数沿签署，秩五 k 独立；不泛用 7a+7 或 TR 到其它形状/实现。

## 4. ZR 提前返回：事件漏登，不等于算术净漏项

Qwen 正确指出 g2cl7 L101 的提前返回验收必须登记。旧 R7 专表不包含 ZR early hit 是其范围所限，不能用该表证明整个 P7 没有此费用。Q173 的每层 `ZR closure + failure checks` 本来就含 `closed(6,4Z+10,w,4)`，四个保守闭验收槽，另有独立失败检查及秩预留。

逐执行事件重算（乘、模、减、比较）：

- L101 -> L91 -> d4.ok：18、12、6、14（含 0<a<D）。
- L91 严格 all：18、12、6、12（不重做 0<a<D）。故 accept_strict 合计36、24、12、26，与 Qwen 一致。
- dispatch L55：18、12、6、14。
- dispatch L56-57 minsafe/eq：13、12、6、12。

故成功整条 ZR 终端检查合计 67乘+48模+24减+52比较 = 115个 M +76个 A。不能再加 rank2 L118（互斥，S2C 已对账）。取旧宽 Hcl=(4Z+10)+w+6，四闭验收旧池 120M(Hcl,Hcl)+136A(Hcl) 已覆盖。进一步独立作证书分母宽度候选：设 LR 为原 Q160 关系向量高度的 log2 上包络；Cramer 的 theta_k 有共同分母 det J，|det J|<= (r-1)! 2^((r-1)LR)；theta0 分母 D0；候选 s 的分母可取 det J*D0*(x_i±x_j)，或相应非零 x_i。thk+s*x、整数 y 点积及 mod1 不扩大共同分母，故 q_new <= (r-1)LR+ceil(log2((r-1)!))+D0+k+3 位。用有理系数运算验证六层 q_new <= 4Z+10（逐系数）。这是继承关系向量和中心高度的条件界，不替代全链 G6 暂态证明。六个成功池和六个失败池各自余额非负。`closure_event_ledger.tsv` 补执行事件；`zr_early_acceptance.tsv` 给精确系数。结论：**补事件、保留原费用；在原条件成立时净新增0。**

冻结 Q190 三个自然族共17个 dispatch 记录，31个高秩访问=28次失败+3次 ZR3 提前命中，14个秩二端点。站327/334 各3次，361为14次，与事件吻合。实际重新执行冻结 ok、accept_strict、minsafe 三个已录 ZR 证书全部通过，另外 `[1,2,3,4,5,6],a=1,D=7` 验证闭真而严格假（仅 helper 测试）。没有重跑其完整 dispatch。

## 5. 新实证：g2cl7 高秩浮点角序局部反例

Qwen 的 FP-ORDER 指认有效，且不等同于 umn.py L14 的秩二问题。S1 已登记入口，现补三个真实冻结函数的局部失败样例。令 Q=2^e，e=55,60,100：

```
A = [[1,0,0],[0,1,0],[Q,1,0],[Q+1,1,0],[0,0,1],[1,0,1]]
x = [1,2,2*Q]
u = [1,2,Q+2,Q+3,2*Q,2*Q+1]
```

实际冻结 `DOM.check_Ax(u,A,x,3,...,True)` 通过，rank3、非零行、严格正增速度、原始 x/u 及 u=Ax 成立。首两行定义 xy 平面。精确方向有 1/(Q+1)<1/Q，但 `float(F(Q)) == float(F(Q+1))`，两 atan2 角逐位相同（hex 在表）。tuple 排序以行号解并列，先取 [Q,1,0]，遂 m=[Q+1,1,0] 正好等于另一行；冻结 L67 `assert all(rk([m,A[k]])==2...)` 实际失败。精确顺序先选 [Q+1,1,0]，m=[Q+2,1,0]，与六行均不平行，已用精确 rank 检查。三例均复现，`fp_order_local_counterexamples.tsv` 记录完整 A,x,u,角值及断言位置。

**仅局部合法入口失败 TEST，不声称自然 CL7 dispatch 反例。** 未验证 E7/not-(d)、真实 lifts/kernel 产生这组 A 或 C3 自然可达；也未运行后续 selector。建议 Hesper 另列高秩 g2cl7 FP-ORDER，修复候选为精确半平面+叉积排序（另发卡、版本和回归验证），不能仅靠 umn_v2 的秩二修复宣布此处关闭。本轮没有改冻结代码。

另12个小矩阵（rank3/4/5 各4）实调冻结 UMN-r7、W6 与 pinned selector 直接绑定，通过 exact centre safety、tau<=T，皆 tau=1；并非最坏搜索实测，也不是完整加载器或自然 dispatch。只作局部 TEST。环境 CPython 3.13.5、fractions.py SHA `58f7750133f2e23999ba3f634d1b14edfec6dc48bf8bb00a9911262cd7198f63`，断言启用。

## 6. 交接与残余

`open_register.tsv` 保留 Q206 八项逐项处理及站410/407/T6。特别是 actual pow/gcd/Fraction C 模型、角序自然可达、容器/排序、全局控制余额、诊断历史计数与日志、G6 callee 连续暂态均未关闭。四 NEW 站归旧槽，不宣称 B/C/D 原状态减少，也不将268个 A 类审计当作 PROOF。未合成 P6/P7 新多项式。完整 dispatch 新回放0次。

重跑（同一解释器、无网络、无安装包）：

```
sha256sum -c SHA256SUMS
python3 -I -S -B recalc.py /tmp/s2d-run1
python3 -I -S -B recalc.py /tmp/s2d-run2
diff -r result /tmp/s2d-run1
diff -r /tmp/s2d-run1 /tmp/s2d-run2
```

S2 的 A268 站集审计完毕，交非作者复核及 A00 裁定。按 next 规程停在本 checkpoint；不自动启动 S3 或 S4，不上墙、不改台账。
