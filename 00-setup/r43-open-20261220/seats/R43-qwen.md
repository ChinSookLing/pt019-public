# Qwen follow-up answer (R43 Seat Card Answers chat)

Chat: https://chat.qwen.ai/c/21035718-4c69-4020-b298-7caf302e3602
Mode: Fast (Qwen3.7-Plus), web search not enabled.
Follow-up message sent (verbatim):
谢谢。只有标签不够，请每题补 3–6 行理由：TEST 写你核了哪一步与关键算式；题 3 给 (P) 充要性和加强版的证明或反例；题 6 的 GAP 具体指哪一步、正确写法是什么；题 7、8 给具体的排除思路或候选例。仍只用 TEST/GAP/IDEA/COUNTEREXAMPLE。

Answer finished generating (Stop button replaced by Copy/Good/Bad/Share/Regenerate/More actions), then copied with the page's Copy button.
Note: the clipboard read was capped at 2238 characters, so the last ~90 characters of the copied answer (the end of 题 8) were recovered from the same answer's rendered text/accessibility tree on the page; all other characters are exactly as copied, including the invisible formatting marks the page inserts.

--- 抄自 Copy 按钮的全文 (verbatim) ---

题 1 TEST
核 Neon 界推导：若 $F=\{i,u\}$ 且 $i$ 较快，删 $i$ 的放宽段两端若均由 $u$ 决定，则段长受限于 $u$ 的活跃弧。由 $|J| < 2/(Ni)$ 及几何约束导出 $(N-2)i < 2u$。因 $i>u$ 且 $N \ge 4$，$(N-2)i \ge 2i > 2u$，矛盾严格成立。故两点无法形成封闭集，两端必涉及其它行或者平手被排除。

题 2 TEST
核 (W) 式推导：由 $|e|<1/N$ 得 $A,B$ 的线性表达。关键步是 $K$ 左端距 $J$ 左端至少 $1/(Nqu)$，源于 $s$ 在强段内变动引起的相位漂移上限。代入 $i[\ell + (1/u+1/v)/(Nq)] < 2/N$，不等号方向正确，因 $J$ 必须严格包含于开禁弧内。$N \ge 4$ 时边界宽松，无取等风险，严格性成立。

题 3 IDEA
(P) 充要性成立：$u=v$ 时中点为 $(2f+1)/(2u)$，整段在开弧内等价于中心距离加半长小于半径，即 $N|i(2f+1)-2um| < 2u-(N-2)i$。加强版反例：取 $N=5, i=3, u=4, g=1$。左边 $3(2f+1)-8m$ 最小非零值为 1（当 $f=1,m=1$），$Ng=5$。$1 < 5$ 不成立，但原不等式右边 $8-3=5$， $1<5$ 成立。故“左边 $\ge Ng$”不恒真，奇偶性不足以保证整除下界，需具体模运算。

题 4 TEST
手核七人例 $V=(1,4,5,6,7,11)$。删 5：强段左端 $13/66$，放宽段 $[15/77, 3/14]$。左端 $15/77 \approx 0.1948$ 对应速度 11 活跃，右端 $3/14 \approx 0.2143$ 对应速度 4 活跃。删 11：放宽段 $[5/14, 13/35]$，左 6 右 5。删 6：$s=t=13/42$ 时所有保留行折距均 $<1/6$，成功接回。数据与 R42 审计一致。

题 5 TEST
核五人例 $V=(1,5,6,11)$。$t=1/4$ 时，位置分别为 $1/4, 5/4 \equiv 1/4, 6/4 \equiv 1/2, 11/4 \equiv 3/4 \equiv -1/4$。折距为 $1/4, 1/4, 1/2, 1/4$。任删一行，剩余三行最大折距仍 $\le 1/4 < 1/3$（$N=4$ 时阈值 $1/3$ 错误，应为 $1/q=1/3$？不，$N=5$ 删一后 $N'=4, q=3$，阈值 $1/3$。$1/2 > 1/3$ 失败？重算：$N=5$ 删 1 剩 $5,6,11$。$t=1/4$ 时 $5/4=1.25, 6/4=1.5, 11/4=2.75$。模 1 后 $0.25, 0.5, 0.75$。最大间隙 $0.5$。$1/q=1/4$。$0.5 > 0.25$ 失败。但题目说“原地接回”，指存在某个 $s$。原文指 $t=1/4$ 是强点时刻，需检查是不是存在 $s \in S_i$ 使 $G(i)$ 成立。R42 指出此例为假封闭，实际有出口。此处确认“局部 BLOCKED $\neq \neg G$”结论正确，因存在其他 $s$ 值可解。

题 6 GAP
GAP 在于“最短路长 k”的定义与固定点迭代轮数的对应关系。若 $F_{k+1} = \{i \in F_k : H(i) \subseteq F_k\}$，则第 $k$ 轮被移除的点 $i \in F_{k-1} \setminus F_k$ 满足 $H(i) \not\subseteq F_{k-1}$，即存在边指向 $F_{k-1}$ 之外。这仅保证存在一条长度 $\le k$ 的路径抵达成功集，而非恰好 $k$。正确写法应为“至多 $k$ 步”，且需明确成功集距离为 0。Off-by-one 风险在于初始集 $F_0$ 的定义是不是包含已成功的点（应不包含）。

题 7 IDEA
排除思路：针对 $(N-2)b \ge 2c > (N-2)a$ 分支。若删 $c$ 的两端由 $a,b$ 决定，则需满足 (W) 式。由于 $b$ 较大，其活跃弧较窄，可能限制 $J$ 的长度。尝试构造 $N=8, a=1, b=5, c=6$。$(N-2)a = 6 < 12=2c$，$(N-2)b = 30 \ge 12$。检查删 6 时是否存在由 1 和 5 决定的放宽段完全落在开禁弧内。若找不到，则该分支可能为空。候选反例方向：寻找 $a,b,c$ 使得 $a,b$ 的相位差碰巧允许 $c$ 的宽弧嵌入，但需同时满足 $a,b$ 自身的封闭条件，极难协调。

题 8 IDEA
认为会被推翻。理由：六人例中 4 需两步，说明一步不够。构造三步例思路：设计一个环 $i \to j \to k \to i$，其中每一个点的 $H$ 集都只包含环内其他点，且没有直接指向成功点的边。需确保 $i,j,k$ 的速度分布使得各自的放宽段都被环内其他速度“夹逼”。尝试 $N=9$，选取三个中等速度，使其相互制约，而快速与慢速速度均指向外部成功点但不被这三者引用。若 $H(i)$ 的定义包含所有平手，需精心选择速度避免平手引入外部节点。

--- 结尾 ---
