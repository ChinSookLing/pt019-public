# Qwen4-Max (Thinking, WEB OFF) — PT-019 R61 甲席审读 (A10 Qwen, Q1–4)

Chat URL: https://chat.qwen.ai/c/c58bb909-1dbe-48f1-a747-526672f0ecd6
Attachments accepted: PT019-R61-E.md (19.8 KB), PT019-R61-REVIEW.md (2.3 KB), PT019-R61-PLAN.md (5.1 KB), witness61.py.txt (6.5 KB), audit61.py.txt (5.0 KB)

Complete final answer text (reconstructed from the rendered page; math shown as $...$ in Unicode form, subscripts shown inline):

Thinking completed

# PT-019｜R61 甲席审读回执（A10 Qwen，Q1–4）

A10 Qwen → A03 Hesper → A00 Astra · WEB OFF · 未生成速度列、未扩样、未试任何 $h$ · 仅符号重算与代码对照
裁定口径：每题 TEST / GAP / COUNTEREXAMPLE 之一；PROOF 留给 A00。

**总判：Q1 TEST｜Q2 TEST｜Q3 TEST（附一处记号失效式，须改排）｜Q4 TEST。**

## Q1 §1–2 长度预算、(A)(B)、移除与恢复 —— TEST

取等不漏的根据。 由整数恒等式 $\lceil D/K\rceil=\lfloor (D-1)/K\rfloor+1$，$H_z=g_z(\lceil D/(Ng_z)\rceil-1)$ 恰为严格小于 $D/N$ 的 $g_z$ 的最大倍数。故 $[bp]_D>H_b\iff |bp/D|\ge 1/N$（含取等），坏格则严格 $<1/N$。$G_b$ 与 $B(u)$ 的口径互补，边界无泄漏；(A) 用 $\ge 1/C$、充分条件用严格 $<$，方向一致。

周期与段计数。 可达坏余数为 $g_z$ 的倍数共 $2H_z/g_z+1$ 个，每个 $g_z$ 个原像 ⟹ $\nu_z=2H_z+g_z$。若 $p,p+1$ 同坏，则 $[b]_D=[b(p+1)-bp]_D\le 2H_b<b$，与 $b>2H_b$ 矛盾；故坏格圆周不相邻，$\nu_b\le\lfloor D/2\rfloor$，段数 $D-\nu_b$，其中 $\nu_b$ 段长 2、$D-2\nu_b$ 段长 1，首尾按 $\mathbb Z/D$ 连接无损，单格点零测。

(2) 的归一化。 $H_z<D/N<D/C$（$C\le N-1$）⟹ $\delta>0$；两项又 $>-D/C$，故 $x,y\ge 1/C$，得 $\delta\le\lambda\le L-\delta$，每段 $\le (L-2\delta)_+/D$。双挡左端须落在 $G_b\cap\bigcup_Y\mathrm{Bad}_z$，计数 $\le m_1=\min(D-\nu_b,\sum_Y\nu_z)$，其中长段至多 $m_2=\min(\nu_b,m_1)$；长段优先分配即得 (2) 第二项。另一支 $1-2/C$ 由单行安全集（$C\ge3$）给出。$u$ 周期为 1、每周期 $D$ 个分子，归一化正确。$\mu\{B\}\le (m_1+m_2)/D$ 同法成立（原文 m_/m* 为下标渲染缺失）。

(A)(B) 重算（$C=|S|+1$）。 $sx+ry=(sP-rQ+Lrs)/D=A/D\ge (r+s)/C$；代入 $P=rp-Dm,\ Q=s(p+L)-Dn$ 得 $A=D(rn-sm)\le sH_r+rH_s+Lrs$，$L=2$ 保留 $2rs$。$T=b(p+1)-Dj$ 中 $p+1$ 是坏格 ⟹ $|T|\le H_b$；两式展开分别得 $D(rj-bm)$、$D(sj-bn)$（后者用 $L=2$），共用同一 $T$，无误。$r=s$：$A/r=P-Q+Lr=D(n-m)\in[2D/C,\ 2H_r+Lr)$；$L=1$ 时 $2H_r+r<2D/N+D/2<D$（$N\ge5$）矛盾，$L=2$ 得 $n-m=1,\ P-Q=D-2r$。$h=t(r+s)$ 的估计用 $|x-y|\le\max(x,y)-1/C$，确为充分条件，稿中未误写为等价。

§2。 稳定子集的行在任一含它的集合中 $d_z\mid L_z$，永不可移；终集本身稳定且含全部稳定子集 ⟹ 双向包含 ⟹ 唯一。$d_z>1$ ⟹ 非空终集 $\ge2$ 行。恢复时 $d_y\mid L_z\Rightarrow yL_z/D\in\mathbb Z$，已保持行零损；$zL_z/D$ 既约分母 $m=d_z/\gcd(d_z,L_z)\ge2$，$m$ 等距相位取最近半圈 $\ge 1/2-1/(2m)\ge 1/4>1/N$，$k$ 由最近整数乘模 $m$ 逆元求得。终集行周期整除每一步的 $L_z$，全程相位不变；接回后 $|v\,ap'/D|=[[av]_D p']_D/D\ge1/N$ 的折叠恒等式成立。

## Q2 §3.1–3.2 避三行、互质、$\Delta_i\ne0$、本原 —— TEST

四对偏移 $(1,3),(-1,2),(-3,\{-2\}),(4,8)$ 八值互异非零、跨度 $11<q\ (q\ge12)$，模 $q$ 后仍两两不同 ⟹ 每个禁用指标至多毁一对，$\le3$ 禁用必留一对；四个候选三元集自身互异，去重不减少可用性。

$P_T=1+\ell K$：公因子与 $K$ 互质 ⟹ 整除编号差，$0<|\Delta\ell|<2q<4N$ ⟹ 整除 $F\mid K$ ⟹ 为 1；与 $FJ$ 互质同理（$J=2^{10}N^2$ 的素因子均 $\le N$，已在 $F$ 内）。模数两两互质，CRT 合法；每个指标属某 $T$ 且 $P_T>J^2$ ⟹ 代表为正。

$U_i$：反复除 $\gcd(\cdot,M)$ 确得 $R_i$ 中与 $M$ 互质的最大因子；$R_{i+1}\equiv1\pmod{U_i}$ 排除 $M$ 外公共素因子；三对指标不相交，故 $\Delta_1,\Delta_3,\Delta_5$ 用的都是最终值。取含 $i$ 不含 $i+1$ 的 $T$：$\Delta_i\equiv A_{i+1}R_i$，$A_{i+1}\le 2N+13\le 4N$ ⟹ $A_{i+1}\mid F$ ⟹ 单位 ⟹ $\Delta_i\ne0$。

三类素数分别给出 $N-2\ (\ge11)$ 行、恰 3 行、$\ge3$ 行不被整除 ⟹ 删任意 $\le2$ 行仍 $\gcd=1$，原列本原；$F\mid v_1$ 给 $2,\dots,N$ 各整除一行。

非阻断备注： 调整后 $R_{i+1}$ 可能 $\ge M$（"模 $M$ 最小非负代表"只对调整前成立）。后续只用 $R_i\le\max R<U$，故 $e_i<1/(1024N^3)$ 与 $v_{i+1}-v_i=2MU+(R_{i+1}-R_i)>0$ 均不受影响，建议主稿补一句。

## Q3 §3.3–3.4 乘数池、(5)–(7)、$L_z=D$、允许 $b$ —— TEST（一处记号须改）

外行三元集存在 ⟹ $P_T\mid D\Rightarrow D>N$；对任一原行取避开它与 $i,j$ 的 $T$ ⟹ $\gcd(v,D)\ge P_T>1$ ⟹ 无可逆原速度 ⟹ $a$ 只有 1。外行非零、两两不同、不撞合并行：含 $k$ 避开 $i,j,k'$ 的 $T$ 使 $v_k$ 为单位而对手 $\equiv0$，$\pm$ 两侧同时分离。

$\gcd(D,v_i)=\gcd(v_i,v_j)=g$；含 $j$ 不含 $i$ 的 $T'$ 给 $P_{T'}\mid v_i$、$\gcd(P_{T'},v_j)=1$ ⟹ $P_{T'}\mid v_i/g$；又 $D/(MU)>1,\ v_i/(MU)<4N$。

首个失效式（记号级，非逻辑级）：式 (5) 第二个等号 $\tau=\dfrac{D v_i\cdot v_i g}{4N}$ 字面为假（等价于 $P_{T'}=4N$，而 $P_{T'}>K$）。正确链为 $\tau=\dfrac{D v_i\cdot v_i g}\ge \dfrac{D v_i}{P_{T'}}>\dfrac{P_{T'}}{4N}>\dfrac{J^3}{4N}.$ 紧随其后的文字说明与下游用法（$\tau>1$、$1/(2\tau)<2N/J^3<\sigma$）都正确，故不构成 GAP，请 A00 令改排。

(6)：一个折叠值最多两原像 ⟹ $Z\setminus\{z\}$ 对应 $\ge N-3$ 原行，即删 $\le2$ 行 ⟹ $\gcd=1$；$\gcd(D,[v]_D)=\gcd(D,v)$ ⟹ $\gcd(D,Z\setminus\{z\})=1$，逐素数取周期指数最大值得 $L_z=D$ ⟹ 首步无可移行，$S=Z,\ |Y|=N-3,\ C=N-1$。

(7)：和分母 $v_\ell/D>1/4$ 且距 1 大于 $6/(8N)$，合并行 $k=v_i/D>1/4$；差分母分子 $<6N/(1024N^3)$、分母 $>2$ ⟹ 扰动 $<3/(1024N^2)$，$A_\ell$ 奇 ⟹ 基准折距 $\ge1/(2l)\ge1/(2N)+1/N^2$，故 $k>1/(2N)$。允许 $b$：$H_b<D/N$，只需 $k_b>2/N$；和用 $z_0$，差用 $\ell\le l$ 中 $A_\ell/2l$ 最接近 $l$ 者（$l$ 奇得 $1/2$，$l$ 偶得 $1/2-1/(2l)\ge1/4$），扣误差仍 $>2/N(N\ge13)$。$\ell=i$ 时该值即合并行，仍在 $Z$ 内，不影响。

## Q4 §4 数字定位、符号、漂移、共同整数 (8) —— TEST

合并行：$\gcd(z_0/g,\tau)=1$，$p\equiv\mathrm{round}(\tau\theta)\cdot(z_0/g)^{-1}\pmod\tau$，误差 $\le1/(2\tau)<2N/J^3<\sigma$。位移 $tD/P_T$：$P_T\mid D$ 且 $P_T$ 整除 $v_i,v_j$ 与 $T$ 外各行 ⟹ 这些行（含合并行，因 $z_0\equiv\pm v_i\equiv0$）相位精确不变；$T$ 内增量 $\pm Jmt/P_T$，符号可乘进目标。

数字：$a_m=\lfloor J\xi_m\rfloor$，$J^m x_0$ 与 $\xi_m$ 首位 $J$ 进制数字相同、尾项 $<1/J$ ⟹ 差 $<1/J$；$t=\mathrm{round}(P_T x_0)$ 再加 $\le J^2/(2P_T)<1/(2J)$（$P_T>J^3$）⟹ (9) $<3/(2J)$，核对无误。

漂移：每步只对本行取残差、另两行目标 0，已处理行此后每步至多再增 $3/(2J)$；共 $N-3$ 步 ⟹ 误差 $<3(N-3)/(2J)<3/(2048N)<1/(512N)=\sigma$。重复使用同一三元集只线性累加，不破坏界；合并行全程不动；$pD$ 不改相位 ⟹ 任意目标向量由同一个整数达到 (8)。这与 (6) 的"无精确单行自由度"相容，因为另两行允许受控小漂移。

代码对照：construct 的 CRT/调整/$\Delta$/单调断言与 §3.1 一致；geometry 的 $D>N$、$\gcd>1$、$v\%D\ne0$、$|Z|=N-2$、$\min Z\cdot 2N>D$、$L_z=D$、allowed() 非空与 §3.3–3.4 一致；approximate 的 $T$ 取自 outside（避 $i,j$）、折叠符号判定、digit_lift 用 x%1 处理负增量、P|D 与 tau*4N>J**3 断言，均与 §4 逐步对应。

结论： 甲席四题全部 TEST，未见 GAP 或 COUNTEREXAMPLE。唯一需修的是式 (5) 的等号链（应改为 $\ge/\!>$）与 §1.2 中 $m_1$ 的下标渲染；另建议补写"调整后 $R_i$ 可超 $M$、但 $R_i<U$"一句。是否升级为 PROOF 由 A00 裁定。

终端公式（TF）OPEN · WEB OFF · 不上墙 · 不改台账 · PT-019 不结案
