# Qwen A10 seat — PT019 M6 R42-E 双席审读

Chat URL: https://chat.qwen.ai/c/dadcff3a-5c2f-48dd-a190-5968c9c97683
Model/mode: Qwen3.7-Plus, Thinking mode selected, Web search OFF (never enabled), new chat.
Attachments uploaded: R42-E.md (14.6 KB), REVIEW.md (1.4 KB), verify42.txt (4.7 KB), forge42.txt (5.2 KB), stream42.txt (1.5 KB).
Reply copied verbatim via the page's Copy button (note: reply contains some invisible isolate/bidi characters as generated).

## Sent card (verbatim)

PT019 · M6 R42-E 双席审读（A00 Astra 研究稿 93030fe8…；A03 Hesper 发卡；只产 TEST / GAP / COUNTEREXAMPLE / IDEA；不得署名为 A03 或 Hesper）
附件：R42-E.md（主文）、REVIEW.md（八项挑战）、verify42.txt、forge42.txt（Python 源码）、stream42.txt（C++ 源码）。
A03 已核：SUMS 20/20，replay ×2 逐字节一致（首例 H=6082560、最大者 25496335，父取等 2、子取等 1）。
请按 REVIEW.md 八题逐题独立推导，列首个失效式或反例；第 8 题对照函数原文。重点：第 4 题首例与无穷族（能否找到漏掉的刪法）、第 6 题分支是否穷尽、第 7 题请试挑战“下一问题”。
每题标 TEST / GAP / COUNTEREXAMPLE / IDEA；总长不超过 1800 字。网页端无法运行程序，勿声称已运行。
终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账

## Qwen reply (verbatim, markdown as copied)

# PT019 · M6 R42-E 双席审读

**1. 条件 L 两方向** TEST  
2x=N 时 h=1，︌ν=min{z∈[1,N-1]:gcd(z,x)=1}=1，mh=m≥2，‬故 ν>mh 不成立，︉L 干净失败。︃h=1（即 x=N-1）同理 ν=1≤m。︂略去的 x 的倍数不在 U 中，‍不影响 E* 外推导。‍

**2. E* 外两侧段与孤立点** TEST  
E*={a/N:gcd(a,N)=1} 为父强点集。⁯E* 外必有 ‖xt‖<1/N，写成 t=(k±y)/x。左段 0≤y≤h/(NZ)，右段反射。端点处 y 取等即平手，︋恰对应 H 中一行活跃。⁬E* 内 x、w 均非 ±1 行，‭保留两接触行使放宽分量为单点。︊穷尽。

**3. (A) 充要与 (C) 上界** TEST  
(C) 中 w=mx 代入 dR≡mh mod N。︌d≥m+1 时 d(R-1)≥m+1，q(m+1)-d≥mx（因 q≥d,q≥x）；d≤m 时 d(R-1)≥m(h-1)，qm-d≥mx（因 q-x=h-1）。​两分支均过。⁪附录质数界：n≤511 用链 2…‭631，n≥512 用 C(2n,n)≤(2n)^√(2n)·4^(2n/3) 与 4^n/(2n+1) 矛盾，足够。

**4. 首例与无穷族** TEST  
k=0：x=25496328，N=25496340，max H=x+7=25496335，gcd(max H,N)=5 失败；次大 x+5=25496333，gcd(x+5,N)=gcd(7,x+12)=1 成功。H 中更大者：x+8 偶，x+9 被 3 整除，x+10 偶，x+11 被 11 整除，x+12=N 越界。无漏删。无穷族 x=25496328(35k+1) 保持 x mod 5=3、mod 7=4，故 x+7 恒被 5 整除而 x+5 恒与 N 互质。

**5. 小缺项** TEST  
x=1 窗长 ×w≥w/(2N)≥2/N。x≥2 双窗，v 取 ±1 mod x 最大者。N=5,6 表覆盖，唯一例外 (6,2,9) 显式处理：H={4,5}，删 5 成功，删 4 失败，与文一致。

**6. 分支穷尽** TEST  
v 对 q 的整除性三分：q∤v（取 s=1/q）、q|v 且 r∤v（取 s=1/r）、rq|v（闭窗）。因 gcd(q,r)=1，q|v∧r|v⟺rq|v，穷尽。v=q 型需 [2,2b] 全与 r 不互质，r=6,b=2 时 {2,3,4} 均含因子，给出无穷换删。

**7. GLM 半径与下一问题** IDEA  
(D) 式 u(NT-1)≥X 在 T=1/q 时要求 j≥qw，‍L 型成功见证均不依赖此对称半径。⁪两奇速判据 g+4u₁u₂/[N(N-2)X]≥2(u₁+u₂)/N 或 u₂≥(N-2)X 来自中点偏差严格小于 2/N-uᵢ|J|/2。  
**下一问题**：单位分母点存在、左右接触各唯一且最快行全败的输入，‌H 中是否必有一行经 (C) 或反射成功？⁬这是可推翻的加强命题。⁮若 N 整除某速度，︃a/N 入口失效，︅不能当全域论证。⁤contact 函数已实现此局部检查，︇可作反例搜索入口。︄

**8. 函数对照** TEST  
- `pick`：首个不早于 L 结束的 w-安全闭区间，‬对应 §2 左/右段端点选取。⁮  
- `checked`：验证子/父圈号一致与门槛，︃对应 G(j) 定义。  
- `switch(x,n,m,j)`：实现 (B) 式 s=(aqd-1)/(nqd), t=a/n，精确对应 §3 构造。  
- `pure`：O(n) gcd 调用返回 (locked,ν)，对应条件 L 判定。‬  
- `one`：大缺项走 `pure`+`switch`，‌小缺项走双窗 `pick`，︄(6,2,9) 硬编码。  
- `two`：三分支对应 §6 的 q∤v / q|v∧r∤v / rq|v。  
- `counter`/`counter_child`/`counter_row`：符号族不分配 2500 万行，︉压缩展开。  
- `contact`：仅测锚点 a/N 且 j 为唯一左接触，︃返回 None 不作全域否定，‭与 §7 末尾"下一问题"边界一致。  
verify42.py 覆盖 n∈[4,42] 单替、n∈[4,15] 双速、大数 10^50/10^152、r∈{6,12,18,60}、符号 k∈{0,1,2,101,10^100}。stream42.cpp 仅流式输出 k=0 逐行，︄不搜索 t，与参数化解耦。⁯

**总结**：八题均通过独立推导，︎未发现失效式或者反例。︆第 7 题"下一问题"为可证伪加强命题，⁮建议作为 R43 开轮目标。‌
