# PT-019 · S13 侧卡 → DeepSeek 回复（R46 乙 · 长度判准）

- Chat: 长度判准反例 — https://chat.deepseek.com/a/chat/s/49a99635-09c1-4c6c-8ea9-405152124be9
- Settings: NEW chat, DeepThink ON, Search (web) OFF
- Attachments uploaded: R46-card.txt (2.3KB), NEXT-R46.txt (2.96KB), R45-RULING.txt (8.36KB)
- Received: 2026-12-20 (Asia/Kuala_Lumpur), DeepSeek thought for 97 seconds, answer completed (no Continue needed)
- Below is the complete final reply, verbatim (copied from the reply's Copy button; thinking not included)

---

**总标：COUNTEREXAMPLE（只反驳 R46 乙的长度判准；不是“全员 ¬G”反例）**

**[IDEA] (1) 该不等式为何能推出 G(i)**

设删行 \(i\)，保留行最大速度为 \(w_i\)，强分量 \(K\) 长度为 \(L=\operatorname{len}(K)\)，并把 \(K\) 同圈放宽到 \(1/N\) 得闭段 \(J\)。放宽半径取
\[
\rho_i=\frac1{Nq\,w_i}.
\]
则 \(J\) 至少含 \(K\) 两侧各 \(\rho_i\)，故
\[
\operatorname{len}(J)\ge L+2\rho_i.
\]
删行 \(i\) 的严格父坏集在每圈是一段开禁弧，宽度为 \(2/(Ni)\)。若
\[
i\left[L+\frac{2}{Nq w_i}\right]\ge \frac2N,
\]
即
\[
\operatorname{len}(J)\ge L+\frac{2}{Nq w_i}\ge \frac{2}{Ni},
\]
则闭段 \(J\) 不可能整体落在一个长度为 \(2/(Ni)\) 的开禁弧内。于是存在 \(t\in J\) 使 \(\|it\|\ge 1/N\)；而 \(J\) 内所有保留行同圈且折距至少 \(1/N\)，故 \(t\) 是全列父安全点并与强点同圈，得到 \(G(i)\)。等号时开弧不含端点，端点折距等于 \(1/N\)，仍可接回；所以用 \(\ge\) 是对的。

**[GAP] (2) 一般存在性不成立；最可能失效方向**

自然想取最大删行 \(i\)，因为此时 \(i\ge w_i\)。但 \(N=4\) 时单行安全窗宽度为 \(1/(3w_i)\)，加上 \(2\rho_i=1/(6w_i)\) 后，上界恰好只有
\[
\frac{1}{3w_i}+\frac1{6w_i}=\frac1{2w_i}.
\]
乘以 \(i\) 后要达 \(1/2\)，必须几乎 \(i=w_i\) 且两保留行的安全窗完全对齐。只要窗口有相位错位，最长强分量就严格短于上界，判准即失效。无原地成功只要求删行 \(i\) 的坏弧覆盖 \(S_i\) 的强分量，并不迫使最长分量达到阈值。多保留行时交集还会更短。故不能由“无原地成功 + 各 \(S_i\) 非空”推出该存在性。

**[COUNTEREXAMPLE] (3) 具体反例与手算**

取
\[
N=4,\qquad q=3,\qquad V=(1,2,3).
\]
本原、相异、正，且各 \(S_i\ne\varnothing\)。保留行的安全阈值为 \(1/3\)。单行安全集为
\[
A_1=[1/3,2/3],
\]
\[
A_2=[1/6,1/3]\cup[2/3,5/6],
\]
\[
A_3=[1/9,2/9]\cup[4/9,5/9]\cup[7/9,8/9].
\]
于是
\[
S_1=A_2\cap A_3
=[1/6,2/9]\cup[7/9,5/6],
\]
\[
S_2=A_1\cap A_3=[4/9,5/9],
\]
\[
S_3=A_1\cap A_2=\{1/3,\,2/3\}.
\]
这些区间内保留行圈号固定，故就是强分量。最长强分量长度分别为
\[
L_1=\frac1{18},\qquad L_2=\frac19,\qquad L_3=0.
\]
逐 \(i\) 计算判准左端：
\[
i=1,\ w_1=3:\quad
1\left[\frac1{18}+\frac{2}{4\cdot3\cdot3}\right]
=\frac19<\frac12=\frac2N;
\]
\[
i=2,\ w_2=3:\quad
2\left[\frac19+\frac{2}{4\cdot3\cdot3}\right]
=\frac13<\frac12;
\]
\[
i=3,\ w_3=2:\quad
3\left[0+\frac{2}{4\cdot3\cdot2}\right]
=\frac14<\frac12.
\]
所以没有任何 \(i\) 满足题述不等式。

再核对“无原地成功”：  
删 \(1\) 时，\(S_1\subset(0,1/4)\cup(3/4,1)\)，故 \(\|t\|<1/4\)；  
删 \(2\) 时，\([4/9,5/9]\) 上 \(\|2t\|\le1/9<1/4\)；  
删 \(3\) 时，\(t=1/3,2/3\) 均使 \(\|3t\|=0<1/4\)。  
故三个删法都无原地成功。

但此例并非“全员 ¬G”：例如删 \(3\)，取 \(s=1/3\in S_3\)，取 \(t=1/4\)。保留行 \(1,2\) 在 \(s,t\) 同圈，且 \(t\) 对三行折距分别为 \(1/4,1/2,1/4\)，全列父安全，故 \(G(3)\) 已成立。也就是说，此例只否定“必存在某个 \(i\) 使长度判准成立并作为统一出口”，不否定主链的一般 \(G\)。

**结论：R46 乙的长度判准按原式不能对全部输入成立；应保留为局部工具，不可作为第一环的止损替代出口。**
