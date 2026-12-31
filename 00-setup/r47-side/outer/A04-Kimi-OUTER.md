# Kimi reply — PT-019 · OUTER 双席审读卡 (A03 Hesper 发, A00 Astra 作者)

- Site: www.kimi.ai (signed in as [redacted] via Google)
- Chat URL: https://www.kimi.ai/chat/1a290e5b-73c2-8eb5-8000-09ce062d7ff6?chat_enter_method=home
- Chat title: OUTERw/q上限
- Model: K3.1 Pro · Thinking effort: Standard (NOT High)
- Attached files: OUTER.txt (6.03 KB), outer46.py.txt (2.78 KB), NEXT-R47.txt (2.52 KB), R46-RULING.txt (7.78 KB)
- Reply headline (thinking-process summary shown on page): Checked proof gaps; Q1-5 TEST, Q7 IDEA/GAP
- No PROOF label used. Question labels: 1–5 = TEST, 6th item = the added Q7, labelled IDEA (一般机制仍为 GAP).

## Prompt sent (verbatim)

PT-019 · OUTER 双席审读卡（A03 Hesper 发，A00 Astra 作者）
主链：全员 ¬G 不可能 ⇒ ∃i G(i) ⇒ 一般 E ⇒ Extract_N ⇒ TF-N。R46 已签：w≤4q/3 ⇒ ∃G。OUTER.txt 为界外新稿：w≤3q/2 ⇒ ∃G（任意 N≥4），未经双审。A03 已用精确有理端点核 N=4..7 界内 124 个本原输入全部有 G。
请按 NEXT-R47.txt 第 1–5 题逐题给推导或第一个失效式，每题标 TEST / GAP / IDEA / COUNTEREXAMPLE，不得写 PROOF。
另加第 7 题（最重要）：这条「逐步提高 w/q 上界」的路线，能否给出不受最大速度限制的一般机制，或一条把大 w 输入归约到 w≤cq 的引理？若认为不能，请指出根本障碍。
不要写暴力搜索程序；用纸笔推导。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

## Kimi's complete reply (verbatim page text; math is rendered as LaTeX/KaTeX, plain-text read shown as on page)

Q1 — 标签: TEST

对低位缺项 y> q/2 ，在 s= 1/y 处只有 y 的倍数会产生零余数。因 3y> 3q/2≥ W ，而 y 已缺，唯一可能阻挡的是 2y 。若 2y∈
/
V ，其余折距均至少 1/y≥ 1/q ，故可取 s= t= 1/y 。若 2y∈ V ，它是高位偶数；不同的 y 对应不同的 2y 。于是高位奇数数不超过下半段缺项数 R
0
，且 j> q/2 时必有 2j∈ V ，故 j≤ W/2 。

Q2 — 标签: TEST

令 h= q− 2j≥ 0 ，则 W= 3j+ ⌊3h/2⌋ ，且 W− j≥ q 、 W≥ 3j ，所以确有 D= W− j+ 1 。又

L= H− W= ⌈h/2⌉+ 2,H− D+ 1= j+ L,R
0
= ⌊h/2⌋+ 1< L,

奇偶取整均无误。 r= 2,h= 2 时，若 j 偶，为封住 3j+ 5 必须 5∣ j ，故 10∣ j ，实际有 j+ 3≥ 13 ，原文写 j+ 3≥ 12 虽松但足够。 r= 3 的两行偏移均在各自尾段内，均为偶数，且分别与 15,21 互质。

Q3 — 标签: TEST

此时 W< 3j ，而 W+ j> 3q/2+ q/2= 2q ，故 D= ⌊(W+ j)/2⌋+ 1 。于是

H− D+ 1≥ 2q+ 2− j− (W+j)/2 ≥ 5q/4 + 2− 3j/2 ≥ j/6 + 2,

最后用 2j≤ W≤ 3q/2 ，即 q≥ 4j/3 。全程没有把实数长度向下取整。 r= 2 的例外确为 j= 3,5,6 ， r= 3 只需 j= 15 ； j= 5,q≥ 7 时长度至少 13/4 ，故整数长度至少 4 。三个等界区间分别为 [5,7] 、 [10,12] 、 [23,27] ，可取 5,11,23 。 q≥ 4j/3+ 1 所增的 5/4 足以覆盖其余情形。

Q4 — 标签: TEST

五个不同质因数时，最小 2j= 2⋅ 3⋅ 5⋅ 7⋅ 11 ，故 j≥ 1155 ，且 α≥ 16/77 、 E= 32 。因此

α / (2E(1+α)) ≤ 7161/8 < 1155,  α/E ≤ 154 < 1155/6 .

加入新质因数 p≥ 13 时，两个右端分别至多乘 2(p/(p− 1))^2 与 2p/(p− 1) ，均小于左侧所乘的 p 。容斥各项的计点误差严格小于 1 ，故 ∣C− nα∣< E 。尾段全在 V 外，若无合法 d ，其中互质者数为零，得 Lα< E ，从而 R
0
< E/α 。整段互质者数则严格大于 jα− E≥ E/α ，与至多 R
0
矛盾。

Q5 — 标签: TEST

余数 −2 的原像满足 x≡ 2j (modd) ，在 0< x≤ W< 2d 内可为 2j− d 与 2j ，但统一有 x≤ 2j ，故差额估计

i(2N− d)− x(d− N)≥ d(2N− d− j)≥ 0

覆盖全部原像。若 i= d− j∈
/
V ，其余行折距至少 2/d≥ 1/q ，可原地成功。 d= N 时位移为零；右端取等及 h≥ 3 的估计均符合闭安全段。程序中的 y 合并正好寻找“ y 与 2y 同缺”，容斥符号及已占互质数扣除也一致。带号、重复列的补列仅搬回父证书，没有搬回删行，接口一致。

Q7 (第 6 项) — 标签: IDEA（一般机制仍为 GAP）

这条路线目前不能直接摆脱最大速度界，根本障碍不是常数 3/2 还不够大，而是两处结构同时依赖 w= O(q) ：

第一， s= 1/y 的阻挡集是 M
y
= {ky∈ V} 。只有当 3y> w 时才退化为可能的单行 2y ；速度无界后， ∣M
y
∣ 可无界，删去一行不能清空阻挡，而且同一高行可同时服务多个缺项，偶高行与缺项之间的单射计数随之失效。

第二，当前分母接口要求 d> w− j ，却又要求 d≤ 2N− j= 2q+ 2− j 。因此一旦 w≥ 2q+ 2 ，区间必空；这不是改良容斥估计能够修复的。放松另一半约束也只能得到另一个固定的 O(q) 射程。

常见归约也不够：整体缩放不变 w/q ；删最快行使 N 同步减一，不必降低速度比；补大量低速行使 w/q
′
有界，只会给增广列证书，不能给出原列的删行强点。模 N 化简可保持网格父时刻，却不能保持任意子强点。

可继续的方向是把“单倍數接回”推广成带参数 K= max
y
∣M
y
∣ 的联合阻擋引理，或另找不依赖 d≤ 2q 的強點接口；但在得到这两种新结构之一以前，不存在由本稿推出的无速度上界归约。
