# PT019 · M6 R42-E 双席审读 — Kimi answer (verbatim, as rendered)

Chat URL: https://www.kimi.ai/chat/1a28f3d1-28e2-84a1-8000-09ce55ae0945
Chat title: PT019 论文审读
Model: K3.1 Pro · Thinking effort Standard · no web-search tool used · attachments R42-E.md (14.6 KB), REVIEW.md (1.43 KB)
Source: https://www.kimi.ai/chat/1a28f3d1-28e2-84a1-8000-09ce55ae0945 (tab.text, full page; inline math is KaTeX-rendered)

Thinking-process summary line shown: 我先读取主文、八项挑战及项目约定，再逐题纸面复核；重点检查第 4、6、7 题的首个失效位置。
Tool-call label: Drafting counterexample to §5 assertion / Thinking

1. TEST。成功方向在 2x= N 仍成立： U 无 x 的非平凡倍数，且 r= 1 只能是 z= ν ； ν= mh 时该行在 t 恰取 1/N ，闭弧允许。 h= 1 时 ν= 1 、 m≥ 2 ，故 L 必假； ν> mh 时反向推导亦成立。
2. TEST。E* 外由 ∥xt∥< 1/N 写成 t= (k± y)/x ，且 k 必为模 x 单位；否则 x/d∈ U 立即破坏安全。逐段端点唯一取等行 Z 已计入， h/(NZ)< 1/(mN) 保证 w 全程处于开禁弧。E* 内因两条互逆接触行保留而缩成孤点。故分量穷尽， H= {z∈ [h,q]: gcd(z,x)= 1} 精确。
3. TEST。必要性由 gcd(j,N)> 1 时两条父接触行均保留得到。充分性中，(C) 的下界推导正确； R= 1 仅属已删的 j ， d= 1 时也恰有 z≤ q− 1 。对 w ， R≥ 2 ，故 d≥ m+ 1 给出 d(R− 1)≥ d≥ m+ 1 ； d≤ m 给出 d(R− 1)≥ m(h− 1)≥ m ，两分支均通过。附录的素数积与中央二项式估计足以推出所需素数。
4. TEST。 12,…,24 均与 x 有公因子，而 gcd(25,x)= 1 ，故 ν= 25> 24 。最大、次大 H 成员依次为 x+ 7,x+ 5 ，其与 N 的 gcd 分别为 5,1 。删法无遗漏： j= 2 时 ∥2x/(2q)∥= 11/q ；商为 3 时 j= 2x/3 ，小行下界确为 2/(3j)= 1/x 。首例由 7a= 4N− 1 得 a= 14569337 ，且
   s= 7q/(7a−4) = 178474373/101985355 , （display fraction）
   与给定 t 相符；父取等行为 j,7 ，子取等行为 7 。
5. COUNTEREXAMPLE。首个失效式是 x= 1 时断言放寬段含 [1/(2N),1/N] ：在 t= 1/N ，行 q 的折距为 1/N< 1/q 。更且 (N,x,w)= (4,1,5) 给直接反例： U= {2,3} ，其放寬分量仅
   [1/6,2/9]∪ [7/9,5/6], （display）
   乘 5 后分别落入 (3/4,5/4) 、 (15/4,17/4) ，故 ¬G(5) 。因此“唯一例外为 (6,2,9) ”不成立；后续小表未继续逐项核。
6. GAP。分支覆盖完整， 2b= r− 1 的闭端也允许；但首个失效式为 {v/r}= c/r ，它未排除 c≥ r 。例如 r= 5,v= 42,w= 45 ，有 c= 7,b= 9 ，而 {v/r}= 2/5 ≠ 7/5 。应改写为 cmod r 。此例不推翻命题：通用弧长
   (1− 2/N)/v> 2/(Nw) （display）
   仍保证至少一个方向可行，故目前只是局部证明缺口。
7. TEST；末问 IDEA。单行由 u∣J∣≥ 2/N 恰得 (D)。两奇速的中点估计、非零奇数下界 g 及两条充分条件均成立； T= 1/q 的替换系数也正确。单位父点中，多个右接触取最小速度 d ，最短退步 1/(Nqd) 、(C) 及 maxV≤ d(N− 2) 的充分性均正确。下一问题确为独立猜想，未找到反例，不能由上述局部判据推出。

未核第 8 题、程序及外部引稿；TF 仍 OPEN。
