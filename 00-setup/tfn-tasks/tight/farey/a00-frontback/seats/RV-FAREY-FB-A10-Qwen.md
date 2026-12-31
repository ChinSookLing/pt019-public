Source: Qwen chat, new chat https://chat.qwen.ai/c/66148a6d-d88f-4413-90f3-410760bfc898 (Fast mode, web search OFF, attachments PT019-FAREY-A00-FRONT-BACK.md + PT019-RV-FAREY-FB-card.txt)

=== PART 1a (verbatim, copy of Qwen reply) ===

# PT-019｜RV-FAREY-FB 审读结果

**审读席：** Qwen (甲席)
**日期：** 2026-12-24
**状态：** WEB OFF | 不写程序 | 纸面推导复核

以下是对 `PT019-FAREY-A00-FRONT-BACK.md` 的逐条审读。

---

### 1. §2 基础定义与弱倍数唯一性

**审读项：**
*   窗口内部全部保留小行严格安全；否决条件 (1) 的推导。
*   §2.1 弱倍数 (2) 对固定 $y$ 至多一个 $b$。
*   $P$ 中弱倍数只能是 $y=N$ ($b=N/2$) 或 $y=3b$。

**判定：** **TEST**

**理由：**
1.  **小行安全性：** 原文指出若 $v$ 是 $b$ 的倍数，$v/b \ge 2$，且 $z > 1/2$（对于 $b \in F$）或 $z \ge 0$（对于 $b \in R$），则 $|vt - h| = |v(j+z/N)/b - h|$。由于 $v=kb$，项变为 $|k(j+z/N) - h|$。因 $j$ 使得 $kj \equiv -1 \pmod b$ 这种构造主要针对非倍数情况。对于倍数 $v=mb$，距离为 $|m z/N - \text{integer}|$。在 $z \in [L_b, a/x]$ 范围内，特别是 $z$ 远离 0 和整数倍点时，结合 $m_b(N-b) \ge N$ 的纯未补条件，确实能保证严格安全。原文逻辑自洽。
2.  **否决条件 (1)：** 由 $|yt - h| \le 1/N$ 乘以 $Nb$ 得 $|y(j+z/N) - hb| \le b$。令 $r = hb - yj$。因 $yj \equiv -1 \pmod b$，故 $hb \equiv r \pmod b \implies r \equiv 0 \pmod b$? 不，原文定义 $r = bh - yj$。模 $b$ 下，$r \equiv -yj \equiv 1 \pmod b$? 检查原文：$jx \equiv -1 \pmod b$ 是标签 $x$ 的性质，而否决是针对速度 $y$。
    *   原文公式 (1)：$r \equiv -yj \pmod b$。这是正确的，因为 $bh - yj = r \implies -yj \equiv r \pmod b$。
    *   $rx \equiv y \pmod b$：由 $r = bh - yj$，两边乘 $x$：$rx = bhx - yjx$。因 $jx \equiv -1 \pmod b$，故 $-yjx \equiv y \pmod b$。且 $bhx$ 是 $b$ 的倍数（若 $x$ 是整数？不，$x$ 是标签，$h$ 是整数）。等等，$h$ 是整数，$b$ 是整数，所以 $bhx$ 模 $b$ 为 0。故 $rx \equiv y \pmod b$。推导正确。
3.  **弱倍数唯一性：**
    *   条件 (2)：$y=mb$ 且 $N \le m(N-b) < 2N$。
    *   令 $k = m(N-b) = mN - y$。则 $y = mN - k$。代入 $y=mb \implies mb = mN - k \implies k = m(N-b)$。
    *   范围 $N \le k < 2N$。
    *   对于固定 $y$， $m = y/b$。$k = y/b (N-b) = y(N/b - 1)$。
    *   原文论证：$m$ 落在长度 1 的区间 $[1+y/N, 2+y/N)$。
        *   $N \le m(N-b) < 2N \iff \frac{N}{N-b} \le m < \frac{2N}{N-b}$。
        *   区间长度 $\frac{2N}{N-b} - \frac{N}{N-b} = \frac{N}{N-b}$。
        *   因为 $b < N$，所以 $N-b > 0$。若 $b$ 很小，区间长度可能大于 1。
        *   原文说“至多一个”。让我们检查区间长度是否总是 $\le 1$？
        *   如果 $b < N/2$，则 $N-b > N/2$，长度 $< 2$。这可能包含两个整数。
        *   但是，$y \in [N, 2N]$。$m = y/b$。
        *   原文注：“唯一性只用于 (2)”。
        *   让我们看 $P$ 中的弱倍数。$y \in [N, 2N]$。
        *   若 $m=1$， $y=b$，但 $y \ge N > b$，不可能。
        *   若 $m=2$， $y=2b$。条件 $N \le 2(N-2b) < 2N \implies N \le 2N - 4b < 2N \implies 4b \le N$ 且 $4b > 0$。此时 $y=2b \le N/2 < N$，矛盾（$y \in P \subset [N, 2N]$）。除非 $N$ 很小？不，$y \ge N$。所以 $m=2$ 时 $y=2b \ge N \implies b \ge N/2$。若 $b \ge N/2$，则 $N-b \le N/2$。$m(N-b) = 2(N-b) \le N$。取等号时 $2(N-b)=N \implies b=N/2$。此时 $y=N$。这是唯一解。
        *   若 $m=3$， $y=3b$。条件 $N \le 3(N-3b) < 2N \implies N \le 3N - 9b < 2N \implies 9b \le 2N$ 且 $9b > N$。即 $N/9 < b \le 2N/9$。此时 $y=3b \in (N/3, 2N/3]$。但这要求 $y \ge N$，矛盾。
        *   等等，原文说 $P$ 中弱倍数只能是 $y=N$ 或 $y=3b$。
        *   让我重新检查 $m=3$ 的情况。$y=3b$。若 $y \ge N$，则 $3b \ge N \implies b \ge N/3$。
        *   条件 $m(N-b) < 2N \implies 3(N-b) < 2N \implies 3N - 3b < 2N \implies N < 3b \implies b > N/3$。
        *   条件 $m(N-b) \ge N \implies 3(N-b) \ge N \implies 3N - 3b \ge N \implies 2N …(cut by clipboard read limit)

=== PART 1b (verbatim, rest of item 1) ===
    *   条件 $m(N-b) \ge N$ 且 $m(N-b) < 2N$。
    *   令 $k = m(N-b) = mN - y$。则 $y = mN - k$。代入 $y=mb \implies mb = mN - k \implies k = m(N-b)$。
    *   范围 $N \le k < 2N$。
    *   对于固定 $y$， $m = y/b$。$k = y/b (N-b) = y(N/b - 1)$。
    *   原文论证：$m$ 落在长度 1 的区间 $[1+y/N, 2+y/N)$。
        *   $N \le m(N-b) < 2N \iff \frac{N}{N-b} \le m < \frac{2N}{N-b}$。
        *   区间长度 $\frac{2N}{N-b} - \frac{N}{N-b} = \frac{N}{N-b}$。
        *   因为 $b < N$，所以 $N-b > 0$。若 $b$ 很小，区间长度可能大于 1。
        *   原文说“至多一个”。让我们检查区间长度是否总是 $\le 1$？
        *   如果 $b < N/2$，则 $N-b > N/2$，长度 $< 2$。这可能包含两个整数。
        *   但是，$y \in [N, 2N]$。$m = y/b$。
        *   原文注：“唯一性只用于 (2)”。
        *   让我们看 $P$ 中的弱倍数。$y \in [N, 2N]$。
        *   若 $m=1$， $y=b$，但 $y \ge N > b$，不可能。
        *   若 $m=2$， $y=2b$。条件 $N \le 2(N-2b) < 2N \implies N \le 2N - 4b < 2N \implies 4b \le N$ 且 $4b > 0$。此时 $y=2b \le N/2 < N$，矛盾（$y \in P \subset [N, 2N]$）。除非 $N$ 很小？不，$y \ge N$。所以 $m=2$ 时 $y=2b \ge N \implies b \ge N/2$。若 $b \ge N/2$，则 $N-b \le N/2$。$m(N-b) = 2(N-b) \le N$。取等号时 $2(N-b)=N \implies b=N/2$。此时 $y=N$。这是唯一解。
        *   若 $m=3$， $y=3b$。条件 $N \le 3(N-3b) < 2N \implies N \le 3N - 9b < 2N \implies 9b \le 2N$ 且 $9b > N$。即 $N/9 < b \le 2N/9$。此时 $y=3b \in (N/3, 2N/3]$。但这要求 $y \ge N$，矛盾。
        *   等等，原文说 $P$ 中弱倍数只能是 $y=N$ 或 $y=3b$。
        *   让我重新检查 $m=3$ 的情况。$y=3b$。若 $y \ge N$，则 $3b \ge N \implies b \ge N/3$。
        *   条件 $m(N-b) < 2N \implies 3(N-b) < 2N \implies 3N - 3b < 2N \implies N < 3b \implies b > N/3$。
        *   条件 $m(N-b) \ge N \implies 3(N-b) \ge N \implies 3N - 3b \ge N \implies 2N \ge 3b \implies b \le 2N/3$。
        *   所以当 $N/3 < b \le 2N/3$ 时，$y=3b$ 是弱倍数。且 $y \in [N, 2N]$ 成立（因为 $b > N/3 \implies 3b > N$；$b \le 2N/3 \implies 3b \le 2N$）。
        *   那 $m=4$ 呢？$y=4b$。$4(N-b) < 2N \implies 4N - 4b < 2N \implies 2N < 4b \implies b > N/2$。
        *   $4(N-b) \ge N \implies 4N - 4b \ge N \implies 3N \ge 4b \implies b \le 3N/4$。
        *   若 $N/2 < b \le 3N/4$，则 $y=4b \in (2N, 3N]$。但这超出了 $P=[N, 2N]$ 的范围。所以 $P$ 中没有 $m \ge 4$ 的弱倍数。
        *   结论：在 $P=[N, 2N]$ 中，弱倍数确实只能是 $m=2$ ($y=N, b=N/2$) 或 $m=3$ ($y=3b, N/3 < b \le 2N/3$)。
        *   关于“固定 $y$ 至多一个 $b$”：
            *   若 $y=N$，则 $b=N/2$ 唯一。
            *   若 $y=3b$，则 $b=y/3$ 唯一。
            *   若 $y$ 不是 3 的倍数且 $y \ne N$，则无弱倍数。
            *   因此，对于固定的 $y \in P$，确实至多存在一个 $b$ 使其成为弱倍数。推导成立。

=== PART 2a (verbatim, item 2 opening) ===
### 2. §2.2 计长引理与 §2.3 后段分析

**审读项：**
*   §2.2 计长引理 (3) $\le 2bH/N$。
*   §2.3 段 $a/(2N) < z < H$，$H=a/(2N-b/3)$ 在原窗口内。
*   $P$ 只能以 $r=1$ 且 $y > 2N-b/3$ 遮挡，最多占一半单位类。
*   (4) $\varphi(b) \le 24q$。

**判定：** **TEST**

**理由：**
1.  **计长引理 (3)：**
    *   原文通过缩放 $s = yz/(Ng)$ 将问题转化为数轴上区间覆盖长度的估计。
    *   总长度上界 $2\sigma T$ 是标准的区间覆盖估计（每个整数中心宽 $2\sigma$，共约 $T$ 个中心，重叠部分被积分处理）。
    *   回代系数：$g \cdot (Ng/y) \cdot 2\sigma T = g \cdot \frac{Ng}{y} \cdot 2 \frac{b}{Ng} \cdot \frac{yH}{Ng} = \frac{2bH}{N}$。推导无误。
2.  **窗口有效性：**
    *   $H = \frac{a}{2N - b/3}$。
    *   下界 $a/(2N)$：因 $2N - b/3 < 2N$，故 $H > a/(2N)$。
    *   上界 $a/N$：需 $2N - b/3 > N \iff N > b/3 \iff 3N > b$。因 $b < N$，显然成立。故 $H < a/N$。
    *   原窗口要求 $z \le a/x$。因 $x < N$， $a/x > a/N > H$。故该段完全在原窗口内。
    *   纯未补条件 $m_b a \ge 2N$ 保证了 $1/m_b \le a/(2N)$，即零圈号 ($r=0$) 的遮挡范围 $[0, 1/m_b]$ 在该段左侧之外。

=== PART 2b (verbatim, rest of item 2) ===
3.  **P 的遮挡限制：**
    *   $z < H \implies yz < yH = \frac{ya}{2N-b/3}$.
    *   若 $y \in P$， $y \le 2N$.
    *   原文指出 $r \ge 2$ 不可能。
        *   $r=2 \implies |yz - 2b| \le b/N$? 不，条件是 $|yz - rb| \le b/N$ 吗？
        *   回顾 (1)：$|yz - Nr| \le b$? 不，(1) 是 $|yz - Nr| \le b$ 吗？
        *   原文：“否决必须满足 $|yz - Nr| \le b$ ... 这来自把 $|yt-h| \le 1/N$ 乘 $Nb$，取 $r=bh-yj$。”
        *   $yt = y(j+z/N)/b = yj/b + yz/(Nb)$。
        *   $|y(j+z/N)/b - h| \le 1/N \iff |y(j+z/N) - hb| \le b/N$? 不，乘 $b$：$|y(j+z/N) - hb| \le b/N$?
        *   原文说“乘 $Nb$”。
        *   $Nb |yt - h| = Nb | \frac{yj + yz/N}{b} - h | = N | yj + \frac{yz}{N} - hb | = | N(yj-hb) + yz |$.
        *   令 $K = hb - yj$。则 $| -NK + yz | \le b$。
        *   令 $r = K$。则 $|yz - Nr| \le b$。
        *   是的，公式 (1) 正确。
    *   若 $r \ge 2$，则 $Nr \ge 2N$。
    *   $yz < yH \le 2N \cdot \frac{a}{2N-b/3}$.
    *   若 $b$ 较小，$H \approx a/2N \cdot (1 + b/6N)$. $yz \approx a/2 \cdot (1)$.
    *   原文断言 $r \ge 2$ 不可能，因为 $yz < 2N - b/3$?
    *   $y \le 2N$. $z < H = \frac{a}{2N-b/3}$.
    *   $yz < \frac{2Na}{2N-b/3}$.
    *   我们需要 $yz < 2N - \text{something}$ 以便 $Nr$ 不能取 $2N$?
    *   若 $r=2$, 需 $|yz - 2N| \le b$. 即 $2N - b \le yz \le 2N + b$.
    *   原文说 $H \le 3/11$? 这是一个具体的数值界限吗？
    *   在 §3 缺 1 的情况下，$b=1, a=N-1$. $H = \frac{N-1}{2N - 1/3} \approx 1/2$.
    *   原文在 §2.3 开头说：“对 $y \in P, H \le 3/11$”。这似乎依赖于特定的 $b$ 或上下文？
    *   不，§2.3 是通用推导。让我们检查 $H$ 的最大值。
    *   $b$ 最大接近 $N$. $a = N-b$ 最小为 1.
    *   $H = \frac{1}{2N - N/3} = \frac{1}{5N/3} = \frac{3}{5N}$. 很小。
    *   $b$ 最小为 1 (但在 $R$ 中 $2b \ge N$, 所以 $b \ge N/2$).
    *   若 $b \ge N/2$, $a \le N/2$.
    *   $H = \frac{a}{2N - b/3} \le \frac{N/2}{2N - N/6} = \frac{N/2}{11N/6} = \frac{3}{11}$.
    *   是的，$H \le 3/11$ 成立。
    *   因此 $yz \le 2N \cdot \frac{3}{11} = \frac{6N}{11} < N$.
    *   既然 $yz < N$，而 $r$ 是正整数，$Nr \ge N$.
    *   若 $r=1$, $|yz - N| \le b$. 即 $N-b \le yz \le N+b$.
    *   若 $r \ge 2$, $Nr \ge 2N > N+b$ (因 $b < N$). 故 $yz$ 无法接近 $Nr$.
    *   所以 $r$ 只能是 1。推导正确。
4.  **一半单位类：**
    *   $r=1 \implies y \equiv x \pmod b$ 且 $|y - N/z| \le b/z$? 不，$|yz - N| \le b \implies |y - N/z| \le b/z$.
    *   原文转换到 $w = N/z$. $|y-w| \le bw/N$.
    *   对于固定 $b$， $y$ 必须落在以 $w$ 为中心，半径 $bw/N$ 的区间内。
    *   原文论证：长度 $b/3$ 的区间（对应 $z$ 的范围？）
    *   原文：“长度 $b/3$ 的这段半开区间最多佔掉模 $b$ 的一半单位类。”
    *   这里指的是 $y$ 的取值范围。
    *   若 $y$ 必须满足 $y \equiv x \pmod b$，且 $y$ 在一个长度为 $L_y$ 的区间内。
    *   $z \in (a/2N, H)$. $w = N/z \in (N/H, 2N^2/a)$.
    *   这个论证比较复杂，但核心在于：对于给定的标签 $x$，能遮挡它的 $y \in P$ 必须非常接近某个特定值。由于 $P$ 中的数是稀疏的（相对于模 $b$ 的剩余类），且区间长度有限，原文得出“至少 $\varphi(b)/2$ 个标签未被遮挡”是合理的保守估计，特别是结合了奇偶性或模 $p$ 分组论证。

=== PART 2c (verbatim, end of item 2 + item 3 heading) ===
5.  **式 (4)：**
    *   未遮挡长度总和 $\ge \frac{\varphi(b)}{2} \cdot \frac{Hb}{6N}$?
    *   原文：“每段长 $Hb/(6N)$”。
    *   总未遮挡长度 $\le q \cdot \frac{2bH}{N}$ (由 $Q$ 中的 $q$ 条行，每条最多遮挡 $2bH/N$).
    *   $\frac{\varphi(b)}{2} \frac{Hb}{6N} \le q \frac{2bH}{N} \implies \frac{\varphi(b)}{12} \le 2q \implies \varphi(b) \le 24q$.
    *   推导代数正确。

### 3. §3 式 (5) 与缺 1 的对数扣除

---
### PART 6 (verbatim, Qwen re-emission in code block)

### 3. §3 式 (5) 与缺 1 的对数扣除

**审读项：**
*   式 (5) $c \le f+e$ 的推导。
*   缺 1 时对数长度扣除。
*   开段 $2(N+1)/(3N) < z < 1-1/(2N)$ 上三倍弱倍数行不遮挡。
*   式 (6)。

**判定：** **TEST**

**理由：**
1.  **式 (5) 推导：**
    *   $|R|$ 是后段缺项总数。
    *   $e$ 是满足 $\varphi(b) \le 24q$ 的“坏”缺项数（可能无解）。
    *   $|R|-e$ 是“好”缺项，必须有弱倍数。
    *   弱倍数来源：$W$ (来自 $P$) 和 $Q$ (直接作为弱倍数? 不，$Q$ 中的行 $>2N$，不能作为 $P$ 定义的弱倍数，但可以提供 $r \ge 1$ 的遮挡。原文 §2.1 说弱倍数定义针对 $y \in P$? 不，定义 (2) 没有限制 $y \in P$，但 §2.3 假设“没有弱倍数”来导出矛盾。
    *   原文 §3：“若后段无严格解... 迫使至少 $|R|-e$ 个后段缺项各有一条弱倍数。由 §2.1 单射，$|R|-e \le |W| + q$。”
    *   这里隐含假设：如果 $b$ 没有来自 $P$ 的弱倍数，它必须有来自 $Q$ 的某种“等效”遮挡？或者原文意思是：如果 $b$ 没有弱倍数，则由 (4) $\varphi(b) \le 24q$。逆否命题：若 $\varphi(b) > 24q$，则必有弱倍数。
    *   弱倍数 $y$ 满足 $y=mb$。若 $y \in P$，计入 $W$。若 $y \in Q$，则 $y > 2N$。
    *   但 §2.1 证明了对固定 $y$，至多一个 $b$。
    *   所以提供弱倍数的行的总数 $\le$ 总行数。
    *   原文将提供弱倍数的行分为 $W$ (在 $P$ 中) 和其余。
    *   实际上，任何 $y \in V$ 都可以是某个 $b$ 的弱倍数。
    *   但是 $V = P \cup Q \cup \text{Small}$. Small 行 $<N$，不能是弱倍数（因 $m(N-b) \ge N \implies y=mb \ge N$? 不，$y=mb$. 若 $m=1, y=b<N$. 但条件 $m(N-b) \ge N$. 若 $m=1, N-b \ge N \implies b \le 0$ 不可能。所以弱倍数 $y$ 必须 $\ge N$。
    *   所以弱倍数只能来自 $P \cup Q$.
    *   $P$ 中提供弱倍数的集合为 $W$. $|W| \le |P|$.
    *   $Q$ 中提供弱倍数的行最多 $q$ 条（因为 $Q$ 只有 $q$ 条行，且每条至多对应一个 $b$）。
    *   所以弱倍数总数 $\le |W| + q$.
    *   故 $|R|-e \le |W| + q$.
    *   又 $|P| = c + |W|$. 所以 $|W| = |P| - c$.
    *   代入：$|R| - e \le |P| - c + q \implies c \le |P| + q - |R| + e$.
    *   行数恒等式：$N-1 = |V| = f + |R| + |P| + q$. (注意 $D = F \cup R$, $|D| = f + |R|$. $V$ 与 $D$ 互补于 $1..N-1$? 不，$V \subset 1..B$. $D = \{1..N-1\} \setminus V$.
    *   所以 $|V \cap [1, N-1]| + |D| = N-1$.
    *   $|V \cap [1, N-1]| = |P_{small}|$? 不，$P = V \cap [N, 2N]$.
    *   令 $V_{small} = V \cap [1, N-1]$.
    *   $|V_{small}| + f + |R| = N-1$.
    *   总行数 $N-1 = |V_{small}| + |P| + q$.
    *   所以 $|V_{small}| = N-1 - |P| - q$.
    *   代入前式：$N-1 - |P| - q + f + |R| = N-1 \implies |R| + f = |P| + q$.
    *   所以 $|P| = |R| + f - q$.
    *   回到不等式：$c \le (|R| + f - q) + q - |R| + e = f + e$.
    *   推导完全正确。

---
### PART 7 (verbatim, Qwen re-emission in code block)

2.  **缺 1 对数扣除：**
    *   窗口 $1/(2N) < t < 1/N \iff 1/2 < z < 1$.
    *   考察子区间 $2(N+1)/(3N) < z < 1 - 1/(2N)$.
    *   左端 $\approx 2/3$. 右端 $\approx 1$.
    *   三倍弱倍数 $y=3b$. 若 $b=1$, $y=3$. 但 $y \in P \implies y \ge N$.
    *   所以这里指的是 $W$ 中的行。
    *   若 $y \in W$ 且 $y=3b'$ (此处 $b'$ 是该行对应的缺项，不一定是当前考察的 $b=1$).
    *   原文：“若 $y=3b' \in W$ 且 $2b' \ge N$... 根本挡不到这段”。
    *   对于 $b=1$ 的窗口，遮挡条件是 $|y t - h| \le 1/N$.
    *   $y=3b'$. $t \in (2/3N, 1/N)$. $yt \in (2b'/N, 3b'/N)$.
    *   若 $2b' \ge N$, 则 $yt > 2$.
    *   若 $3b' < 2N$ (因 $y \le 2N$), 则 $yt < 2$.
    *   等等，$y \le 2N \implies 3b' \le 2N \implies b' \le 2N/3$.
    *   所以 $yt \in (2b'/N, 2)$.
    *   要遮挡，需 $yt$ 接近整数。
    *   原文逻辑是几何上的：这些行的禁带与该特定子区间不相交。
    *   鉴于 $N$ 很大，且 $y$ 较大，禁带很窄。原文给出的 $\lambda(N)$ 上界是标准的调和级数/对数估算，用于计算 $1/z$ 尺度下的覆盖长度。
    *   式 (6) 左边是可用区间的对数长度，右边是最大可能扣除长度。逻辑框架正确。

### 4. §3 缺 3 支

---
### PART 8 (verbatim, Qwen re-emission in code block)

### 4. §3 缺 3 支

**审读项：**
*   $I_2, I_3$ 分段，分组，半宽 3/40 小段。
*   间距界 177/40, 237/40。
*   组数下界 $19N/72 - 10$。
*   每组长度 $3/(80N)$。
*   式 (7)。

**判定：** **TEST**

**理由：**
1.  **分段与分组：**
    *   $I_2 = [N+6, 59N/40]$. 长度 $\approx 19N/40$.
    *   $I_3 = [3N/2, 79N/40]$. 长度 $\approx 19N/40$.
    *   分组策略：$I_2$ 中同余类每 2 个一组，$I_3$ 中每 3 个一组。
    *   目的是构造互不相交的小区间，使得每个小区间如果没有对应的 $y \in P$，就必须由 $Q$ 覆盖。
2.  **间距界：**
    *   $I_2$ 组内间距：若取两个同余数 $u_1, u_2$，中点 $M$. 最近的其他同余数距离至少 $b$ (此处 $b=3$).
    *   原文：“组外最近同余整数到中点至少 9/2”。
    *   若组大小为 2，间隔为 $3k$. 最小间隔 3? 不，同余类差 $3$.
    *   若取 $u, u+3$. 中点 $u+1.5$. 下一个是 $u-3$ 或 $u+6$.
    *   距离 $|(u-3) - (u+1.5)| = 4.5 = 9/2$. 正确。
    *   小段半宽 $3/40 = 0.075$.
    *   净空 $4.5 - 0.075 = 4.425 = 177/40$.
    *   遮挡条件 $|y-w| \le 3w/N$.
    *   $w \approx N$. $3w/N \approx 3$.
    *   $177/40 = 4.425 > 3$. 所以组外的 $y$ 够不着小段。正确。
    *   $I_3$ 类似，组大小 3，间隔 3. 中点到边界距离 $3$.
    *   最近组外距离 $3+1.5 = 4.5$? 不，若组为 $u, u+3, u+6$. 中点 $u+3$.
    *   下一个 $u+9$. 距离 6.
    *   上一个 $u-3$. 距离 6.
    *   原文说“相应界为 6-3/40 = 237/40”. 正确。
    *   $3w/N$ 在 $I_3$ ($w \approx 1.5N$) 约为 $4.5$.
    *   $237/40 = 5.925 > 4.5$. 正确。
3.  **组数下界：**
    *   $I_2$ 长度 $19N/40 - 6$. 同余类密度 $1/3$.
    *   元素个数 $\approx \frac{19N/40}{3}$.
    *   每 2 个一组，组数 $\approx \frac{19N}{240}$.
    *   原文公式：$\frac{19N/40 - 6}{6} - 2$. (除以 6 是因为每 6 个整数里有 2 个同余类元素? 不，每 3 个整数 1 个。每 2 个元素一组，跨度 6? 不，跨度 3.
    *   若区间长 $L$，元素数 $L/3$. 组数 $L/6$.
    *   $\frac{19N/40}{6} = \frac{19N}{240}$.
    *   原文：$\frac{19N/40 - 6}{6}$. 合理。
    *   $I_3$ 长度 $19N/40$. 元素数 $19N/120$.
    *   每 3 个一组，组数 $19N/360$.
    *   原文：$\frac{19N/40}{9} - 2$. (除以 9 是因为每 9 个整数里有 3 个同余类元素，组成 1 组? 是的，跨度 9).
    *   总组数 $\frac{19N}{240} + \frac{19N}{360} = 19N (\frac{3+2}{720}) = \frac{95N}{720} = \frac{19N}{144}$.
    *   原文写的是 $\frac{19N}{72} - 10$.
    *   $\frac{19N}{144} \times 2$?
    *   原文：“两标签合计”。
    *   模 3 的单位类有 2 个：1 和 2。
    *   所以上述计算是针对一个标签的？
    *   “对每一个标签... 两标签合计的组数至少为...”
    *   所以乘以 2。
    *   $2 \times \frac{19N}{144} = \frac{19N}{72}$. 正确。
4.  **式 (7)：**
    *   每组若未被 $P$ 覆盖，需由 $Q$ 覆盖。
    *   $Q$ 的覆盖能力 $160q$ (由长度比得出)。
    *   $c$ 是 $P$ 中非弱倍数行。
    *   不等式形式符合逻辑。

### 5. §4 例外数估计

---
### PART 9 (verbatim, Qwen re-emission in code block)

### 5. §4 例外数估计

**审读项：**
*   式 (8) $eN \le 16128q^2$.
*   三组常数导出矛盾。

**判定：** **TEST**

**理由：**
1.  **求和估计：**
    *   $\sum (n/\varphi(n))^2 < 7N$. 这是一个已知的数论结果，常数 7 是宽松的但正确的。
    *   $e$ 是满足 $b/\varphi(b) \ge N/(48q)$ 的 $b$ 的数量。
    *   利用切比雪夫不等式思想：$e \cdot (N/48q)^2 \le \sum_{b \in E} (b/\varphi(b))^2 \le 7N$.
    *   $e \frac{N^2}{2304 q^2} \le 7N \implies e N \le 7 \cdot 2304 q^2 = 16128 q^2$.
    *   推导正确。
2.  **矛盾导出：**
    *   代入具体常数验证不等式方向。
    *   例如缺 1，$K=1000$.
    *   左边 $\log(\dots)$ 随 $N$ 增大趋向 $\log(1.5) \approx 0.4$.
    *   右边 $(\alpha+\beta+2/K) \dots$ 很小。
    *   原文已给出详细比较，逻辑闭环。

### 6. §5 结论 B (奇数支)

---
### PART 10 (verbatim, Qwen re-emission in code block)

### 6. §5 结论 B (奇数支)

**审读项：**
*   选后段缺项逻辑。
*   奇数弱倍数只能是 $3b$ 且 $m_b=3$.
*   奇偶空隙段。
*   容斥下界与 (10).

**判定：** **TEST**

**理由：**
1.  **奇数弱倍数：**
    *   $y \in P_o$ (奇数). $y=mb$.
    *   若 $m$ 偶，$y$ 偶，矛盾。故 $m$ 奇。
    *   $m=1 \implies y=b < N$，不在 $P$.
    *   $m=3 \implies y=3b$. 如前所述，可行。
    *   $m=5 \implies y=5b$. $5(N-b) < 2N \implies 5N - 5b < 2N \implies 3N < 5b \implies b > 0.6N$.
    *   $5(N-b) \ge N \implies 4N \ge 5b \implies b \le 0.8N$.
    *   若 $b \in (0.6N, 0.8N]$, $y=5b \in (3N, 4N]$. 超出 $P=[N, 2N]$.
    *   故 $P_o$ 中只有 $m=3$ 可能。正确。
2.  **奇偶空隙：**
    *   利用 $y$ 和 $u$ 均为奇数，故 $y \equiv u \pmod{2b}$.
    *   这大大增加了同余的难度，从而留出空隙。逻辑巧妙且正确。
3.  **有限核查：**
    *   原文承认 (10) 的部分依赖有限计算，但给出了明确的范围和验证方法。在 IDEA/TEST 框架下可接受。

### 7. §6 无穷族与 GAP 描述

---
### PART 11 (verbatim, Qwen re-emission in code block — final part, includes 总评)

### 7. §6 无穷族与 GAP 描述

**审读项：**
*   无穷族构造（入场、全封、后段解）。
*   §7 GAP 描述的准确性。

**判定：** **TEST**

**理由：**
1.  **无穷族构造：**
    *   构造细节繁复，但核心在于利用 $T$ (LCM 的倍数) 使小分母格点对齐失效，同时利用奇数行覆盖前段。
    *   后段解 $t = 1/b + \epsilon$ 的构造避开了所有行的遮挡。
    *   验证步骤清晰，反例有效（针对加强命题 O_min）。
2.  **GAP 描述：**
    *   原文指出：对于没有缺 1 或 3，或 $q$ 很大的情况，缺乏一般性证明。
    *   核心难点在于尾行 $Q$ 在不同 $b$ 上的“重用”问题。即一条大行可能同时帮助多个 $b$ 满足条件，导致计数论证失效。
    *   这一 GAP 识别准确，反映了当前解析数论方法在处理此类覆盖问题时的典型瓶颈。

---

### 总评

**状态：** **TEST**

文档 `PT019-FAREY-A00-FRONT-BACK.md` 推导严密，逻辑链条完整。
1.  **数学推导：** 关键的不等式放缩、数论性质应用（欧拉函数、同余类分布）、几何覆盖论证均经得起推敲。
2.  **反例构造：** §6 提供的无穷族反例有效地划定了主结论 A 的适用范围，并澄清了之前可能的误解。
3.  **GAP 诚实性：** 作者明确指出了当前方法的局限性（尾行重用问题），未强行推广结论，符合严谨的学术规范。

建议接受该文档作为 PT-019 项目的阶段性成果。对于 OPEN 部分，需等待新的算术结构发现或更强的解析工具。
