# PT-019｜RV-GREY2｜Fable 回件（灰格 5B-1·5D-1）

Fable → Puck／Tuzi → A03 Hesper → A00 Astra｜2026-12-25（+08）｜关网

**5/5 完成。** 两题五条都有答复，结论先列在这里：

| 条 | 结论 | 状态 |
|---|---|---|
| A1 | 给出含「指数」$\lambda$ 的显式上界，比 SIEVE (6) 多一个除数 | IDEA |
| A2 | 得不出矛盾，并给出护栏列说明为什么得不出；另得三条算术限制 | COUNTEREXAMPLE（对「可得矛盾」）＋IDEA |
| A3 | 上界的值随选法变，但变的恰好是一个整数因子；各选法的因子互相约束 | IDEA＋GAP |
| B4 | 两层之间的精确恒等式，以及一条逐点的「同余覆盖」必要条件 | IDEA＋GAP |
| B5 | 「出口未封 ⟹ $e_B\notin L+q\mathbb Z$」不成立；能接上的是实平移情形，并有等价判据 | COUNTEREXAMPLE＋IDEA |

全文是纸面推导与手算，没有写程序。用到的标准事实凡凭记忆、未查证的都注明。PROOF 由 A00 裁定。

记号：$d=N-1$ 条互异正整数速度 $V$，本原；$\Lambda_V=\{h\in\mathbb Z^d:h\cdot V=0\}$ 是关系格，秩 $N-2$。

## A 题（5B-1 余子式生成速度）

### 1　上界（IDEA）

取 $N-2$ 条独立整数关系排成矩阵 $A$，第 $k$ 行 $a_k$ 的高度至多 $H_k$。令 $c$ 为带符号的极大子式向量。

1. $Ac=0$ 且 $c\ne0$，零空间一维，所以 $c=\lambda_AV$，$\lambda_A$ 是正整数。因 $V$ 本原，$\lambda_A=\gcd(c)$。它也等于指数 $[\Lambda_V:\mathbb ZA]$（这一半是标准事实，凭记忆、未查证）。
2. Cauchy–Binet：$\|c\|_2^2=\det(AA^{\mathsf T})$。所以
$$
\lambda_A\,\|V\|_2=\sqrt{\det(AA^{\mathsf T})}\le\prod_k\|a_k\|_2 .\tag{U0}
$$
3. 由此得三种写法：
$$
\|V\|_2\le\frac{(N-1)^{(N-2)/2}}{\lambda_A}\prod_{k=1}^{N-2}H_k,\qquad
\max V\le\frac{(N-2)^{(N-2)/2}}{\lambda_A}\prod_{k=1}^{N-2}H_k,\qquad
\max V\le\frac1{\lambda_A}\prod_k\sqrt{s_k}\,H_k .\tag{U1–U3}
$$
第二式是删去最快行那一栏后按行用 Hadamard；第三式里 $s_k$ 是 $a_k$ 的非零项个数，关系稀疏时没有 $\sqrt{N-2}$ 这个因子。

代入 SIEVE 的 $H_k<b_0N(N-k)/k$（$b_0=2\lceil\log_2N\rceil+1$），$\prod(N-k)/k=N-1$，得
$$
\max V<\frac{(N-1)\,(b_0N\sqrt{N-2})^{N-2}}{\lambda_A}.
$$
$\lambda_A=1$ 时就是 SIEVE (6)。$N=10$ 时右边不超过 $4096\cdot1601476069050\approx6.6\times10^{15}$。

逐行也有界：$V_i=|c_i|/\lambda_A$。切口版本即 SIEVE (7)，不重复。

**这个界一般不能再改进。** 行内元素以 $H_k$ 为界的整数矩阵，行列式可以接近 Hadamard 界，所以不加别的信息时 (U2) 的形状是最好的。可改进之处只在 $\lambda_A$ 与稀疏度 $s_k$。

### 2　与下界要求对照（COUNTEREXAMPLE＋IDEA）

**先说结论：从这几条得不出矛盾。**

- R2 给的下界很弱。每个 $q\le N$ 整除某行，只推出 $\max V\ge N$。于是窗口是 $N\le\max V<N^{(3/2+o(1))N}$，两端相距极远。
- BENCH (9) 取 $T=B$、$A_B=1$、其余 $A_v=0$，得到 $B\le\sum_{v\ne B}H_vv$（在 BENCH (2) 的总量条件下）。它与 SIEVE (7) 取 $f=1$ 的 $w_d/w_{d-1}\le(N-2)H_1$ 同阶，都是 $N^3\log N$ 量级，互不矛盾。

**护栏列（TEST）。** 列 $2,3,\ldots,N$ 同时满足下面全部条件，却有严格安全时间 $1/(N+2)$：

- R2：每个 $2\le q\le N$ 自己就在列里。
- SIEVE (1)：$N\ge6$ 时有高度至多 2 的满秩关系（SIEVE §7 已给）。
- SIEVE 模 $q$：每个 $q<N$ 都迫使坐标 $a_q=0$（SIEVE §7 已给）。
- BENCH：取 $u=1/(N+1)$，$B=N$ 失守，唯一的实际阻挡者是 $N-1$（在右出口）。关系 $N=2+(N-2)$ 给出 $e_B\in L$。
- 尺寸上界：$\max V=N$。

所以这几条的合取不蕴含矛盾。任何想由它们推出矛盾的论证，都会连这张列一起否定。

**能得到的三条算术限制（IDEA）。** 记 $L(H)$ 为高度至多 $H$ 的整数关系的**整数**张成，$\rho(H)$ 为其秩，$\iota(H)$ 为它在自身饱和化里的指数，$\mathrm{Ann}_q(H)=\{a\in(\mathbb Z/q)^d:h\cdot a\equiv0\ \forall h\in L(H)\}$。

- **(N1) 指数二分。** 若 $\rho(H)=N-2$ 且 $\gcd(q,\iota(H))=1$，则 $\mathrm{Ann}_q(H)=(\mathbb Z/q)\cdot V$。此时「没有全非零向量」等价于「$q$ 整除某行」，也就是 SIEVE 模 $q$ 条件退化成 R2。
  理由：$\iota\Lambda_V\subseteq L(H)$ 且 $\iota$ 模 $q$ 可逆，故 $L(H)+q\mathbb Z^d=\Lambda_V+q\mathbb Z^d$；而 $\mathbb Z^d/\Lambda_V\cong\mathbb Z$（由 $x\mapsto x\cdot V$），它模 $q$ 的特征标正是 $V$ 的倍数。
  **推论。** SIEVE 模 $q$ 比 R2 多出的信息，只来自两处：该层秩不满，或 $q$ 与指数 $\iota$ 有公因数。
- **(N2) 坐标恒零的含义。** 坐标 $i$ 在 $\mathrm{Ann}_q(H)$ 上恒为零，当且仅当 $e_i\in L(H)+q\mathbb Z^d$。这时有短关系的整数组合 $h=e_i+qx$，于是 $V_i=-q\,(x\cdot V)$，$q\mid V_i$。它比「$q$ 整除第 $i$ 行」强：整除性要由短关系见证。这正是 BENCH (3) 的那种条件，见 B5。
- **(N3) 分量限制。** 设 $X(H)=\{x\in(\mathbb R/\mathbb Z)^d:h\cdot x\equiv0\ \forall h\in L(H)\}$。它是环面的闭子群，含直线 $\{Vt\}$，连通分量数恰为 $\iota(H)$，每个分量是维数 $N-1-\rho(H)$ 的子环面的平移。SIEVE §2 的相位转移说的是：在第 $k$ 层，$X(H_k)$ 的**每一点**都必须有某个坐标满足 $\|x_v\|<1/(N-k)$。
  SIEVE §1.1 处理的是单位分量（维数至多 $k$），SIEVE §6 处理的是阶为 $q=N-k$ 的挠点。同一句话还覆盖其他阶的挠点与非挠点，这部分是把已签结论换一种说法，不是新定理。
  秩满时 $X$ 是 $\iota$ 条平移直线 $\{Vt+\xi\}$。于是全败迫使 $\iota-1$ 个「带有理起点 $\xi$ 的题」在门槛 $1/(N-k)$ 下也无解。

这三条合起来给灰格的一句话：**短关系的指数 $\iota$ 同时决定三件事——Cramer 的比例常数、SIEVE 模 $q$ 是否强于 R2、以及要额外封住多少条平移直线。**

### 3　上界对选法的依赖（IDEA＋GAP）

**依赖方式是精确的。** 由 (U0)，对任何一组独立关系 $A$，
$$
\sqrt{\det(AA^{\mathsf T})}=\lambda_A\,\|V\|_2 .
$$
左边随选法变，右边只有整数因子 $\lambda_A$ 在变。所以「不同选法给出不同上界」这件事，全部装在 $\lambda_A$ 里。

**各选法的常数互相约束。**

- 对任两组 $A,A'$：$c^A/\lambda_A=c^{A'}/\lambda_{A'}=V$。
- 任一条整数关系 $a'$ 在选定的 $A$ 里展开，$a'=\sum t_ia_i$，系数 $t_i$ 的分母都整除 $\lambda_A$。把 $a_k$ 换成 $a'$ 后，新常数是 $|t_k|\lambda_A$。
- 固定高度 $H$（$\rho(H)=N-2$），让 $A$ 取遍 $L(H)$ 的生成元里的各组独立关系，则 $\gcd_A\lambda_A=\iota(H)$（极大子式的公因数等于指数；标准事实，凭记忆、未查证）。所以 $\iota(H)$ 整除每一个 $\lambda_A$，上界可以统一写成 $\max V\le(N-2)^{(N-2)/2}\prod H_k/\iota(H_1)$。

**GAP。**

- 全败本身没有给出 $\lambda_A$ 或 $\iota$ 的任何界。标准列 $1,\ldots,N-1$ 有 $\iota=1$；护栏列 $2,\ldots,N$ 同样有 $\iota=1$（SIEVE §7 不用模除法就得到 $a_i=ic$，即 $\mathrm{Ann}_q=(\mathbb Z/q)V$ 对每个 $q$ 成立）。
- Hadamard 一步对稀疏或近乎平行的关系很松。标准列的真值是 $N-1$，上界却是超指数的。所以不能指望上界与任何下界相遇。
- 若想让 (N1)–(N3) 产生矛盾，需要一条把 $\iota$、秩亏与「实际封住每条平移直线」连起来的新推导。本件没有这一步。

## B 题（5D-1 跨模数必要不等式）

记 $c=1/N$，$\beta_v(Q)=|B_v(Q)|/\varphi(Q)$，$\beta_v^{[p]}(Q)$ 为把门槛放宽到 $p/N$ 时的比例。$n=Q/\gcd(v,Q)$ 是第 $v$ 行在模 $Q$ 的阶。

### 4　两层之间的关系（IDEA＋GAP）

**陪集结构。** 时间 $\tau$ 加上 $1/p$ 的倍数得到 $p$ 个时间 $\tau+s/p$。它们是 $p\tau$ 的全部「$p$ 分根」。对其中任一个，母相位都是 $p\cdot v(\tau+s/p)\equiv v\cdot p\tau$。

- 若 $p\mid v$：$p$ 个时间上相位相同，都等于 $(v/p)\cdot p\tau$。这一行要么全挡，要么全不挡。
- 若 $p\nmid v$：$p$ 个相位互异，间距 $1/p$。当 $2p\le N$ 时，开禁弧长 $2/N\le1/p$，这一行**至多挡一个**；挡住的条件蕴含 $\|v\cdot p\tau\|<p/N$。

层的语言：从第 $pQ$ 层的一个时间出发。$p\mid Q$ 时，这 $p$ 个时间都在第 $pQ$ 层，是约化映射 $U_{pQ}\to U_Q$ 的一条纤维。$p\nmid Q$ 时，其中 $p-1$ 个在第 $pQ$ 层，另一个落在第 $Q$ 层。

**同一行在两层的挡类数（精确恒等式，$2p\le N$）。**

$$
\beta_v(pQ)=
\begin{cases}
\beta_{v/p}(Q), & p\mid v;\\[2pt]
\beta_v^{[p]}(Q)/p, & p\nmid v,\ p\mid Q;\\[2pt]
\big[\beta_v^{[p]}(Q)-\beta_v(Q)\big]/(p-1), & p\nmid v,\ p\nmid Q.
\end{cases}\tag{B1}
$$

推导：放宽带里的每个类恰有一个代表落在 $(-cpn,cpn)$ 内；$p\mid n$ 时它自动是单位，$p\nmid n$ 时其中被 $p$ 整除的恰有 $N_c(n)$ 个。$Q$ 与 $2Q$ 的情形：$Q$ 为奇、$v$ 为奇时，$\beta_v(Q)+\beta_v(2Q)=\beta_v^{[2]}(Q)$，即两层合起来等于第 $Q$ 层在门槛 $2/N$ 下的比例。

**逐点必要条件（同余覆盖）。** 设 $M(V)<1/N$。对每个实数 $\tau$ 和每个整数 $2\le q\le N/2$，记 $d_v=q/\gcd(v,q)$。在 $q$ 个时间 $\tau+s/q$ 上，第 $v$ 行的挡集要么为空，要么恰是模 $d_v$ 的一个剩余类 $s\equiv\sigma_v\pmod{d_v}$，且后者只在 $\|d_v\,v\tau\|<d_v/N$ 时发生。全败要求
$$
\boxed{\ \{\,s\equiv\sigma_v\ (\mathrm{mod}\ d_v)\,\}_{v\ \text{在带内}}\ \text{覆盖}\ \mathbb Z/q,\qquad\text{特别地}\ \sum_{v\ \text{在带内}}\frac1{d_v}\ge1.\ }\tag{CS}
$$
$q=p$ 为质数时就是：**要么有一条 $p\mid v$ 的行满足 $\|(v/p)\cdot p\tau\|<1/N$，要么至少有 $p$ 条 $p\nmid v$ 的行满足 $\|v\cdot p\tau\|<p/N$，并且它们的格位互异。** 格位有显式公式：写 $v\cdot p\tau=m_v+x_v$，$m_v$ 为最近整数，则 $\sigma_v\equiv-m_vv^{-1}\pmod p$。

$p=2$：对每个时间 $\tau'$，要么有偶数行使 $\|(v/2)\tau'\|<1/N$，要么有两条奇数行都在 $2/N$ 以内，且最近整数 $m_v$ 的奇偶相反。

**GAP：计数形式没有增益。** 把 (CS) 对 $\tau$ 取平均，得到的正是各层并集界之和。例如 $p\nmid Q$ 时，
$$
\sum_{p\mid v}\beta_v(Q)+\frac1p\sum_{p\nmid v}\beta_v^{[p]}(Q)\ge1 ,
$$
而 (B1) 表明它正是「第 $Q$ 层并集界」加「$(p-1)$ 倍第 $pQ$ 层并集界」再除以 $p$。左边的平均值约为 2，要求只是不小于 1，这与 ARCS 的结论一致：票数可以在所有层同时够。跨层的真正信息在逐点的格位互异上，本件没有把它变成一个可积的不等式。

### 5　与 BENCH (3) 对照（COUNTEREXAMPLE＋IDEA）

记 $\mathcal H$ 为 BENCH 的短关系集，$\mathrm{Ann}_q(\mathcal H)$ 为它模 $q$ 的零化子。

**(5a) 对偶写法（IDEA）。**
$$
e_B\in L+q\mathbb Z^{1+r}\iff\text{每个 }a\in\mathrm{Ann}_q(\mathcal H)\text{ 只要 }a_C=0\text{ 就有 }a_B=0 .
$$
这是有限阿贝尔群 $\mathbb Z^V/(\mathbb Z\mathcal H+q\mathbb Z^V+\mathbb Z^C)$ 的特征标对偶。所以「$e_B\notin L+q\mathbb Z$」就是：存在一个零化向量，在 $C$ 上为零、在 $B$ 上非零。

**(5b) 直接蕴含不成立（COUNTEREXAMPLE）。** 「第 4 条的覆盖不等式被违反」推不出「$e_B\notin L+q\mathbb Z$」。护栏列 $2,\ldots,N$ 在 $u=1/(N+1)$ 处：左出口 $(N-1)/N^2$ 对全列闭安全，覆盖已经失败；同时 $N=2+(N-2)$ 给出 $e_B\in L$，对每个 $q$ 都有 $e_B\in L+q\mathbb Z$。原因是方向：$e_B\in L$ 与「处处被封」都是全败的必要条件，彼此之间没有蕴含。覆盖失败本身已经给出时间，不需要再绕到 BENCH。

**(5c) 能接上的是实平移（IDEA）。** 向量 $a=sV\bmod q$ 永远在 $\mathrm{Ann}_q(\mathcal H)$ 里，因为 $h\cdot V=0$。它对应真实的时间平移 $s/q$。对它，
$$
a_C=0,\ a_B\ne0\ \text{对某个 }s\text{ 成立}\iff g:=\gcd\big(q,\gcd(C)\big)\nmid B .
$$
此时 BENCH 的虚拟纤维 $x(\ell)=Vu+\ell a/q$ 就是真实的 $g$ 个时间 $u+\ell/g$，BENCH (3) 的计数与 (CS) 在 $\tau=u$、模数 $g$ 上逐字相同：条件 $a_j+\gamma\le1/g$ 恰好说 $S$ 的各行不在放宽带内，只剩 $B$ 一行能挡，而它在 $d_B\ge2$ 个相位里至多挡 $\lceil2d_B/N\rceil<d_B$ 个，盖不满。这种情形不需要核函数，时间直接读出。PEEL 的「$\gcd(C)\nmid B$」与 BENCH §5 第一版都是它。

**(5d) 虚拟否决住在哪里（IDEA）。** 把 A 题的 (N1) 用到 $\mathcal H$ 上：若 $\mathcal H$ 的秩为 $N-2$ 且 $\gcd(q,\iota(\mathcal H))=1$，则 $\mathrm{Ann}_q(\mathcal H)=(\mathbb Z/q)V$，于是
$$
e_B\notin L+q\mathbb Z^{1+r}\iff\gcd\big(q,\gcd(C)\big)\nmid B .
$$
也就是说，BENCH (3) 比「公因数判据」多出的否决，只可能出现在 $\mathcal H$ 秩亏、或 $q$ 与指数 $\iota(\mathcal H)$ 有公因数的地方。BENCH §5.2 第二版正是秩亏：限高之后每条短关系同时零化 $V$ 与 $V^0$，所以 $V^0/N$ 是一个不来自实平移的零化向量。

**(5e) 充分条件的统一写法（IDEA）。** 任何整数向量 $m$ 只要被 $\mathcal H$ 的每条关系零化，且 $q\mid m_C$、$q\nmid m_B$，就给出 $e_B\notin L+q\mathbb Z$。已有的三个来源：

- $m=sV$（实平移，(5c)）。
- $m=A$，来自拆法 $V=TA+f$ 且偏差总额小于 $T$（BENCH (9)）。这是「尺度 $T$ 与尺度 $qT$」两层之间的跨模数条件。
- $m=z$，与 $V$ 满足同一批短关系的另一张整数列（SIEVE §1.1 的合并列）。它存在当且仅当秩亏；上一种是它的一个可直接核的实例。

指数 $\iota(\mathcal H)$ 给出的零化向量只在模 $q$ 下成立，不能提升为整数向量，属于 (5a) 的一般情形。

**把第 4 条接到 BENCH 的正确形式（IDEA）。** BENCH §3 的证明其实给出 (CS) 的虚拟版本：对每个 $a\in\mathrm{Ann}_q(\mathcal H)$ 且 $a_B\ne0$，全败要求各行的失守标签集
$$
\{\ell:\|vu+\ell a_v/q\|<\theta+\Delta_v\}\ (v\ne B)\quad\text{与}\quad\{\ell:\|Bu+\ell a_B/q\|<1/6\}
$$
合起来盖满 $\mathbb Z/q$；这里 $\Delta_v$ 就是定义 $\mathcal H$ 时所用的余量，证明只用到 $h\cdot a\equiv0$，没有用到 $a_C=0$。(CS) 是它在 $a=sV$ 时的特例，BENCH (8) 是它的计数形式，(3) 是「$S$ 的标签集全空」的情形。所以跨模数否决与 BENCH 主引理是同一个覆盖条件，区别只在零化向量是实的还是虚的。

## 手算核对（TEST）

- **Cramer 与指数，$N=5$，$V=(1,2,3,4)$。** $A=\{(2,-1,0,0),(1,1,-1,0),(1,0,1,-1)\}$：四个子式的绝对值为 $1,2,3,4$，$\lambda=1$；$AA^{\mathsf T}$ 的行列式是 $45-3-12=30=\|V\|^2$。换成 $A''=\{(2,-1,0,0),(0,0,4,-3),(4,0,0,-1)\}$：子式为 $4,8,12,16$，$\lambda=4$。关系 $(1,1,-1,0)$ 在 $A''$ 里的展开系数是 $-1,-\tfrac14,\tfrac34$，分母整除 4。
- **(B1) 三种情形，$N=10$，$v=1$，$Q=9$。** $p=2$：第 9 层挡 0 个，第 18 层挡 $\{1,17\}$，门槛 $2/10$ 下第 9 层挡 $\{1,8\}$，$0+\tfrac26=\tfrac26$。$p=3$：第 27 层挡 $\pm1,\pm2$，共 $4/18$；门槛 $3/10$ 下第 9 层挡 4 个，$(4/6)/3=4/18$。$p\mid v$：$v=6$、$p=2$，$\beta_6(18)=\beta_3(9)=0$。
- **格位公式，SPLIT 丁列，$N=10$，$p=2$，$\tau'=1/9$。** 两个分根是 $1/18$ 与 $5/9$。行 1：$m=0$ 为偶，挡 $1/18$。行 117：$117/9=13$，$m$ 为奇，挡 $5/9$。两条奇数行、奇偶相反，与 (CS) 一致。带内共四条奇数行，$\sum1/d_v=2$。
- **护栏列。** $u=1/(N+1)$ 时各行折距 $i/(N+1)\ge2/(N+1)\ge1/(N-1)$，$B=N$ 的折距 $1/(N+1)<1/N$。右出口 $(N+1)/N^2$ 只被 $N-1$ 挡，折距 $1/N^2$。左出口 $(N-1)/N^2$ 上各行折距至少 $\min(2(N-1),2N-1)/N^2>1/N$，$B$ 恰为 $1/N$。

## 绕圈检查

- **A 题没有时间选择。** 全是关系格的代数，结论是尺寸与同余限制。
- **B4 是必要条件。** (CS) 对每个 $\tau$ 成立，没有选任何时间。
- **B5 里有一处必须明写。** 若想把 BENCH 路线变成全称证明，就要断言「对每张候选列，总存在某个 $q$ 和某个在 $C$ 上为零、在 $B$ 上非零的零化向量」。这正是「一个预先固定的选择对所有输入都存在」那一类未证命题。本件没有使用它，只给出它何时成立的判据 (5c)(5d)(5e)。

## 缺口汇总（GAP）

1. 没有 $\lambda_A$、$\iota$ 的任何由全败推出的界；上界与下界不相遇。
2. (N3) 里「每条平移直线都被封」只是把已签结论改写，没有新的排除力，除非能对有理起点的题另证存在性。
3. (CS) 的逐点格位互异没有化成可积的不等式；计数形式等于并集界。
4. 秩亏时 $\mathrm{Ann}_q(\mathcal H)$ 里是否总有满足支撑条件的向量，没有结论。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账

