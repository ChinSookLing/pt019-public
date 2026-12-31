# PT019-Q261 non-author review (A05) — DeepSeek answer

Chat URL: https://chat.deepseek.com/a/chat/s/a95fb4e6-58d9-4192-bd39-2b7657adae56
Chat title (auto-generated): 审读M6第九轮
Settings at send time: DeepThink ON (highlighted), Search OFF. New chat started from chat.deepseek.com.
Attachment: PT019-Q261-card.txt, TXT 8.53KB — upload succeeded, attachment shown on the sent message.
Message sent: 请按附件卡片任务逐项审读，最后一行给总评。
DeepSeek: "Thought for 109 seconds", answer completed normally. No Continue button appeared (answer ended with 总评：TEST and the post-answer action buttons were present). No partial-file-read notice of any kind ("read only N%", 仅读取/只读取/部分内容/已读取, or any "%" text) appears on the page.

## Final answer (verbatim, copied from the page's Copy button; excludes the hidden thinking)

1. **§2：OK**。两个方向均成立：由 (G) 解 \(x\)，三角不等式给旧人安全；取 \(ws,wx\) 在 \([-1/2,1/2]\) 的同向符号，模距离至少 \(1/N\)，且上端 \(\le 1/2+1/N\le1-1/N\)（需 \(N\ge4\)）。反向取 \(x=t-s\) 即得 (G)。数值核对无误：\(N=5\)、\(V=(1,5,11,12)\)、\(\delta=(7/40,7/40,3/10)\)、\(z=3/40\)、\(x=1/6\) 得 \(t=7/24\)，且 \(7V\bmod24=(7,11,5,12)\)，最小距离 \(5\)，\(5\cdot5>24\)。\(w=12,s=1/4\)：\(\delta_1+\delta_{11}=1/10<1/5=z\)；\(w=11,s=13/48\)：\(\delta_{12}+\delta_1=29/240<43/240=z\)。这里的“不能延伸”应理解为指定对称余量规则 (G) 内不能延伸。

2. **§3.1：OK**。\(D_h=T_h-(T_{h-p}+T_{h+p})/2\) 与恒等式一致；\(r=|h|\ge p\) 时 \(D_h\le0\)。\(0\le r\le p\) 时 \(D_h=p-3r/2\)，闭式 \(C_h=\frac{2p^3+p}{3}-pr^2+\frac{r^3-r}{2}\) 正确，且 \(3C_h-2p^2D_h=p+3pr(p-r)+3(r^3-r)/2\ge0\)。弦界 \(1-\cos2\pi y\ge8\|y\|^2\) 对 \(\|y\|\le1/2\) 成立。

3. **§3.2：OK**。“其余系数非负”足够：期望的常数项是 \(D_h\) 与其余非负系数的卷积，逐项用 \(D_h\le\frac{3}{2p_i^2}C_h\) 即得上界。\(p_i=\lceil\sqrt m/\delta_i\rceil\) 给 \(p_i^2\delta_i^2\ge m=N-2\)，故并集界和 \(\le3/16\)，\(P(E)\ge13/16\)。\(E\) 上 \(\|wx\|<z\le1/N\)，故 \(j\le\lfloor N/5\rfloor\) 时 \(\|jwx\|\le j/N\le1/5\)，从而 \(\cos(2\pi jwx)>\cos(2\pi/5)>1/4\)。期望下界 \(13/64-3/16=1/64\) 正确，频率 \(jw\) 的系数正给出 (U)。\(H(5)=68,H(8)=274,H(12)=834\) 均核验正确。

4. **§3.3：OK**。每个系数下界来自 \(1-\sum_i3/(16p_i^2d_i^2)\ge1-3/4=1/4\)，因 \(p_i\ge\sqrt n/(2d_i)\)；故系数非负且常数项正。无解时每个 \(t\) 至少一项超半径，括号为负，故 \(P(ut-\theta)\le0\)。积分只留 \(k\cdot u=0\) 项；常数项正而总和 \(\le0\)，必有一非零正系数项使 \(\cos(2\pi k\cdot\theta)<0\)，于是 \(F\ne0\) 且 \(\|F(s_A-s_B)\|>1/4\)。\(|k_i|\le2p_i-1\) 及给出的统一界正确。

5. **OK（记号注）**。\(N\ge5\) 用于保证 \(\lfloor N/5\rfloor\ge1\) 且 \(j/N\le1/5\)；\(p_i\) 的 \(\lceil\cdot\rceil\) 方向已明确且关键；§3.1 的求和下标 \(j\) 与 §3.2 的倍数 \(j\) 重用但上下文不冲突。需注意 §3.3 的 \(|G|\) 应解释为组内非零速度数（不含参考者），否则 \(d_i\ge1/[N(N-1)]\) 的下界不成立；这可由上下文推出，非实质错误。

总评：TEST
