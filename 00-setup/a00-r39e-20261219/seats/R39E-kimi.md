# Kimi PT019 · R39-E 精简版（2 文件）— 结果

Chat URL: https://www.kimi.ai/chat/1a28ea71-3342-8726-8000-09ce63480b03
Chat title: RANK.md 审阅
Model: K3.1 Pro · Thinking effort: Standard (page offers Standard / High / Max; no label "Medium" — Standard is the setting below High)
Web search: not enabled (no search tool switched on)
Files attached (2 only): RANK.md (MD 6.44 KB), CHALLENGE.md (MD 1.69 KB)

Note: an accidental click on the message footer control regenerated the answer; the final answer shown is response 2/2 (complete). Answer text below is verbatim from the page (inline math flattened from the rendered formulas).

## Prompt sent (verbatim)
PT019 · R39-E 非作者独立审读·精简版（A03 Hesper 发卡）
附件：RANK.md（R39-U：核向量压缩引理与 A(r,α) ⇔ E(r+2,α)，A00 自评 IDEA）、CHALLENGE.md。
只审 RANK.md（CHALLENGE.md 第 1–4 项），纸面推演，不写程序：
(1) 由"每坐标各有非零核点"到同一全支撑有理点的多项式取 h 论证；
(2) 保持步：选依赖方向与符号、最小正步 λ 后，旧等号、全支撑、符号是否全保住，|J| 是否严降，能否构造反例；请手推 §5 两步；
(3) Cramer 界 (n−r)r!Hʳ 与 k=0；
(4) A(r,α) 与 E(r+2,α) 双向量词是否偷换，正向如何还原到原矩阵，反向何处必需饱和；能否借此"证出"未给前提的 E₈（应不能，请说明）。
每项标 TEST / GAP / COUNTEREXAMPLE，给第一个失效推论；简洁作答，总长不超过 1200 字。不得署名为 A03 或 Hesper。
终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

## Answer (verbatim, response 2/2)
审读范围：RANK.md 全文及 CHALLENGE.md 第1–4项；未核其余挑战、程序及外部引用。所审范围内未发现失效推论。

1. TEST（通过）。删第 i 列不降秩，故该列可由其余列有理表示，存在第 i 坐标非零的核点。因此 z_i(h) 不恒为零；其次数 ≤ d−1，至多 d−1 个根。0,…,n(d−1) 共 n(d−1)+1 个整数，而全部坐标至多有 n(d−1) 个根，故必有同一 h 使 z(h) 全支撑。清分母即可。未饱和基不妨碍正向；d=1 时直接清分母，零列、重复列均不影响论证。

2. TEST（通过）。e 在旧等号坐标及 J 外均为零；取号后负向项集合非空。最小 λ>0 使负向项恰降至 ≥1，其余项不减，故旧等号、全支撑和符号均保留，且取最小值处新增等号，|J| 至少减一。§5：首步 e=−b_0, λ=5/6，得 (9/2,13/3,1,3)；次步 e=−b_1, λ=2/3，得 (5/2,3,1,1)，清分母为 (5,6,2,2)。前提内无反例。

3. TEST（通过）。取 J 的 k 个独立列及对应非奇 k 阶子式，Cramer 分子至多含 n−k 个带号列，故清分母后坐标绝对值不超过 (n−k)k!H^k；文给递推在 1≤k<r 成立。k=0 时全为 ±1，已单独处理，界显然成立。中间量按 q′=q|e_i|、M′≤3Mr!H^r 更新，至多 n 步；清分母及除 gcd 不破坏终界。

4. TEST；删去饱和前提则有 COUNTEREXAMPLE。正向对原矩阵直接用同一 w：x_i={tw_i}，且 Ax=A(tw−⌊tw⌋)=−A⌊tw⌋∈Z^n，并未替换原矩阵。任意列数到 r+1 列只是限制量词。反向必需饱和，才能把任意整数右端 Ax 实现为 Ab（b∈Z^{r+1}），继而得 x−b=tu。反例：A=(2,2), u=(1,−1)，取 x=(1/4,1/4)，有 Ax=1，却无所述整数 b。本稿具备饱和性，故无此洞。它只给 A(6,1/8)⇔E_8，未提供任一侧前提；E_7 亦不足，因此不能循环“证出”E_8。

(End of answer. No A03/Hesper signature; length within limit.)
