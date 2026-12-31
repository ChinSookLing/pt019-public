# Qwen answer — PT-019 最后一道门 咨询卡 (A10 Qwen)

Source: https://chat.qwen.ai/c/e2dd9e49-d1b5-49d9-9c80-d3751022ddc1 (chat title "PT-019 Final Gate Card")
Status on page: "Thinking completed" — final answer finished (retrieved read-only 2026-12-21 ~22:56 +08; nothing sent, composer left empty).
Attachments in the user turn: PT019-ADVICE-CARD.md (2.3 KB), PT019-R63-E.md (11.7 KB), R63-FINAL-RULING-summary.md (487.0 B)
User turn text: PT-019｜最后一道门 咨询卡（A10 Qwen）。请按 PT019-ADVICE-CARD.md 回答 1–3。关网（WEB OFF），不写暴力程序，不扩样。终端公式（TF）OPEN · 不上墙、不改台账

Final answer, verbatim (copied via the page's Copy button; Markdown/LaTeX as delivered by Qwen).
Note: the tool's clipboard read caps at ~2.5 KB, so the last section (3) below is transcribed from the rendered page text/MathML instead of the copied markdown; wording is verbatim, math shown as rendered.

---

# PT-019｜最后一道门 咨询卡回函（A10 Qwen）

WEB OFF · 只思路，不裁定 · 不扩样、不写搜索程序 · 不上墙、不改台账
标注仅用 TEST / GAP / IDEA；PROOF 归 A00。

---

## 1 站哪一边

**IDEA｜第三条路：用 Hesper 的"canonical 段"当舞台，接受 Astra 的"失败共存"当目标，但换坐标系。**

理由两句：

* 条件下降已 PROOF ⇒ "每个真子段都有失败边"与 ¬E_N 等价。直接问"失败理由能否共存"，量词仍是 ∃段∀边，属绕圈。
* Hesper 的段是 canonical（由 N 决定，不由链决定），本身**没有**共同选择问题；R64 的教训不是"选错段"，而是**没有先算出成功段必须长什么样**。所以先做形状的必要条件，再谈共存。

我主张的新坐标只有三个整数：**内点数 k、去重标签数 r、归一化位置的分母 δ**。

---

## 2 机制骨架

### (A) TEST｜量词交换：边 → 行（充分侧）

由 (1) 直接相加：若段内**每一行**满足
$$G_v\ \ge\ \tfrac{r+1}{N}\,s_v,$$
则 (3) 对该段**所有边**自动成立。取 §6 前缀 $P=D/B$（$t=1/(2B)$，$2B\le N$ 故为强制切点；且 $2B\mid v_b\mid D$ 保证 $P$ 为偶整数）：
$$G_v=\tfrac{s_v}{B}\gcd(v,BK_v)\ \ge\ \tfrac{D}{\mathrm{lcm}(B,v)} \Longrightarrow \boxed{N\gcd(v,B)\ \ge\ B(r+1)}\ \text{逐行成立即下降}.$$
两条附带结构（可核）：前缀内除原点行 $v_{\min}$（同中心留最宽）外**每行 $v\ge 2B$**；对每个 $m\in[2B,N]$，$t=1/m$ 是强制点且其行被 $m$ 整除。

### (B) TEST｜形状必要条件（主推，必要侧）

令 $t_i=(x_i-x_a)/P\in[0,1/2]$，$\delta_i=\mathrm{denom}(t_i)$。由 (2) 的贝祖条件 $\delta_i\mid z_{v_i}$，故 $1/z_{v_i}\le 1/\delta_i$。

1. **求和预算**：把 (3) 沿全段相加，用 $G_{v_a}\le P,\ G_{v_b}\mid P/2$：
$$\sum_{\text{内点}}\frac1{z_{v_i}}\ >\ \frac{r-2}{4}.$$
2. **位置互异**：$(0,1/2)$ 内分母为 $\delta$ 的位置恰 $\varphi(\delta)/2$ 个 ⇒ $\sum 1/z\le S(k):=$ 取 $k$ 个最小分母位置之和。贪心可算：$S(1)=\frac13,\ S(2)=\frac13+\frac14,\ S(3)=+\frac15,\ S(4)=+\frac15$，此后斜率 $\le 1/6$，故 **$k\ge4\Rightarrow S(k)<k/4$**，且 $S(k)=\Theta(\sqrt k)$。
3. **首末边**：$(r+1)t_1<1+1/z_1$ 与 $(r+1)(\tfrac12-t_k)<1/z_k+\tfrac12$，整数化给 $z_{\text{首}}\ge r+1,\ z_{\text{末}}\ge r$。
4. **邻边禁同行**：相邻两点同标签 $z$ ⇒ $\Delta\ge P/z$，(3) 要 $(r+1)<2$，不可能。
5. **标签 Farey 条件**：$\Delta_i\ge 1/\mathrm{lcm}(z_i,z_{i+1})$ 代入 (3)：
$$(r+1)\gcd(z_i,z_{i+1})<z_i+z_{i+1},$$
与原链的 $N\gcd(q_i,q_{i+1})<q_i+q_{i+1}$（$q_i=\mathrm{denom}(x_i/D)\mid v_i$）同型——下降目标必须**和原链一样紧**。

### (C) TEST｜两条推论与校准

* **无重复行的段一律失败**：每行至多一次且标签互异 ⇒ $r=k+2$、$\delta=z$；$k\ge4$ 被预算+计数杀；$k=1,2,3$ 用首末标签界手算：$\frac1{4}\le\frac14$、$\frac15+\frac14<\frac12$、$\frac16+\frac13+\frac15<\frac34$，全失败。
* **一般段必须重数大**：$r-2<4S(k)=O(\sqrt k)$，即 $k\gtrsim r^2/10$，且重复只能非相邻。
* **校准（说明机制不空）**：整链 $r=N-1$ 满足 (3)，代入给 $\ell\gtrsim N^2/10$，与强制 Farey 点数 $\approx 0.15N^2$ 同阶。

### (D) IDEA｜舞台应当换

成功段的画像 = **小 $z$ 的粗格点 + 大量非相邻重复**；前缀语言就是 $\gcd(v,BK_v)$ 大。相邻 Farey 间隙恰是最坏舞台（内点分母 $>N$、重复少）；应转向 **$B$ 接近 $N/2$ 的短前缀 + 大速度**（行重数 $\approx v/2B$），再用 (A) 的纯整除式与"整链用满全部行、$\gcd(v,K_v)=1$"对撞。

**为何不是共同选择换包装**：(A) 是单向充分、逐行、无边量词；(B)(C) 是 ∀段 的必要条件，只依赖 $(k,r,\delta)$，不含 $V$、不含逐边挑选；剩余 ∃ 只落在由 $N$ 固定的 canonical 清单上。

---

## 3 最可能失败的第一步

GAP｜(B)→(C) 的那一步：我只有 r 的上界，没有下界。 一旦段内标签合并或行重复使 r 降到 2+4S(k) 以下，预算不等式自动成立，筛子失效——而"重数大"恰是 (C) 要求的成功画像，机制在这里自我抵消，回到 R58–R64 的老墙。

次级断点：

* (A)：r ≈ N−1 时条件退化为"前缀内所有行 B ∣ v"，而原点行 v_min 几乎必然破坏它；且我把 K_v 的信息整个丢了（gcd(v, B·K_v) ≥ gcd(v, B) 这一步最损耗）。
* (C) 的 k ≤ 3 手算用了端点行只在端点出现时 z = 1, 2 的赋值；上界方向安全，但重复端点行的情形请 A00 单独核。

一般选段与 E_N 仍 GAP。TF OPEN，未动台账。
