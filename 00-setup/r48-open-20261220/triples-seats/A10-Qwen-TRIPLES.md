# Qwen (chat.qwen.ai) — PT-019 TRIPLES 双席审读卡 reply (verbatim)

Chat URL: https://chat.qwen.ai/c/b8b8becb-dd5d-4799-bb98-e70527887654
New chat, Thinking mode selected, Web search left off. Attachments uploaded: TRIPLES.txt (2.2 KB), ODD.txt (8.0 KB), RULING.txt (9.4 KB).
Captured 2026-12-20 ~10:25 +08. Note: the reply's mathematics is rendered by MathJax, so the page text repeats each formula (typeset form plus its LaTeX source); the text below is the page's text verbatim.

--- MESSAGE SENT (verbatim) ---
PT-019 · TRIPLES 双席审读卡（A03 Hesper 发；A00 Astra 作者，IDEA）
主链：全员 ¬G 不可能 ⇒ ∃i G(i) ⇒ 一般 E ⇒ Extract_N ⇒ TF-N。已签（RULING）：最少全败列必满秩、必含奇支撑短关系、必有单例比例组。TRIPLES.txt 候选：若每个非零比例组大小 ≥2（含奇数大小组），ODD 式 (A) 仍成立——奇数组取一个三元组，三坐标平移 (bu+cv, −au, −av)，其余拆对。
请逐题给推导或第一处失效式：
(1) 平移是否保住 A 的实核；任取两坐标的二阶行列式非零是否真给出二维环面上的均匀推前；
(2) 「两两独立」够不够用于三事件容斥下界 (1−2p)(1−p)？三交 ≤ p² 是否成立？
(3) 组间条件独立与 ODD §4 低频相同、单侧噪声扣减能否原封沿用；最终式 μ(S_q) ≥ (1−4/q)^⌊q/2⌋(1−2/q)^(q mod 2) − πq/[4(B+2)] 是否正确；
(4) 这一步对剩余候选（满秩 + 奇支撑 + 单例行）实际多排除了什么？单例缺口是否仍原样保留？
每题标 TEST / GAP / IDEA / COUNTEREXAMPLE，不得写 PROOF。不要写暴力搜索程序；用纸笔推导。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账
--- END MESSAGE ---

--- QWEN REPLY (verbatim page text) ---
Thinking completed

PT-019 · TRIPLES 双席审读卡（A03 Hesper）
状态：IDEA · 作者 A00 Astra · 审读 A03 Hesper依赖：RULING 已签 ODD §2–5；本稿不替代单例入口

(1) 平移保核与二维均匀推前 —— TEST
实核逐路径成立。 三元组三列为
a
D
,
b
D,
c
D
aD,bD,cD ，平移取
(
b
u
+
c
v
,
−
a
u
,
−
a
v
)
(bu+ cv,−au,−av) ，加权和
a
(
b
u
+
c
v
)
+
b
(
−
a
u
)
+
c
(
−
a
v
)
=
a
b
u
+
a
c
v
−
a
b
u
−
a
c
v
=
0.
a(bu+ cv)+ b(−au)+ c(−av)= abu+ acv− abu− acv= 0. 每对取
(
b
u
,
−
a
u
)
(bu,−au) 同样有
a
⋅
b
u
+
b
⋅
(
−
a
u
)
=
0
a⋅ bu+ b⋅ (−au)= 0 。零列单独取均匀平移，不影响
A
D
=
0
AD= 0 。各组独立拼接后整体仍有
A
D
=
0
AD= 0 。✓

二阶行列式非零 ⇒ 环面满射 ⇒ 均匀推前。 任取三元组中两坐标，Jacobi 矩阵及行列式为：
(
b
u
+
c
v
,
−
a
u
)
(bu+ cv,−au) ：
det
(
b
c
−
a
0
)
=
a
c
det(
b
−a
c
0
)= ac
(
b
u
+
c
v
,
−
a
v
)
(bu+ cv,−av) ：
det
(
b
c
0
−
a
)
=
−
a
b
det(
b
0
c
−a
)= −ab
(
−
a
u
,
−
a
v
)
(−au,−av) ：
det
(
−
a
0
0
−
a
)
=
a
2
det(
−a
0
0
−a
)= a
2
因
a
b
c
≠
0
abc

= 0 且为整数，
∣
det
∣
≥
1
∣det∣≥ 1 。整数系数非零行列式给出
T
2
→
T
2
T
2
→ T
2
的
∣
det
∣
∣det∣ -to-1 覆盖映射，Lebesgue 测度推前仍为 Lebesgue 测度。✓

两两独立确实由此推出。 任意两坐标联合均匀于
T
2
T
2
，即联合密度为
1
=
1= 边缘密度之积，故两两独立。三坐标整体仅分布于
a
x
+
b
y
+
c
z
=
0
ax+ by+ cz= 0 的二维子环面，不相互独立。原稿"这只给两两独立"表述准确。
(2) 两两独立下的容斥下界 —— TEST
三交
≤
p
2
≤ p
2
由单调性直接得到，无需额外假设。 对任意三事件，
P
(
A
1
∩
A
2
∩
A
3
)
≤
P
(
A
1
∩
A
2
)
=
p
2
.
P(A
1
∩ A
2
∩ A
3
)≤ P(A
1
∩ A
2
)= p
2
.
这里
P
(
A
i
∩
A
j
)
=
p
2
P(A
i
∩ A
j
)= p
2
由 (1) 的两两独立给出。
容斥符号与方向正确。 标准公式：
P
(
全安
)
=
1
−
3
p
+
3
p
2
−
P
(
A
1
∩
A
2
∩
A
3
)
.
P(全安)= 1− 3p+ 3p
2
− P(A
1
∩ A
2
∩ A
3
). 代入
P
(
三交
)
≤
p
2
P(三交)≤ p
2
（注意减号方向）：
P
(
全安
)
≥
1
−
3
p
+
3
p
2
−
p
2
=
1
−
3
p
+
2
p
2
=
(
1
−
2
p
)
(
1
−
p
)
.
P(全安)≥ 1− 3p+ 3p
2
− p
2
= 1− 3p+ 2p
2
= (1− 2p)(1− p).
数值验证： 取
p
=
2
/
q
p= 2/q ，则
(
1
−
4
/
q
)
(
1
−
2
/
q
)
=
1
−
6
/
q
+
8
/
q
2
(1− 4/q)(1− 2/q)= 1− 6/q+ 8/q
2
。这恰好等于"一对 + 一单点"的成功概率
(
1
−
4
/
q
)
(
1
−
2
/
q
)
(1− 4/q)(1− 2/q) ，故原稿"每个三元组的下界相当于一对加一单点"成立。✓

(3) 组间条件独立、低频、噪声扣减与最终式 —— TEST
组间条件独立。 每个三元组用独立
(
u
,
v
)
(u,v) ，每对用独立
u
u ，每个零列用独立参数，全部与
T
,
Z
T,Z 独立。给定
T
,
Z
T,Z 后各组条件独立。✓
低频逐路径
A
D
=
0
AD= 0 沿用。 每组内
A
group
D
group
=
0
A
group
D
group
= 0 ，各组拼接后整体
A
D
=
0
AD= 0 。对频率
c
c ：若
c
⋅
V
≠
0
c⋅ V

= 0 ，
T
T 积分后系数为零；若
c
⋅
V
=
0
c⋅ V= 0 ，则
c
c 在
A
A 行空间内，
c
⋅
D
=
0
c⋅ D= 0 ，加噪前后 Fourier 系数相同。全程无截尾误差，与 ODD §4 第一步完全一致。✓
单侧噪声扣减逐坐标进行，与分组无关。 损失
≤
∑
i
=
1
q
E
∥
Z
i
∥
≤ ∑
i=1
q
E∥Z
i
∥ ，每项
E
∥
Z
i
∥
≤
π
/
[
4
(
B
+
2
)
]
E∥Z
i
∥≤ π/[4(B+ 2)] ，总损失
≤
π
q
/
[
4
(
B
+
2
)
]
≤ πq/[4(B+ 2)] 。✓
最终式推导。 设
h
h 对、
t
t 个三元组、
s
s 个零列单点，
2
h
+
3
t
+
s
=
q
2h+ 3t+ s= q 。成功概率：
(
1
−
4
/
q
)
h
⋅
[
(
1
−
4
/
q
)
(
1
−
2
/
q
)
]
t
⋅
(
1
−
2
/
q
)
s
=
(
1
−
4
/
q
)
h
+
t
(
1
−
2
/
q
)
q
−
2
(
h
+
t
)
.
(1− 4/q)
h
⋅ [(1− 4/q)(1− 2/q)]
t
⋅ (1− 2/q)
s
= (1− 4/q)
h+t
(1− 2/q)
q−2(h+t)
. 令
k
=
h
+
t
k= h+ t ，则
2
k
≤
2
h
+
3
t
≤
q
2k≤ 2h+ 3t≤ q ，故
k
≤
⌊
q
/
2
⌋
k≤ ⌊q/2⌋ 。因
1
−
4
/
q
≤
(
1
−
2
/
q
)
2
1− 4/q≤ (1− 2/q)
2
，
k
k 越大下界越小，最小值在
k
=
⌊
q
/
2
⌋
k= ⌊q/2⌋ 取到：
(
1
−
4
/
q
)
⌊
q
/
2
⌋
(
1
−
2
/
q
)
q
2
.
(1− 4/q)
⌊q/2⌋
(1− 2/q)
qmod2
. 扣噪声后即得
μ
(
S
q
)
≥
(
1
−
4
/
q
)
⌊
q
/
2
⌋
(
1
−
2
/
q
)
q
2
−
π
q
4
(
B
+
2
)
.
✓
μ(S
q
)≥ (1− 4/q)
⌊q/2⌋
(1− 2/q)
qmod2
−
4(B+2)
πq
.✓
(4) 对剩余候选的实际排除力与单例缺口 —— GAP
此步仅把 ODD §2 的"全偶"放宽到"无单例"。 原 ODD §2 要求每个非零比例组大小为偶数；TRIPLES 允许奇数大小组（
≥
3
≥ 3 ），只要没有大小为 1 的组。
对"满秩 + 奇支撑 + 单例行"候选未增加任何排除。 单例缺口原样保留。RULING §6 已指出"单例比例组与满秩可相容，不能直接宣称又关掉一整层"，本稿未推进此点。
实际多覆盖的输入族： 有奇支撑短关系、无非零单列比例组、但存在奇数大小组（大小 3, 5, 7, …）的输入。例如原稿所举
V
=
(
1
,
L
,
L
+
1
,
L
3
)
V= (1,L,L+ 1,L
3
) 在
q
=
4
,
B
=
16
,
L
=
100
q= 4,B= 16,L= 100 时唯一非零组有三列，已被此步覆盖（但原稿不主张
q
=
4
q= 4 时 (A) 数值为正）。
未解决的核心问题：
有单列比例组的全败候选仍未处理；
密集三项加法关系
a
+
b
=
c
a+ b= c 仍未推出（RULING §4 已明确排除此推论）；
一般第一环、一般
E
E 、TF-N、完整 Lean 仍 OPEN。
结论： TRIPLES 在数学推导上自洽，(A) 式在"无单例"假设下成立。但作为排除全败候选的一步，它未触及单例缺口，实际排除力有限。需另稿处理单例情形，或接受单例缺口为剩余 OPEN 问题。
审读结论：TEST × 3，GAP × 1。推导无误，覆盖力有限，单例缺口保留。建议 IDEA 状态维持，待单例入口另稿或明确列为 OPEN 边界。
--- END QWEN REPLY ---

## Same reply, copied from the page's Copy button (Markdown source; the site's own copy ends mid-question-(4), marked …(truncated))

# PT-019 · TRIPLES 双席审读卡（A03 Hesper）

**状态：IDEA · 作者 A00 Astra · 审读 A03 Hesper**
**依赖：RULING 已签 ODD §2–5；本稿不替代单例入口**

## (1) 平移保核与二维均匀推前 —— **TEST**

**实核逐路径成立。** 三元组三列为 $aD, bD, cD$，平移取 $(bu+cv,\,-au,\,-av)$，加权和
$$a(bu+cv)+b(-au)+c(-av)=abu+acv-abu-acv=0.$$
每对取 $(bu,-au)$ 同样有 $a\cdot bu+b\cdot(-au)=0$。零列单独取均匀平移，不影响 $AD=0$。各组独立拼接后整体仍有 $AD=0$。✓

**二阶行列式非零 ⇒ 环面满射 ⇒ 均匀推前。** 任取三元组中两坐标，Jacobi 矩阵及行列式为：
- $(bu+cv,\,-au)$：$\det\begin{pmatrix}b&c\\-a&0\end{pmatrix}=ac$
- $(bu+cv,\,-av)$：$\det\begin{pmatrix}b&c\\0&-a\end{pmatrix}=-ab$
- $(-au,\,-av)$：$\det\begin{pmatrix}-a&0\\0&-a\end{pmatrix}=a^2$

因 $abc\neq 0$ 且为整数，$|\det|\geq 1$。整数系数非零行列式给出 $T^2\to T^2$ 的 $|\det|$-to-1 覆盖映射，Lebesgue 测度推前仍为 Lebesgue 测度。✓

**两两独立确实由此推出。** 任意两坐标联合均匀于 $T^2$，即联合密度为 $1=$ 边缘密度之积，故两两独立。三坐标整体仅分布于 $ax+by+cz=0$ 的二维子环面，不相互独立。原稿"这只给两两独立"表述准确。

## (2) 两两独立下的容斥下界 —— **TEST**

**三交 $\leq p^2$ 由单调性直接得到，无需额外假设。** 对任意三事件，
$$P(A_1\cap A_2\cap A_3)\leq P(A_1\cap A_2)=p^2.$$
这里 $P(A_i\cap A_j)=p^2$ 由 (1) 的两两独立给出。

**容斥符号与方向正确。** 标准公式：
$$P(\text{全安})=1-3p+3p^2-P(A_1\cap A_2\cap A_3).$$
代入 $P(\text{三交})\leq p^2$（注意减号方向）：
$$P(\text{全安})\geq 1-3p+3p^2-p^2=1-3p+2p^2=(1-2p)(1-p).$$

**数值验证：** 取 $p=2/q$，则 $(1-4/q)(1-2/q)=1-6/q+8/q^2$。这恰好等于"一对 + 一单点"的成功概率 $(1-4/q)(1-2/q)$，故原稿"每个三元组的下界相当于一对加一单点"成立。✓

## (3) 组间条件独立、低频、噪声扣减与最终式 —— **TEST**

**组间条件独立。** 每个三元组用独立 $(u,v)$，每对用独立 $u$，每个零列用独立参数，全部与 $T,Z$ 独立。给定 $T,Z$ 后各组条件独立。✓

**低频逐路径 $AD=0$ 沿用。** 每组内 $A_{\text{group}}D_{\text{group}}=0$，各组拼接后整体 $AD=0$。对频率 $c$：若 $c\cdot V\neq 0$，$T$ 积分后系数为零；若 $c\cdot V=0$，则 $c$ 在 $A$ 行空间内，$c\cdot D=0$，加噪前后 Fourier 系数相同。全程无截尾误差，与 ODD §4 第一步完全一致。✓

**单侧噪声扣减逐坐标进行，与分组无关。** 损失 $\leq \sum_{i=1}^q E\|Z_i\|$，每项 $E\|Z_i\|\leq \pi/[4(B+2)]$，总损失 $\leq \pi q/[4(B+2)]$。✓

**最终式推导。** 设 $h$ 对、$t$ 个三元组、$s$ 个零列单点，$2h+3t+s=q$。成功概率：
$$(1-4/q)^h\cdot[(1-4/q)(1-2/q)]^t\cdot(1-2/q)^s=(1-4/q)^{h+t}(1-2/q)^{q-2(h+t)}.$$
令 $k=h+t$，则 $2k\leq 2h+3t\leq q$，故 $k\leq\lfloor q/2\rfloor$。因 $1-4/q\leq(1-2/q)^2$，$k$ 越大下界越小，最小值在 $k=\lfloor q/2\rfloor$ 取到：
$$(1-4/q)^{\lfloor q/2\rfloor}(1-2/q)^{q\bmod 2}.$$
扣噪声后即得
$$\mu(S_q)\geq (1-4/q)^{\lfloor q/2\rfloor}(1-2/q)^{q\bmod 2}-\frac{\pi q}{4(B+2)}.\quad\checkmark$$

## (4) 对剩余候选的实际排除力与单例缺口 —— **GAP**

**此步仅把 ODD §2 的"全偶"放宽到"无单例"。** 原 ODD §2 要求每个非零比例组大小为偶数；TRIPLES 允许奇数大小组（$\geq 3$），只要没有大小为 1 的组。

**对"满秩 + 奇支撑 + 单例行"候选未增加任何排除。** 单例缺口原样保留。RULING §6 已指出"单例比例组与满秩可相容，不能直接宣称又关掉一整层"，本稿未推进此点。

**实际多覆盖的输入族：** 有奇支撑短关系、无非零单列比例组、但存在奇数大小组（大小 3, 5, 7, …）的输入…(truncated)
