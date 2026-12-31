# Qwen reply to PT019-Q264 非作者审读卡 (seat A10 Qwen)

Chat URL: https://chat.qwen.ai/c/045d97c2-b42e-454d-b5c4-e22236e2d1ae
Model: Qwen3.7-Plus · Thinking mode ON · Web search OFF · card sent verbatim as one message.
Reply completed normally; reply's Copy button used once (Regenerate never pressed).
The clipboard read returned the copied text truncated at ~2.2k characters (ends "…(truncated)"),
so items 1–4 below are exactly as copied, and the tail of item 4, item 5 and 总评 were
recovered from the same reply's rendered page text (LaTeX shown as rendered).

---

1. GAP：理由：位移量计算有误。$u$ 的位移应为 $|u(s-t)| = u \cdot \frac{1}{Nqu} = \frac{1}{Nq}$，而文中声称该位移等于 $b-a = \frac{1}{q} - \frac{1}{N} = \frac{N-q}{Nq} = \frac{1}{Nq}$（此处 $N-q=1$ 成立），但文中称"位移恰等于新余量"且从 $a$ 移到 $b$，实际上 $a + \frac{1}{Nq} = \frac{1}{N} + \frac{1}{N(N-1)} = \frac{N-1+1}{N(N-1)} = \frac{1}{N-1} = b$，这一步代数正确。然而，对于其他人 $v$，位移为 $|v(s-t)| = \frac{v}{Nqu}$。文中要求此位移 $\le \frac{1}{2N}$，即 $\frac{v}{qu} \le \frac{1}{2} \Rightarrow 2v \le qu$。若满足此条件，原距离 $\ge \frac{2}{N}$（因余数为1者仅两人，其余至少为2？需确认"折叠余数"定义，通常指 $\min(k, N-k)$，若余数为1被抽出，其余最小余数确实或许为2，即距离 $\ge 2/N$）。新距离 $\ge \frac{2}{N} - \frac{1}{2N} = \frac{3}{2N}$。需验证 $\frac{3}{2N} \ge b = \frac{1}{N-1}$。当 $N=4$ 时，$\frac{3}{8} = 0.375, b=1/3 \approx 0.333$，成立；但当 $N$ 增大时，$\frac{3}{2N} < \frac{1}{N-1}$ (例如 $N=10, 0.15 < 0.111$ 错，等等 $0.15 > 0.111$ 成立；$N=100, 0.015 < 0.0101$ 错)。实际上 $\frac{3}{2N} \ge \frac{1}{N-1} \iff 3(N-1) \ge 2N \iff N \ge 3$。所以不等式方向反了？不，$3N-3 \ge 2N \Rightarrow N \ge 3$。所以对于 $N \ge 3$，$\frac{3}{2N} \ge b$ 是成立的。主要GAP在于：文中假设"其余每位速度v都满足 $2v \le qu$"这一条件在一般构造中是不是总能通过选择 $u,w$ 保证？以及 $w$ 被抽出后，其自身在 $t$ 时刻的状态是否仍旧需检查（文中说"直接用同时间入口"处理0或1人情况，这里是2人状况，抽出 $w$ 意味着 $w$ 不参与 $s$ 时刻的 $b$ 检查，但在 $t$ 时刻需满足 $a$。由于 $t$ 是全员通过的初始时间，$w$ 在 $t$ 自然满足 $a$。但 $w$ 在 $s$ 时刻的状态无关紧要，因为 $s$ 是子组时间。逻辑上似乎可行，但"折叠余数"定义及"其余人原距离至少 $2/N$"依赖于具体的速度分布假设，未证明对所有 $N \ge 4$ 都能找到这样的 $u,w$ 对使得其余 $v$ 满足 $2v \le qu$。特别是当速度分布均匀时，最大速度 $u$ 可能不够大以压制其他 $v$。

2. GAP：理由：质数 $N$ 时，将速度模 $N$ 分类。若每类恰两人，选最快者 $u$ 所在类乘到 $\pm 1$。此时该类另一人速度也为 $\pm u \pmod N$（实际速度可能不同，但模 $N$ 同余）。文中称"上段速度条件自动成立"，即对其余所有 $v$，有 $2v \le qu$。这并不自动成立。例如，若存在一个速度 $v$ 接近 $N/2$ 且 $u$ 较小（虽然 $u$ 是该类最快，但该类模 $N$ 余 $\pm 1$，实际速度可以是 $1, N+1, 2N+1...$ 或 $N-1, 2N-1...$。若取最小正代表元，$u$ 可能是 $1$ 或 $N-1$。若 $u=1$，则 $qu = N-1$。若有 $v \approx N/2$，则 $2v \approx N > N-1$，条件 $2v \le qu$ 失败。因此"自动成立"是错误的，需要额外的速度大小约束或是更精细的选择策略。

3. OK：理由：多项式插值条件计数基本正确。$M$ 个点，指定函数值，加上导数为零的条件。节点数 $h+1$ (从 $0$ 到 $h$)。内部节点导数为零提供 $h-1$ 个条件（若端点不强制导数为零）。总自由度 $M-1$ (deg $\le M-2$)。罗尔定理应用逻辑在标准切比雪夫型极值多项式构造中是常见的，用于证明振荡性质。

4. GAP：理由：覆盖性质的论证过于简略。虽然 $F$ 在节点处取值正确且导数为零，但要保证 $F(\cos 2\pi y)$ 在整个区间 $[-1/d, 1/d]$ 上 $\ge 1$ 且在外部 $\ge 0$，需证明多项式没剧烈的下冲（undershoot）。仅凭节点值和导数零点不能直接保证全局非负性或是下界，特别是对于高阶多项式。通常需利用切比雪夫多项式的极值性质或是更严格的不等式估计。文中"逐点盖住"缺乏严谨证明，存在GAP。

5. GAP：理由：常数项计算。$F$ 在 $M$ 个等分点上的平均值。若 $F$ 是插值多项式，其在单位根处的离散傅里叶变换系数。文中结论 $\Pr \le \frac{2}{d} + \frac{1}{M}$。注意 $r = M/d$。弧长对应的点数约为 $2r+1$。平均值确实是 $(2r+1)/M = \frac{2M/d+1}{M} = \frac{2}{d} + \frac{1}{M}$。这部分代数没问题。但是，概率上界 $\Pr(\|Y-c\| \le 1/d)$ 由期望 $E[F(Y)]$ 界定，前提是 $F(y) \ge 1_{\|y-c\| \le 1/d}$。由于第4项的覆盖性质存在GAP，因而最后概率上界的严谨性也存疑。此外，寻找反例：若 $d=4, M=4$，则 $r=1$。$\Pr \le 2/4 + 1/4 = 0.75$。对于均匀分布，真实概率为 $2/d = 0.5$。界限宽松但有效。失效情况通常出现在多项式出现负值或者大幅震荡导致期望无法有效控制概率尾部时，但鉴于矩条件为零，主要风险在于覆盖不等式不成立。

总评：GAP
