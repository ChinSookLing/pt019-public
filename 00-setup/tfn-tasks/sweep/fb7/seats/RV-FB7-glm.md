GLM · 靛藍

## 逐行审读（§1 一览表）

| 行 | 裁定 | 一行理由 |
|---|---|---|
| §2 反例 $q^*=N^{e+1}>\max V$，$\nu<2N$ | **TEST**（$N=3$ Lean；一般 $N$ 纸面成立） | 命题 2.1 的圆周鸽笼与命题 2.2 的整除推导逐步核对无误，见重点 1。 |
| §2 本原化 `primitive_lift` | **TEST** | `fold_mul` 与 `Nat.le_of_mul_le_mul_left` 的用法正确，Hesper 重放 rc=0，语句与正文“既不丢解也不添解”一致。 |
| §3 $\nu\le L_{\rm tot}+2$ | **TEST**（纸面） | $\operatorname{lcm}(1..x)\mid\prod V$ 与积分引理两步都对，偶数 $x$ 用 $x-1$ 的退化处理正确，见重点 2。 |
| §4 引理 Q、定理 QT、命题 4.3 | **TEST**（纸面） | 正交关系、素数计数、下界的 $\operatorname{lcm}$ 整除论证均成立，见重点 3。 |
| §5 定理 R5-d（$q/40$、多项式界） | **TEST**（条件式：依赖 FB-3 定理 R5 的七步） | 内部算术与计数全部复核通过；“多项式”成立因 $\log$ 被线性项吸收；条件性已在正文自认。 |
| §6 定理 RT-d | **TEST**（条件式：$y^*$ 存在是前提） | Fejér 上界 $\tau=\frac1{4(K+1)\rho^2}$、盒外权重 $\le d\tau$、盒内余量 $dH\rho=\varepsilon$ 三步都对；正文已自限为“转移”，不主张可解性，合规。 |
| §8 GAP-C | **GAP** | 缺口定位正确：非紧分支的存在性部分与 WHY 在低表上的缺口同一处，本轮未缩小，正文 §11 已如实自认。 |
| §10 弱版（本原）$\Rightarrow$ D12a | **TEST** | 成本 $\le NB^2$ 次单行检查、第 0 步 gcd 多项式、跳过 $q\mid v_i$ 合法，见重点 6；固定 $N$ 的 ILP 想法正确地标为 IDEA。 |

## 六个重点

**1. §2 反例与 primitive_lift。** 命题 2.1：安全 $\Rightarrow$ $N$ 个点两两距离 $\ge\frac1N$ $\Rightarrow$ $N$ 段弧每段 $\ge\frac1N$ 且总和为 1 $\Rightarrow$ 全部取等 $\Rightarrow$ $t\equiv k/N$；$\gcd(k,N)>1$ 时第 $N/g$ 行落在整数上，反向直接验算——纸面鸽笼完整。命题 2.2：$q\mid N^{e+1}a$，最简迫使 $q\mid N^{e+1}$；写 $q=N^{e+1}/m$ 后条件化为 $am\equiv k\pmod N$，$\gcd(k,N)=1$ 与 $m\mid N^{e+1}$ 合起来确实强制 $m=1$（$m$ 的素因子全在 $N$ 中）。$\nu<2N$：$(N,2N)$ 中的素数（Bertrand）不整除任何行，$\nu\le$ 该素数。一般 $N$ 部分为纸面，正文未冒充 Lean，标注诚实。Hesper 抽核的 $(3,1)\to9$、$(3,2)\to27$、$(4,1)\to16$、$(5,1)\to25$ 与 $N^{e+1}$ 全部一致。**TEST。**

**2. §3 $\nu\le L_{\rm tot}+2$。** 链条：$2..x$ 各整除某行 $\Rightarrow$ 每个素数幂 $\le x$ 整除某行 $\Rightarrow$ 两两互素的素数幂之积（即 $\operatorname{lcm}(1..x)$）整除 $\prod V<2^{L_{\rm tot}}$。引理：奇数 $x=2m+1$ 时 $I_m$ 分母取自 $m+1..2m+1$、$I_m\le4^{-m}$，得 $\operatorname{lcm}\ge4^m=2^{x-1}$；偶数 $x$ 退化为 $2^{x-2}$——与所述界一致。于是 $x-2<L_{\rm tot}$，$x\le L_{\rm tot}+1$，$\nu=x+1\le L_{\rm tot}+2$。无隐藏前提（行非零保证 $\prod V<2^{L_{\rm tot}}$）。需要积分，不在 Lean 核心库能力内，标纸面正确。**TEST。**

**3. §4 定理 QT 与命题 4.3。** 引理 Q 是标准正交关系，对负频率同样成立。QT：$\psi\le\mathbf 1_{S_V}$ 逐点 $\Rightarrow$ 格点和 $\le$ 通过计数；平均 $=c_0>0$；前 $E+1$ 个素数中至多 $E$ 个整除频率，故必有一个可用，$q^*\le p_{E+1}$；$E\le\operatorname{bits}$ 因 $f$ 的素因子个数 $\le\log_2 f$。素数界：$\pi(x)\ge(x-3)/\log_2x$，取 $x=2m\log_2m+3$，$m\ge6$ 时 $x\le m^2$（$m=6$：$34\le36$，成立且随 $m$ 扩大），故 $\pi(x)\ge m$。命题 4.3：$2\le q<q^*$ 时无通过分子（非最简化简后分母更小仍 $<q^*$，整数点必不安全），格点平均 $\le0<c_0$ 与引理 Q 矛盾 $\Rightarrow$ $q$ 整除某非零频率；对每个素数幂 $p^a\Vert\operatorname{lcm}(1..q^*-1)$ 找到承载它的频率，按素数分别取最大 $p$-赋值，得 $\operatorname{lcm}\mid\prod_{f>0}f$——不同 $q$ 用不同频率不影响论证。$\operatorname{bits}\ge\log_2\operatorname{lcm}\ge q^*-3$。隐藏前提检查：$\Phi\subset\mathbb Z$（引理 Q 所必需，定义已含）、$\Phi$ 有限、$q\ge2$，均显式。紧表无证书的论证（$S_V$ 有限 $\Rightarrow$ 连续 $\psi\le0$ 处处 $\Rightarrow c_0\le0$）正确。**TEST。**

**4. §5 定理 R5-d。** 定义明确：至多 5 行、$0<|k_i|\le K_N=10^6N^2$ 的整数组合恒非零。逐项核对：第 2 步频率恰为 $\mathcal D$ 中元素，$q$ 避开后只剩 $k=0$，需组合非零——由假设保证，无缺口。第 4 步格点计数：坏残基数 $g_i(2\lceil q/(Ng_i)\rceil-1)\le\frac{2q}N+g_i$；由 $kv_i\in\mathcal D$（单行）得 $q/g_i>K$ 即 $g_i<q/K$，故 $S_1^{\rm 格}\le np+n/K$。第 5 步算术：$\frac1{15}-0.0375-10^{-6}\approx0.02917>\frac1{40}=0.025$，成立。计数界 $n^5(2K)^5/200<1.6\times10^{29}N^{15}$ 复核无误。“多项式”声明成立：$\log_2(E+1)\le 15\log_2N+\log_2\ell+c\le 15N+\ell+c$，被线性项吸收。找反例：压力表确实全被短关系排除（V8 的 $2+7=9$、third″ 的系数 $<K_{12}$ 关系，正文已自证不适用）；定理实际约束 $q>K^5$ 的自认正确（$[0,q^{1/5}]^5$ 鸽笼给出被 $q$ 整除的组合，与 $q\nmid\mathcal D$ 矛盾）。未找到反例；第 1、3、5 步的逐点不等式与 $Q_N$、$E_{\rm FB3}$ 的数值依赖 FB-3 定理 R5，本卡无法独立复核，故为条件式。**TEST（条件式）。**

**5. §8 GAP 与绕圈检查。** GAP-C 的非紧分支：由 QT，证书存在 $\Rightarrow$ 弱版 $\Rightarrow$ WHY，故其存在性部分强度 $\ge$ WHY，在低表上与 WHY 的缺口确为同一处——正文 §11 已自认“对没证的部分：是（换名）”，没有把换名当进展；真正的新增（QT、4.3 的双向夹逼、证书必须“认得”死模的硬约束，如 KEY-41 的 $9,10,14,\dots$）不在 WHY 原句内，是实质新蕴含。绕圈检查：QT、R5-d、RT-d 中分子 $a$ 一律对全体剩余类取平均得存在性，$q$ 由输入算出的 $\mathcal D$ 决定而非固定菜单，不构成“单一预定选择对所有行同时有效”；RT-d 的 $y^*$ 是固定选择，正文已按 G2 自行标出且只作转移使用，未用它推出任何表可解。**GAP（定位正确，无虚报进展，无绕圈违规）。**

**6. §10 成本推导。** 第 0 步 gcd 为多项式；跳过 $q\mid v_i$ 的模合法（此时 $r_i=0$ 必败）；每个 $q\le B$ 至多 $n+n\lfloor q/2\rfloor$ 次单行检查，求和 $\le nB+nB^2/2\le NB^2$，每次检查是 $\ell$ 位数乘 $<B$ 的数再对 $<B$ 取模，位复杂多项式；$a\le q/2$ 由折距对称性保证不漏解。故 $q^*(V/g)\le P(N,L)$ $\Rightarrow$ D12a，推导成立。输出分母 $q\cdot g$ 数值大但位长多项式，与 §2 的反例不冲突。固定 $N$ 的整数规划路线“凭记忆、未查证”，标 IDEA 合规。**TEST。**

## 总评

FB-7 的自我标注与实物一致：反例、$\nu$ 界、QT/4.3 是可核对的新结果；R5-d、RT-d 的条件性全部显式；GAP-C 未被包装成进展。未发现对正文任何主张的反例。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账

**总计：TEST 7（其中 §5、§6 两条为条件式 TEST）· GAP 1（§8，与正文自认一致）· COUNTEREXAMPLE 0 · IDEA 2（R5′ 搬格点、固定 $N$ ILP，正文已自标）。**