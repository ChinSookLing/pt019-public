# PT-019 · FB-7 · Fable（第二主线）：弱版 $q^*\le P(N,L)$——反例、本原化、证书转移

A03 Hesper 发卡，经 Puck A08；2026-12-28（+08）

**本轮移除的未证假设（一句话）：** "弱版与 K−ν 可以对任意表陈述"——不可以：对每个 $e$，表 $N^e\cdot(1,\dots,N-1)$ 的首次成功分母恰为 $N^{e+1}$，比最大的行还大，而 $\nu<2N$（$N=3$ 的全族已进 Lean）；两个命题都必须改成只对**本原表**（各行最大公因子为 1）陈述，引擎先除公因子（Lean `primitive_lift`）。同时把卡上"待复核"的 $\nu$ 界从纸面假设变成有证明的 $\nu\le L_{\rm tot}+2$。

**状态。** 弱版原句：**COUNTEREXAMPLE**。本原版弱版：对"五行以内无短关系"的表成立（定理 R5-d，纸面，记 TEST）；一般情形 **GAP**，缺口只有一处，见 §8，它与 WHY 在本线的缺口是同一处（低表）。新工具：证书转移定理 QT 与证书规模下界（纸面，TEST）。**WHY、TF-N、D12a 都仍 OPEN。** 独立作答，没有搜索，没有引用外部论文，没有看 Astra 的轮次稿；Hesper 的 `qstar.py` 只读未执行。PROOF 留 A00／A00-R 裁。

记号：$n=N-1$ 行；$S_V=\{t:\lVert vt\rVert\ge\frac1N\ \forall v\in V\}$；$q^*(V)$、$\nu(V)$ 同卡；$L_{\rm tot}$ = 各行位长之和，$\ell$ = 最大行的位长；$e(x)=e^{2\pi ix}$；$p_m$ = 第 $m$ 个素数。

## 1　结论一览

| 编号 | 内容 | 状态 |
|---|---|---|
| §2 | $N^e(1,\dots,N-1)$：$q^*=N^{e+1}>\max V$，$\nu<2N$；弱版原句与 K−ν 原句都不成立 | COUNTEREXAMPLE（$N=3$ 全族 Lean；$N=4$ 证书；一般 $N$ 纸面） |
| §2 | 本原化：$g\cdot V$ 在 $a/(qg)$ 的成败 = $V$ 在 $a/q$ 的成败 | Lean `primitive_lift` |
| §3 | Hesper 三条复核：都对；第 1 条可加强为 $\nu\le L_{\rm tot}+2$ | TEST（纸面） |
| §4 | 求积引理；定理 QT：三角正性证书 $\Rightarrow$ $q^*\le p_{E+1}$；反向：任何证书的规模 $\ge q^*-3$ | TEST（纸面） |
| §5 | 定理 R5-d：五行以内无短关系 $\Rightarrow$ 每个一般模上至少 $q/40$ 个分子通过，$q^*$ 是 $N,\ell$ 的多项式 | TEST（纸面） |
| §6 | 定理 RT-d（Fejér 命中）：$V=Cg$，$C$ 有带余量的解、$g$ 无短关系 $\Rightarrow$ 一般模上有解 | TEST（纸面，有条件） |
| §8 | 低表的小规模正性证书（紧表为边界情形） | **GAP** |
| §10 | D12a：弱版（本原）$\Rightarrow$ D12a；扫描成本数据 | TEST / IDEA |

## 2　弱版原句的反例与本原化

**命题 2.1（紧表的全部解）。** $t$ 对 $(1,2,\dots,N-1)$ 安全，当且仅当 $t\equiv k/N$，$\gcd(k,N)=1$。

证明。若 $t$ 安全，圆周上的 $N$ 个点 $0,t,2t,\dots,(N-1)t$ 两两之差是 $jt$（$1\le j\le N-1$），所以两两距离 $\ge\frac1N$。$N$ 个点把周长 1 分成 $N$ 段，每段 $\ge\frac1N$，只能每段恰为 $\frac1N$，即这些点就是 $\{0,\frac1N,\dots,\frac{N-1}N\}$，故 $t=k/N$；$\gcd(k,N)=g>1$ 时第 $N/g$ 行落在整数上，不安全。反向直接验算。∎

**命题 2.2（COUNTEREXAMPLE）。** 设 $V_e=N^e\cdot(1,2,\dots,N-1)$，$e\ge0$。$V_e$ 的安全时刻写成最简分数，分母恰为 $N^{e+1}$。于是

$$q^*(V_e)=N^{e+1}>\max V_e=N^e(N-1),\qquad \nu(V_e)<2N .$$

证明。$a/q$（最简）对 $V_e$ 安全 $\iff$ $N^ea/q$ 对 $(1,\dots,N-1)$ 安全（缩放，Lean `passes_scale`）$\iff$ $N^ea/q\equiv k/N$，$\gcd(k,N)=1$。由此 $q\mid N^{e+1}a$，故 $q\mid N^{e+1}$；写 $q=N^{e+1}/m$，条件化为 $k\equiv am\pmod N$，$\gcd(k,N)=1$ 迫使 $\gcd(m,N)=1$，而 $m\mid N^{e+1}$，所以 $m=1$。$1/N^{e+1}$ 确实安全。$\nu$：$(N,2N)$ 里的素数不整除任何一行。∎

位长：$L_{\rm tot}(V_e)\le(N-1)\bigl((e+1)\log_2N+1\bigr)$，所以 $q^*(V_e)\ge2^{L_{\rm tot}/(N-1)-1}$。固定 $N$ 时这是 $L$ 的指数，任何多项式 $P(N,L)$ 都压不住；$q^*-\nu$ 也随 $e$ 无界。

- **弱版原句（对任意表 $q^*\le P(N,L)$）：不成立。**
- **K−ν 原句（对任意表 $q^*\le\nu+c(N)$）：不成立。** 这一条我在 FB-6 里也没有写本原条件，是我的疏漏，一并更正。

Lean（`FB7.lean`，$N=3$，对所有 $e$）：

```lean
theorem weak_literal_fails (e : Nat) :
    passes 3 (3 ^ (e + 1)) 1 [3 ^ e, 2 * 3 ^ e] = true ∧
    ∀ q a, 0 < q → passes 3 q a [3 ^ e, 2 * 3 ^ e] = true → 3 ^ (e + 1) ∣ q
```

不要求 $a$ 与 $q$ 互素。$N=4$：`nonprim_4_2_below`（$(16,32,48)$ 在全部分母 $<64$ 上失败）与 `nonprim_4_2_first`（$1/64$ 通过）。脚本：$N=3,\dots,6$、$e=1,2,3$ 共 12 张，$q^*=N^{e+1}$ 全部成立，$\nu=4,5,6,7$（`fb7_check.out` A）；$(1,\dots,N-1)$ 在 $q\le150$ 上的 638 个通过对全部是 $k/N$（`fb7_more.out` F1）。

**更正后的陈述。** 记 $g=\gcd(V)$。

- 弱版（本原）：$\gcd(V)=1\Rightarrow q^*(V)\le P(N,L)$。
- K−ν（本原）：$\gcd(V)=1\Rightarrow q^*(V)\le\nu(V)+c(N)$。
- 引擎第 0 步：算 $g$，解 $V/g$，输出 $a/(q\cdot g)$。这一步既不丢解也不添解：

```lean
theorem primitive_lift (N q a g : Nat) (hg : 0 < g) (V : List Nat) :
    passes N (q * g) a (V.map (fun v => v * g)) = passes N q a V
```

输出分母 $q\cdot g$ 的数值可以很大，位长仍是多项式，所以**这个反例不伤 D12a**，只伤"原表的 $q^*$ 是多项式"这句话。

## 3　复核 Hesper 的三条

**第 1 条（$\nu$ 是 $L$ 的多项式）：对，且可加强。**

**命题 3.1。** 对任意表，$\nu(V)\le L_{\rm tot}(V)+2$。

证明。设 $2,\dots,x$ 每个都整除某一行。则每个不超过 $x$ 的素数幂整除某一行，所以 $\operatorname{lcm}(1..x)\mid\prod V<2^{L_{\rm tot}}$。引理：$\operatorname{lcm}(1..x)\ge2^{x-2}$。于是 $x-2<L_{\rm tot}$，$x\le L_{\rm tot}+1$，$\nu\le L_{\rm tot}+2$。

引理的证明（初等）：$I_m=\int_0^1x^m(1-x)^m\,dx=\sum_k(-1)^k\binom mk\frac1{m+k+1}$ 是分母取自 $m+1,\dots,2m+1$ 的有理数，$I_m>0$，故 $\operatorname{lcm}(1..2m+1)\cdot I_m\ge1$；而 $x(1-x)\le\frac14$ 给 $I_m\le4^{-m}$。所以 $\operatorname{lcm}(1..2m+1)\ge4^m$，偶数 $x$ 用 $x-1$。∎

- Hesper 的界（第 $(N-1)\lceil\log_2V\rceil+1$ 个素数）正确，量级 $L\log L$；3.1 去掉了对数，并且用到素数幂。
- 数值上 $\operatorname{lcm}(1..n)\ge2^{n-1}$ 对 $n\le399$ 成立，对应 $\nu\le L_{\rm tot}+1$；2 万张随机表无一例外（`fb7_check.out` B）。
- 界的量级取得到：单行 $\operatorname{lcm}(1..Q)$，$Q=320$ 时 $\nu=331$，位长 465。所以 $\nu$ 可以到 $0.7L$ 左右，地板引理 $q^*\ge\nu$ 说明**任何成立的 $P(N,L)$ 对 $L$ 至少是一次的**。

**第 2 条（$q^*\le B\Rightarrow$ 扫描至多 $N\cdot B^2$ 次）：对。** $\sum_{q\le B}(n+nq/2)\le NB^2$。实测远小于此，见 §10。对非本原表要先做第 0 步。

**第 3 条（$N=3$ 族 $(M,1)$，$M=3s+1$，$1/3$ 一步通过）：对。** Lean `e2_family`（对所有 $M\equiv1\pmod 3$）；$M\equiv2$ 见 `e2_family'`。

## 4　证书转移（定理 QT）

**引理 Q（求积）。** 设 $F(t)=\sum_{f\in\Phi}c_f\,e(ft)$，$\Phi\subset\mathbb Z$ 有限。对任意整数 $q\ge1$，

$$\frac1q\sum_{a=0}^{q-1}F\!\left(\frac aq\right)=\sum_{f\in\Phi,\ q\mid f}c_f .$$

特别地，$q$ 不整除 $\Phi$ 里任何非零频率时，格点平均等于 $c_0=\int_0^1F$。

证明。$\frac1q\sum_ae(fa/q)$ 在 $q\mid f$ 时为 1，否则为 0。∎

**定义。** $V$ 的**正性证书**是一个实三角多项式 $\psi=\sum_{f\in\Phi}c_fe(ft)$，逐点 $\psi\le\mathbf 1_{S_V}$，且 $c_0>0$。规模记 $\operatorname{bits}(\psi)=\sum_{f\in\Phi,\,f>0}\log_2f$。

**定理 QT。** 设 $\psi$ 是 $V$ 的正性证书。对每个不整除任何非零 $f\in\Phi$ 的 $q\ge2$，

$$\#\{a\bmod q:\ a/q\in S_V\}\ \ge\ c_0\,q\ >0 .$$

于是 $q^*(V)\le p_{E+1}$，$E$ = 至少整除一个正频率的素数个数，$E\le\operatorname{bits}(\psi)$；且 $m\ge6$ 时 $p_m\le2m\log_2m+3$。

证明。$\frac1q\sum_a\mathbf 1_{S_V}(a/q)\ge\frac1q\sum_a\psi(a/q)=c_0$（引理 Q）。前 $E+1$ 个素数里至少一个不整除任何频率。素数界：$\operatorname{lcm}(1..\lfloor x\rfloor)\le x^{\pi(x)}$ 与 §3 的引理给 $\pi(x)\ge(x-3)/\log_2x$，取 $x=2m\log_2m+3$，$m\ge6$ 时 $x\le m^2$。数值上 $m=6,\dots,5000$ 时 $p_m$ 不超过这个界的 $0.43$ 倍（`fb7_more.out` G2）。∎

**命题 4.3（证书规模下界）。** $V$ 的任何正性证书满足 $\operatorname{bits}(\psi)\ge q^*(V)-3$。

证明。设 $2\le q<q^*$。没有任何 $a$ 使 $a/q\in S_V$（非最简的 $a/q$ 化简后分母更小），所以 $\frac1q\sum_a\psi(a/q)\le0<c_0$，由引理 Q，$q$ 必整除某个非零频率。于是 $\operatorname{lcm}(1..q^*-1)$ 整除正频率之积，$\operatorname{bits}(\psi)\ge\log_2\operatorname{lcm}(1..q^*-1)\ge q^*-3$。∎

合起来：

$$q^*-3\ \le\ \operatorname{bits}(\psi)\quad(\text{任何证书}),\qquad q^*\ \le\ p_{\operatorname{bits}(\psi)+1}\quad(\text{任一证书}).$$

- **弱版（非紧本原表）$\Leftarrow$ 多项式规模的正性证书存在。** 反过来，证书至少要有 $q^*-3$ 位：证书的频率必须"认得"$q^*$ 以下每一个失败的模。死模由行自己认（$q\mid v$）；活着却失败的模必须整除某个行的整系数组合。
- 我没有证明反方向（$q^*$ 小 $\Rightarrow$ 有小证书），所以这不是等价，只是双向夹住。
- **紧表没有证书**：$S_V$ 有限时，连续函数 $\psi\le\mathbf 1_{S_V}$ 处处 $\le0$。紧表要单独处理（§8）。

核对（TEST）：引理 Q 在表 $(33049,9848,902331,321465)$、全部素数 $\le400$ 上与直接求和相差 $\le1.3\times10^{-15}$（浮点，`fb7_check.out` C）；命题 4.3 右端对各压力表的数值见 §9。

## 5　定理 R5-d：没有短关系的表，弱版成立

**定理 R5-d。** 设 $N\ge6$，$K=K_N=10^6N^2$，$V$ 不含"至多五行、系数绝对值 $\le K$"的整数关系（FB-3 定理 R5 的条件）。记 $\mathcal D=\{\sum_{i\in A}k_iv_i:\ \lvert A\rvert\le5,\ 0<\lvert k_i\rvert\le K\}$（都非零）。对每个不整除 $\mathcal D$ 中任何数的 $q\ge2$：

$$\#\{a\bmod q:\ a/q\in S_V\}\ \ge\ \frac q{40}.$$

并且 $q^*(V)\le p_{E+1}\le2(E+1)\log_2(E+1)+3$，$E\le1.6\times10^{29}N^{15}\,(\ell+3+\log_2K_N)$——是 $N$ 与 $\ell$ 的多项式。

证明。把 FB-3 §3 的七步逐步换成格点平均：

1. 五阶容斥是逐点不等式，在格点上照样成立。
2. $j\le5$ 行的乘积 $\prod_iG_i(v_it)$ 的频率是 $\sum k_iv_i$（$\lvert k_i\rvert\le K$）。由引理 Q，它的格点平均是对 $q\mid\sum k_iv_i$ 的 $k$ 求和；$q$ 不整除 $\mathcal D$ 中的数，只剩 $k=0$，与积分相同。
3. 上界、下界两步是逐点不等式加第 2 步，不变。
4. $S_1$ 在连续情形精确等于 $np$。格点上，记 $g_i=\gcd(v_i,q)$，一行的坏分子个数是 $g_i\bigl(2\lceil(q/g_i)/N\rceil-1\bigr)\le\frac{2q}N+g_i$（`fb7_more.out` G3，3000 例无偏差）；$q\nmid kv_i$（$k\le K$）给 $q/g_i>K$，所以 $S_1^{\rm 格}\le np+n/K$。
5. 结论：比例 $\ge Q_N-E_{\rm FB3}-n/K>\frac1{15}-0.0375-10^{-6}>\frac1{40}$。

计数：$\mathcal D$（差符号算一个）至多 $n^5(2K)^5/200<1.6\times10^{29}N^{15}$ 个，每个 $\lvert D\rvert\le5K\cdot2^\ell$，至多 $\ell+3+\log_2K$ 个素因子。∎

**说清楚这条定理的分量。**

- 它是"弱版在一个无限类上成立"的证明，不是实用的界。满足条件的 $q$ 必然 $>K^5=10^{30}N^{10}$：对任意五行与 $q\le K^5$，$[0,q^{1/5}]^5$ 里的整点比 $q$ 多，鸽笼给出系数 $\le K$ 的组合被 $q$ 整除。
- 实际情况好得多：随机高表里，$p=10007$ 上通过的分子占 $0.132$、$0.134$、$0.136$（$N=6,8,12$ 的均值），与 $(1-2/N)^{N-1}$ 一致；失败的自由素数集中在 $\le67$（`fb7_check.out` D）。
- **压力表都不在范围内**：V8 有 $2+7=9$，$F(N,Q)$ 有 $1+2=3$，third″ 有 $263340\,(v_3-v_2)=13859\,(v_5-v_4)$（系数 $<K_{12}$，精确核对，`fb7_check.out` E）。这条定理对它们不说话。
- R5′（FB-4 的预算形式）逐项都是三角多项式的平均，同样的替换应当逐项成立；我没有逐项重写，记 IDEA。

## 6　关系环面的离散版（定理 RT-d）

**定理 RT-d（Fejér 命中）。** 设 $V=Cg$：$v_i=\sum_{j=1}^dc_{ij}g_j$，$c_{ij}\in\mathbb Z$，$\lvert c_{ij}\rvert\le H$，$g\in\mathbb Z^d$。设 $y^*\in\mathbb R^d$ 满足 $\lVert c_i\cdot y^*\rVert\ge\frac1N+\varepsilon$（一切 $i$，$\varepsilon>0$）。取 $\rho=\frac\varepsilon{dH}$，整数 $K$ 满足 $K+1>\frac d{4\rho^2}=\frac{d^3H^2}{4\varepsilon^2}$。若 $q\ge2$ 不整除任何 $k\cdot g$（$k\in\mathbb Z^d\setminus\{0\}$，$\lvert k_j\rvert\le K$；特别地这些 $k\cdot g\ne0$），则存在 $a$ 使 $a/q\in S_V$。

证明。记 $y(a)=(ag_j/q)_j$，$\Phi(y)=\prod_jF_K(y_j-y^*_j)$，$F_K$ 为 Fejér 核（$\ge0$，积分 1，次数 $K$）。

1. 由引理 Q（频率 $k\cdot g$），$\frac1q\sum_a\Phi(y(a))=1$；去掉任一坐标后的 $d-1$ 重乘积，格点平均也是 1。
2. 圆周距离 $>\rho$ 处 $F_K\le\tau:=\frac1{4(K+1)\rho^2}$。$y(a)$ 不在方盒 $y^*+[-\rho,\rho]^d$ 内时，某个坐标 $j$ 出界，$\Phi(y(a))\le\tau\prod_{l\ne j}F_K$。对 $j$ 与 $a$ 求和：盒外总权重 $\le d\tau<1$。
3. 所以盒内有格点。盒内 $\lvert c_i\cdot(y-y^*)\rvert\le dH\rho=\varepsilon$，故 $\lVert v_ia/q\rVert=\lVert c_i\cdot y(a)\rVert\ge\frac1N$。∎

核对（浮点，`fb7_more.out` H）：$V=(g_1,g_2,g_1+g_2)$，$N=4$，$y^*=(\frac13,\frac13)$，$\varepsilon=\frac1{12}$，$K=288$。一般素数 $p=200009$：权重的格点平均 $1.000000$，盒内 $0.9832$，盒外 $0.0168$（界 $0.9965$），盒内 1388 个分子全部安全；D3 例：$t=13/200009$，$[329540,220956,249540]$ 对 $200009$。非一般素数 $p=200003$：格点平均 $0.2719$，引理不适用。

**两点老实话。**

- **有条件。** $C$ 非平凡时，"$C$ 有带余量的解"是一条存在性前提。我只把 RT-d 当作**转移**（给了系数表的实数解，换来原表的小分母解），不用它主张可解性；$C=I$、$y^*=(\frac12,\dots,\frac12)$ 时没有前提，但那时条件是"全表无系数 $\le n^3$ 量级的关系"。
- **对 $d$ 是指数。** 一般的 $q$ 必然 $>K^d$（鸽笼），例外的素数至多 $\frac{(2K+1)^d-1}2\bigl(\ell_g+\log_2(dK)\bigr)$ 个。要对 $N$ 多项式，只能用 §5 那种"每次只看几行"的稀疏证书，不能瞄准一个小方盒。

**固定 $N$ 的图景（IDEA）。** 从 $C=I$、$g=V$ 出发；$g$ 有系数 $\le K$ 的关系就消去一个生成元（$d$ 减一，$H$ 变大），至多 $n-1$ 步后 $g$ 无短关系。每一步可能出现的 $C$ 只有有限多张，所以界只依赖 $N$。若每张出现的系数表在 $\mathbb T^d$ 里都有带余量的解，就得到 $q^*\le A(N)\cdot(\ell+B(N))\log(\cdot)$，即**固定 $N$ 时 $q^*$ 对 $L$ 近乎线性**。第一条没有推出的式子：对出现的每张 $C$，

$$\sup_{y\in\mathbb T^d}\ \min_i\ \lVert c_i\cdot y\rVert\ >\ \frac1N .$$

非严格的 $\ge$ 由 WHY 推出（取 $y=tw$，$w$ 为避开有限个超平面的整向量）；严格性与紧的系数表是另外的事。余量的盒子数据（`fb7_room.out`，本原表、精确；行不超过 40、26、20、18、16）：$N=4,\dots,8$ 的盒子里没有 $L(V)<\frac1N$ 的表；紧表以外最小的 $L(V)$ 是 $\frac27,\frac29,\frac2{11},\frac5{33},\frac2{15}$，其中 $N=7$ 的 $\frac5{33}$（表 $(1,5,6,11,16,17)$，$t=10/33$）低于 $\frac2{2N-1}$。

## 7　弱版与 WHY 的关系

1. **弱版（本原）$\Rightarrow$ WHY（任意表）。** 除以公因子、解本原表、乘回去。所以弱版不比 WHY 容易，它包含 WHY。
2. **WHY 本身已经是一个分母界。** 本台已用的事实：$\max_t\min_v\lVert vt\rVert$ 在某个 $a/(u+v)$（$u,v$ 为行）取到（未进 Lean）。所以 WHY $\Rightarrow q^*\le2\max V<2^{\ell+1}$。**弱版 = 把这里的 $2^{\ell+1}$ 换成 $P(N,L)$。**
3. **不回到 WHY 原句的那一步，是分母的压缩。** 压缩不是总能做：非本原表做不到（§2）；本原表至少要留下 $\nu$，而 $\nu$ 可到 $0.7L$（§3）。压缩在什么时候免费：WHY 的证明若是证书型的（一个逐点不超过 $\mathbf 1_{S_V}$、平均为正的三角多项式），定理 QT 直接给出小分母，不需要任何新假设。
4. **本线的现状。** 凡是我们用证书证了 WHY 的类（R5），弱版同时成立（R5-d）。没有证的类是低表——有很多短关系的表。两个命题的缺口是同一处。

## 8　唯一的缺口（GAP）

**GAP-C。** 对每张本原表 $V$（$N-1$ 行）：

- 若 $V$ 非紧（$\max_t\min_v\lVert vt\rVert>\frac1N$）：存在正性证书 $\psi$，$\operatorname{bits}(\psi)\le P(N,L)$；
- 若 $V$ 紧：它的解的最简分母 $\le P(N,L)$。

由定理 QT，GAP-C $\Rightarrow$ 弱版（本原）$\Rightarrow$ WHY 与 D12a。第一条在"五行以内无短关系"的表上已有（R5 的截断容斥就是证书）；缺的是低表。第二条的数据：盒子里的本原紧表除 $(1,\dots,N-1)$ 外有 $(1,3,4,7)$、$(1,3,4,5,9)$、$(1,2,3,4,5,7,12)$、$(1,4,5,6,7,11,13)$，它们在分母 $\le120$ 上的全部最简解的分母都恰为 $N$（`fb7_more.out` F2；Lean `tight_5`、`tight_6`）。

命题 4.3 给这个缺口一个硬约束：低表的证书必须含有被每个"活着却失败的模"整除的频率。例如 KEY-41 的证书必须认得 $9,10,14,15,16,18,20,21,22$。

## 9　压力表

全部本原（各行最大公因子为 1）。D3 行（各行的 $N\cdot\min(r,d-r)$ 对 $d$）在 `fb7_more.out` J 与 `fb7_check.out` E。

| 表 | $N$ | $L_{\rm tot}$ | $\nu$ | $q^*$（时刻） | $q^*$ 以下活着却失败的模 | 证书位数下界 $q^*-3$ |
|---|---|---|---|---|---|---|
| V8 | 8 | 26 | 11 | 11（$4/11$） | 无 | 8 |
| third″ | 12 | 593 | 41 | 41（$9/41$） | 无 | 38 |
| $F(5,10)$ | 5 | 17 | 11 | 13（$3/13$） | 11 | 10 |
| $F(6,20)$ | 6 | 36 | 23 | 23（$4/23$） | 无 | 20 |
| $F(7,30)$ | 7 | 53 | 31 | 31（$5/31$） | 无 | 28 |
| $F(8,40)$ | 8 | 67 | 41 | 47（$20/47$） | 41, 43 | 44 |
| KEY-41 | 8 | 55 | 9 | 25（$4/25$） | 9,10,14,15,16,18,20,21,22 | 22 |
| Kimi | 8 | 34 | 10 | 20（$7/20$） | 10, 17, 19 | 17 |
| $W_{32}$ | 32 | 195 | 65 | 65（$32/65$） | 无 | 62 |

逐条核对本轮的推导：

- **命题 3.1**（$\nu\le L_{\rm tot}+2$）：九张全部成立，余地很大。
- **$q^*$ 与 Hesper 的 `qstar.out`**：V8 11、third″ 41、$F$ 族 13／23／31／47，全部一致。
- **D3**：V8 $4/11$：$[24,16,40,24,32,16,24]$ 对 11。third″ $9/41$：$[204,180,72,144,180,180,132,204,108,228,192]$ 对 41。$F(8,40)$ $20/47$：$[160,56,104,112,48,168,72]$ 对 47。Lean `v8_first`、`third_first`、`f_5_10` 到 `f_8_40`。
- **定理 R5-d、RT-d**：三族都有短关系，定理不适用；它们的弱版只是数值事实（$q^*\le47$），不是推论。
- **自由素数上的失败**：$\le2000$ 的自由素数里，V8 只在 17、37、43 上没有通过的分子，$F(8,40)$ 只在 41、43，third″ 没有。V8 在 17 上是纯计数：行占 7 个 $\pm$ 类 $\{1,2,3,5,6,7,8\}$，可用的只有 6 个。
- **大素数上的通过比例**（$p=100003$）：V8 $0.0749$，third″ $0.1316$，$F(8,40)$ $0.0656$；KEY-41、Kimi、$W_{32}$ 为 $0.1075$、$0.1214$、$0.0934$，与 FB-1 的精确测度 $0.1075$、$0.1214$、$0.0935$ 相差不超过 $0.0001$。

## 10　D12a（计算成本）

**命题 10.1。** 引擎：第 0 步除公因子；然后 $q=2,3,\dots$，有行被 $q$ 整除就跳过，否则试 $a\le q/2$。若 $q^*(V/g)=B$，总共至多 $NB^2$ 次"单行检查"，每次是对小于 $B$ 的数的一次乘法取模，外加每个 $q$ 上 $n$ 次对 $\ell$ 位数的取模。所以**弱版（本原）$\Rightarrow$ D12a**。

实测的单行检查次数（`fb7_check.out` E）：V8 61，third″ 110，$F(5,10)$ 61，$F(6,20)$ 112，$F(7,30)$ 180，$F(8,40)$ 512，KEY-41 328。third″ 有 593 位，110 次就结束：成本由 $q^*$ 决定，不由行的大小决定。

三点判断：

- **E2 的指数成本确实来自次序**，不是来自问题本身。按分母从小到大扫，$N=3$ 族一步结束。
- **没有弱版时**，同一个引擎的最坏界是 WHY 给的 $q^*\le2\max V$，指数。D12a 在这条路上与弱版同进退，仍 OPEN。
- **一个便宜的筛**（IDEA）：活模 $q$ 上，行占的 $\pm$ 类数若超过可用类数 $\lfloor q/2\rfloor-\lceil q/N\rceil+1$，不必试任何 $a$。它解释了 KEY-41 的 9、Kimi 的 10、V8 的 17（`fb7_more.out` I）；其余失败的模是结构性的，筛不掉。

**固定 $N$ 的成本（IDEA；凭记忆，未查证，不作依据）。** "求 $t$ 与整数 $m_i$ 使 $m_i+\frac1N\le v_it\le m_i+1-\frac1N$"是 $N-1$ 个整数未知量的混合整数线性可行性问题；固定维数的整数规划有对输入位长多项式的算法。若此事属实，**固定 $N$ 时成本层不必等 WHY**，但那不是分母扫描引擎，这里也进不了 Lean。请 A00／A03 定 D12a 的口径：对每个 $N$ 关于 $L$ 多项式，还是关于 $N$ 与 $L$ 同时多项式。后者才与弱版同难。

## 11　绕圈自查

- **有没有"一个预先固定的选择对所有行同时成立"？** QT、R5-d、RT-d 里分子 $a$ 从不预先指定，是对全部 $a\bmod q$ 取平均得到存在性；模 $q$ 由输入决定（避开由输入算出的数的因子），不是固定菜单，KEY-16 的墙挡不到。
- **RT-d 的 $y^*$ 是固定选择，我自己标出。** 它是系数表 $C$ 的一个带余量的解，属于前提。所以 RT-d 只作转移用，不主张可解性；按 G2，我没有用它推出任何表有解。
- **这一步是否只是原题换名？** 对没证的部分：是。弱版包含 WHY，缺口 GAP-C 与 WHY 在低表上的缺口是同一处，本轮没有缩小它。对新增的部分：不是。反例、$\nu\le L_{\rm tot}+2$、定理 QT 与命题 4.3 是新的蕴含关系，说的是"分母能压多小"，这不在 WHY 原句里。
- **没有新增局部出口**，没有按 $N$ 或按表族分情形；$N=3$、$N=4$ 的 Lean 只是反例的证书。

## 12　下一步（供 FB-8 发卡参考，均为 IDEA）

1. **K−ν（本原版）**：$\gcd(V)=1\Rightarrow q^*\le\nu+c(N)$。与命题 3.1 合起来就是 $q^*\le L_{\rm tot}+2+c(N)$，弱版以对 $L$ 一次的形式成立。可推翻：固定 $N$、$q^*-\nu\to\infty$ 的本原族。
2. **预算表的弱版**：把 FB-4 的 R5′ 整体搬到格点（§5 末）。可证，做完后弱版的缺口恰好等于 FB-4 剩下的那一类。
3. **紧表的分母**：本原紧表的最简解分母都等于 $N$？盒子里四张非标准紧表全部如此，标准表由命题 2.1。可推翻：一张本原紧表有分母不是 $N$ 的解。成立的话 GAP-C 的第二条就关上了。

## 13　文件、SHA-256 与重放

| 文件 | SHA-256 |
|---|---|
| `FB7.lean` | `6123e372560b4bea6223a823c2d0302774f4dd08f2d298d51db9af1f63813f94` |
| `FB7.lean.out` | `a7dc5951b1c30213dec66ef69e657a977870e034439a01fffa576af686d0457c` |
| `fb7_check.py` | `4ef62ddd7dc2b8c3a93e1de17b5ea93e05265334b2d6650c0062bccafd273740` |
| `fb7_check.out` | `5e5558a3e10e4ccce53bb6cb71a79fad6e830b58aee4c0ecfcca359383e366bc` |
| `fb7_more.py` | `9a2e048a2b4562125be02ef8c20dc2487bd97b18e0528d9d20dab645fa941688` |
| `fb7_more.out` | `3e3345ff400a462f2e75c60e08eb519d0b0e896585974fbfbb54e5bf5ce003f3` |
| `fb7_room.py` | `0f0dbf6e5b95ce45d6eb004683286ce13306f3bcbe9339f4655327d3ffd64168` |
| `fb7_room.out` | `2fcb03f37e9efc3fc1515284a6d540e1eef007838d1740e72ba10c61c81a761d` |
| `replay.sh` | `e9cbd5d767ddc3a34782ba9e89c15b0c2265dcdf64ca443bc76c223e2a6659f9` |

本文件与压缩包的 SHA-256 在回复正文与包内 `SHA256SUMS`。

- **Lean**：4.16.0，只用核心库，无 import（`lean FB7.lean` 与 `lake env lean FB7.lean` 等价）。rc=0，0 警告，无 `sorry`、无 `native_decide`、无自定义 `axiom`、无 `partial def`。`#print axioms`：`passes_scale`、`primitive_lift`、`pow3_dvd_of_mul`、`nonprim_4_2_lift` 只用 `propext`；`tight3`、`nonprim3`、`nonprim3_family`、`nonprim3_pow`、`weak_literal_fails` 用 `propext`、`Quot.sound`；`nonprim_3_2_below`、`nonprim_4_2_below`、`e2_family`、`third_first`、`f_8_40` 不依赖任何公理。
- **进了 Lean 的**：缩放、本原化、$(1,2)$ 与 $(g,2g)$ 的全部安全时刻、$N=3$ 非本原族对所有 $e$ 的上下界、$N=4$ 的逐分母证书、$N=3$ 族 $(1,M)$、各压力表与紧表的通过证书。
- **没有进 Lean 的**：命题 2.1 与 2.2 的一般 $N$（圆周鸽笼）、命题 3.1（需要 $\operatorname{lcm}$ 的下界）、引理 Q、定理 QT、命题 4.3、定理 R5-d、定理 RT-d。核心库没有复数与积分。
- **脚本**：Python 3.13.18，只用标准库；`fb7_check` 的 C 部分与 `fb7_more` 的 H 部分是浮点，其余是精确整数或分数运算；随机数只来自脚本内写死种子的线性同余发生器。三个脚本各以新进程重放一次，输出与 `.out` 逐字节相同。
- **重放**：`sh replay.sh`（需要 Lean 4.16.0，可用 `LEAN="lake env lean"` 指定）。

终端公式（TF）OPEN · WHY OPEN · TF-N OPEN · D12a OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
