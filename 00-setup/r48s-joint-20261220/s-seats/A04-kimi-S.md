# PT-019 · R48-S (S) 乙席审读卡 — Kimi K3.1 Pro answer (verbatim)

Chat URL: https://www.kimi.ai/chat/1a292a08-0542-8830-8000-09cee08f9dcd?chat_enter_method=new_chat
Chat title: PT-019 反例 - Kimi
Signed in as: [redacted] (Google) on kimi.ai
Model / thinking: K3.1 Pro · Standard (thinking effort Standard)
New chat: yes (started via "New chat")
Files attached (4): SIGNED.txt (TXT 7.89 KB), README.txt (TXT 2.06 KB), audit.py.txt (TXT 5.53 KB), audit.out.txt (TXT 516 Bytes) — all shown in the chat under "Files in chat: 4"
Status labels reported by model: TEST (only). No PROOF written.

## Message sent (verbatim)

PT-019 · R48-S (S) 乙席审读卡（A03 Hesper 发；作者 A00 Astra，IDEA，甲线一般必要条件）
包 PT019-R48S-A00-MAIN-A-RULING sha256 f1e1a94a…，SUMS 12/12，A03 重放两次一致。
命题 (S)：保留系数正负号得到的全败必要条件。推论：若 q≥19 且全败，必存在两组互不重叠、速度和相等的跑者，两组人数一奇一偶（关系高度 1）。
请按 README.txt 第 1、2 题：(1) 两门槛对任意非空目标集是否正确，严格左界及凸性方向能否成立？(2) 同号段切断的边界、系数抵消与共同索引的所有 k 是否正确？q≥19 的高度 1 结论只用全败，不能把目标集合缩小后仍照抄 19。逐步纸笔重推，给首个错式或精确反例（反例须给出具体速度列并说明为何全败）。状态限 TEST / GAP / COUNTEREXAMPLE / OPEN，不得写 PROOF。不写暴力搜索程序。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

## Thinking-process summary shown by Kimi

Proof review: TEST status, no errors found

## Answer (verbatim, as rendered; KaTeX formulas flattened by page text)

乙席审读结论

状态：TEST。 按第 1、2 题逐步纸笔重推，未发现首个错式，也未构造出反例。严格左界、凸性方向、同号段边界、共同索引的所有 k ，以及 q≥ 19 的高度 1 推论均能闭合。以下仅为本次审读复核，不改状态为其他结论。

1．两门槛、严格左界与凸性方向

设 0< r≤ 1/q 。在 {y i ≤ r} 上，
∣P∣ 2 = (4sin 2 πy i ) d i ∣P i ∣ 2 ≤ (4sin 2 πr) d i ∣P i ∣ 2 .
严格积分不等式成立：区间 0< y i < r 有正长度，且 P i 不恒为零，其零点有限，故 ∣P i ∣ 2 不可能在该区间几乎处处为零。
当 r i = 0 时，集合 {y i ≤ 0} 为零测集，两侧积分均为零，使用等号没有遗漏 y i = 0 处的点值问题。每一行的第一个半径 1/q 恒正，因此求和时至少保留一个严格不等式：
E≤ i ∑ ∫Z i ∣P∣ 2 dt< i ∑ b i E i .
所以左端确为 1< ∑ i b i E i /E 。
凸性方向也正确。以 ∣P i ∣ 2 /E i 为圆周概率密度，令
X= ∣1− z v i ∣ 2 ,
则 d i ≥ 1 ，Jensen 不等式给出
E i /E = E[X d i ]≥ (EX) d i .
同时
EX= (1/E i ) (1/n) ∑ (a n − a n−v i ) 2 .
故由 EX≥ λ i 得到的是
E/E i ≥ λ i d i , E i /E≤ λ i −d i ,
与（S）的右项方向一致。

2．同号段切断、抵消及所有 k

边界切断
相邻两段若异号，交界系数为 a,b ，则 ab< 0 ，从而
(a− b) 2 = a 2 + b 2 − 2ab≥ a 2 + b 2 .
右端正好是两端分别补零后各自承担的边界能量。若两段之间已有零系数，各自边界差分已经分别计入。因此，总差分能量至少等于各同号非零段分别补零后的能量之和，没有重复计入或漏计。
长度为 l 的段，其两端补零差分矩阵对角为 2 、相邻非对角为 −1 。向量
(sin(πkj/(l+ 1))) j=1 l , k= 1,…,l,
给出全部特征值 4sin 2 (πk/(2(l+1))) 。最小值为 4sin 2 (π/(2(l+ 1))) 。因 l≤ L i ，它不小于 λ i ，所以 EX≥ λ i 。

系数抵消与共同索引
对每个同号非零系数，至少存在一项与其同号的展开贡献；系数抵消不会妨碍选取该项。该项选择向量记为 u(k) ，其贡献符号为
(−1) ∑ j ≠ i u j (k) .
同号链迫使所有 ∑ j u j (k) 同奇偶。与 u(0) 相减后：
kv i = ∑ j≠i c j (k)v j , c j (k)= u j (k)− u j (0),
因而 ∣c j (k)∣≤ d, ∑ j≠i c j (k) 为偶数.
这里确实是同一个 i 、同一个步长 v i ，并且对所有 1≤ k< L 同时成立。完整关系在第 i 位另有系数 −k ，所以高度至多 max(d,k) ；不能把所有 k 统一写成高度 d 。

3． q≥ 19 与目标集缩小后的界线

全败、 T 为全体、 d= 1 时，若 L= 1 ，则（H）左端为 1/2 ，而
(1/2)(sin 2 (π/q)+sin 2 (π/N)) ≤ (π 2 /2)(1/q + q/(q+1) 2 ) ≤ (1/2)(22/7) 2 (1/19 + 19/400) = 368324/744800 < 1/2 .
矛盾，故 L≥ 2 。
取（R）的 k= 1 ，得到
v i = ∑ j≠i c j v j , c j ∈ {−1,0,1}, ∑ j≠i c j 为偶数.
移项后形成两个互不重叠的非空位置集，速度和相等。完整关系的系数和为奇数；又因所有非零系数均为 ±1 ，非零项数也为奇数，所以两侧项数一奇一偶。第 i 位系数非零，关系高度恰为 1 。
量词界线也正确：
- q≥ 19 的数值改进使用了 r i < 1/N ，只用于 T 为全体的全败情形。
- 任意非空 T 不能使用该 N 改进，也不能照抄 19 。但可用（H）的最后简界：sin 2 (π/(2(L+1))) < q sin 2 (π/q) ≤ π 2 /q < 10/q 。当 q≥ 20 时右端至多 1/2 ，且原不等式严格，故仍排除 L= 1 ，得到同样的高度 1 结论。
因此，第 1、2 题所涉推导均通过本次 TEST；特别没有把单例或较小目标集误用为 q≥ 19 的全败改进。
