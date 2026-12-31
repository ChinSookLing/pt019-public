# PT019-R7-ODD-A10 — Qwen 席回复存档

- 站点：chat.qwen.ai（Qwen3.7-Plus，Thinking 模式，Web search 未开启 / WEB OFF，新会话）
- 会话地址：https://chat.qwen.ai/c/1204632e-f5f2-4b9d-88f6-0bb45c16ffa8
- 会话标题（站点自动生成）：同号连段上界安全集测度
- 上传附件：/workspace/work/tfn-tasks/r7rank/PT019-R7-ODD-FABLE.md（13.8 KB）、/workspace/work/tfn-tasks/r7rank/Odd.md（6.4 KB）
- 发送内容（逐字）：

PT019-R7-ODD-A10 Qwen 审读（来源：Fable 席回卡 PT019-R7-ODD-FABLE sha 08321b8f，审的是 A00 RANK 包 49afd009 的 Odd.md；经 A03 Hesper 转）。只审 Fable 卡 §7 的新提议：不看秩、改看系数“同号连段”长度的上界，及其推论“若没有任何一行的两倍等于其余各行的带号和（每行至多用一次），则 n≥39 时安全集有正测度，不论秩多大”。请逐步重推 §7 的证明与 39 这个常数；指出它与 Odd.md 定理 A 何时谁更好；若能反驳交首个错式与具体数据。只用纸面推导，不写暴力程序。简体中文，逐项标 TEST / GAP / COUNTEREXAMPLE / IDEA。终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账

- 回复完整（未被截断，无需“继续”；无循环）。以下第 0–4 节为站点 Copy 按钮复制的 Markdown 原文（站点复制到 “- 高秩单块（$r \ge 3$）：RL” 处止于复制缓冲区上限）；其后至结尾按页面渲染文本逐字记录（行内公式按其 LaTeX 与渲染文本并记）。

---

# PT019-R7-ODD-Qwen 审读：Fable §7 "同号连段"提议

## 0 结论

| 对象 | 结论 |
|---|---|
| §7 恒等式 $Z = Z_i(1-\rho_i)$ | TEST 成立 |
| 命题 RL：$Z_i/Z \le c(\ell_i)$ | TEST 成立 |
| 推论 RL-2：无"两倍可表"则 $n\ge39$ | TEST 成立，39 正确 |
| 与定理 A 的比较 | TEST 基本成立，表格有 ±1 笔误 |
| 限度自述 | TEST 诚实 |

---

## 1 恒等式重推

$P_i(x) = \prod_{j\ne i}(1-x^{v_j}) = \sum_\beta p_\beta x^\beta$。

$1-\cos(2\pi v_j t) = (1-x^{v_j})(1-x^{-v_j})/2$，其中 $x = e^{2\pi i t}$。

$W_i = \prod_{j\ne i}(1-\cos(2\pi v_j t)) = 2^{-(d-1)} P_i(x)P_i(x^{-1})$。

周期平均取常数项：$Z_i = 2^{-(d-1)}\sum_\beta p_\beta^2$。✓

$P(x) = P_i(x)(1-x^{v_i})$，故 $c_\gamma = p_\gamma - p_{\gamma-v_i}$。

$Z = 2^{-d}\sum_\gamma c_\gamma^2 = 2^{-d}\sum_\beta(p_\beta - p_{\beta-v_i})^2$
$= 2^{-d}[2\sum p_\beta^2 - 2\sum p_\beta p_{\beta-v_i}]$
$= 2^{-(d-1)}\sum p_\beta^2 \cdot [1 - \rho_i] = Z_i(1-\rho_i)$。✓

$d + D/Z = \sum_i Z_i/Z = \sum_i \frac{1}{1-\rho_i}$。✓

**TEST**：恒等式精确，无放缩。

---

## 2 命题 RL 重推

按模 $v_i$ 分类，每个剩余类 $r$ 给出序列 $q_k = p_{r+kv_i}$。

$\sum(p_\beta - p_{\beta-v_i})^2 = \sum_r \sum_k (q_k - q_{k-1})^2$。

相邻异号时 $(q_k - q_{k-1})^2 \ge q_k^2 + q_{k-1}^2$，等价于插入零。序列被切成同号段，段长 $\le \ell_i$。

长 $L$ 的段（两端为零）上，$\sum_{k=1}^L (q_k - q_{k-1})^2$ 是 $L$ 阶三对角阵 $T_L$（对角 2，次对角 -1）的二次型。

$T_L$ 的最小特征值 $= 2 - 2\cos(\pi/(L+1)) = 4\sin^2(\pi/(2(L+1)))$。

故 $\sum(q_k - q_{k-1})^2 \ge 4\sin^2(\pi/(2(L+1)))\sum q_k^2 \ge 4\sin^2(\pi/(2(\ell_i+1)))\sum q_k^2$。

对所有剩余类求和：
$\sum(p_\beta - p_{\beta-v_i})^2 \ge 4\sin^2(\pi/(2(\ell_i+1)))\sum p_\beta^2$。

$Z = 2^{-d}\sum(p_\beta - p_{\beta-v_i})^2 \ge 2\sin^2(\pi/(2(\ell_i+1))) \cdot 2^{-(d-1)}\sum p_\beta^2 = 2\sin^2(\pi/(2(\ell_i+1))) \cdot Z_i$。

$Z_i/Z \le \frac{1}{2\sin^2(\pi/(2(\ell_i+1)))} = c(\ell_i)$。✓

**TEST**：$c(1)=1, c(2)=2, c(3)=2+\sqrt{2}, c(4)=3+\sqrt{5}$ 均正确。$c(\ell) \le (\ell+1)^2/2$ 由 $\sin x \ge 2x/\pi$ 得出。✓

---

## 3 推论 RL-2 重推：39 的来源

**"相邻同号 ⇒ 奇数项关系"**：

$p_\beta, p_{\beta-v_i}$ 同号非零 ⇒ 存在子集 $S_1, S_2 \subset \{1,\ldots,d\}\setminus\{i\}$，$\sum_{S_1} v_j = \beta$，$\sum_{S_2} v_j = \beta-v_i$，$|S_1| \equiv |S_2| \pmod{2}$。

$\sum_{S_1} v_j - \sum_{S_2} v_j = v_i$，项数 $|S_1|+|S_2|+1$ 为奇数。✓

故无奇数项关系 ⇒ $\ell_i = 1$ 对所有 $i$ ⇒ $\sum c(\ell_i) = d = n-1$。

$n-1 \le n^2/20 \Rightarrow n^2 - 20n + 20 \ge 0 \Rightarrow n \ge 10+\sqrt{80} \approx 18.94 \Rightarrow n \ge 19$。✓（与 $r=0$ 一致）

**"长 ≥ 3 的同号段 ⇒ $2v_i$ 可表"**：

$p_{r+(k-1)v_i}, p_{r+kv_i}, p_{r+(k+1)v_i}$ 同号非零 ⇒ 存在 $S_1, S_3$，$\sum_{S_3} v_j - \sum_{S_1} v_j = 2v_i$。

令 $A = S_3\setminus S_1, B = S_1\setminus S_3$，则 $2v_i = \sum_A v_j - \sum_B v_j$，每行至多用一次。✓

故无"两倍可表" ⇒ $\ell_i \le 2$ ⇒ $\sum c(\ell_i) \le 2d = 2(n-1)$。

$2(n-1) \le n^2/20 \Rightarrow n^2 - 40n + 40 \ge 0 \Rightarrow n \ge 20+\sqrt{360} \approx 38.97 \Rightarrow n \ge 39$。✓

**TEST**：39 正确，推导无缺口。

---

## 4 与定理 A 的比较

Fable 表格中"定理 A：$d+f(r)$"列，我重算得：

| $m$ | $d$ | $r$ | $f(r) = \frac{2^{r+1}}{r+2}A(r)$ | $d+f(r)$（我算） | Fable 写 |
|---|---|---|---|---|---|
| 3 | 4 | 2 | $8 \cdot \frac{9/4}{4} = 4.5$ | 8.5 | 9.5 |
| 4 | 6 | 3 | $16 \cdot \frac{27/4}{5} = 21.6$ | 27.6 | 28.6 |
| 5 | 8 | 4 | $32 \cdot \frac{67/4}{6} \approx 89.33$ | 97.33 | 98.3 |

**GAP**：Fable 表格每行多 1，疑为笔误（可能把 $d$ 算成 $2m-1$ 而非 $2m-2$）。但不影响"RL 在高秩单块时远优于定理 A"的结论，因为差距是指数级的。

**TEST**：
- 高秩单块（$r \ge 3$）：RL 每层加约 5.4，定理 A 每层乘约 4。RL 胜。
- 低秩（$r \le 2$）或小块拼接：定理 A 胜。例：$(1,2,3)\cdot 7^j$ 三块，精确值 12，定理 A 给 12，RL 给 18。

**IDEA**：两者都是 $d + D/Z$ 的上界，可取小者。Fable 已指出这一点。

---

## 5 限度自述

**TEST**：Fable 诚实指出：
1. 仍是正测度路线，非冻结。
2. $(1,\ldots,n-1)$ 连段随 $n$ 变长，RL 判据失效（本该如此）。
3. 小列上 RL 是精确值的 1–6.8 倍。
4. 只在小规模 TEST，未形式化。

---

## 6 总结

§7 的提议逻辑严密，39 正确。与定理 A 互补：RL 攻高秩单块，定理 A 攻低秩或多块。Fable 表格有 ±1 笔误，但不影响实质结论。

TF-N OPEN · WEB OFF · 不改 P、Q 或题目
