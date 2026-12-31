## PT019 R36 side card S1 → DeepSeek (2026-12-19)
- Signed in to chat.deepseek.com via saved Google login [redacted] (hCaptcha shape-drag solved on the DeepSeek sign-in page; Google password filled from vault secret 28ad9f1d-e1a7-497e-b882-ff54b80332a2).
- Reached https://chat.deepseek.com/ (new chat, empty).
- Card sent successfully. Chat URL: https://chat.deepseek.com/a/chat/s/b65edbd2-b416-496d-8f19-fffe1d34ac1f
- DeepThink ON, Search OFF at send time. Status: Thinking stream running.

---

## 任务完成状态（2026-12-19）

- 聊天 URL：https://chat.deepseek.com/a/chat/s/b65edbd2-b416-496d-8f19-fffe1d34ac1f
- 聊天标题：三秩安全常数讨论
- DeepThink：开（Thought for 93 seconds，思考块已折叠）；Search：关
- 回答已完整生成（页面显示 Read aloud / Usage cost 等操作按钮，无"停止生成"控件）
- 未出现用量限制或错误；未出现循环

## DeepSeek 最终回答（页面 Copy 按钮导出的 Markdown，前 2802 字符，工具在约 2.8k 处截断）

记号统一：对实数 \(y\) 记
\[
\|y\|:=\operatorname{dist}(y,\mathbb Z),\qquad
\alpha(A):=\max\{\min_{1\le i\le n}\|x_i\|:\ x\in[0,1]^n,\ Ax\in\mathbb Z^r\}.
\]
因 \(x_i\in[0,1]\) 时 \(\|x_i\|=\frac12-|x_i-\frac12|\)，故 \(\delta(A)=\frac12-\alpha(A)\)，所以 \(\delta(A)\le \frac3{10}\Longleftrightarrow\alpha(A)\ge \frac15\)。以下按此翻译。

## Q1
### 1. 子情形 \(n=4\)：TEST（不依赖 \(r=2\) 命题 A）
设 \(A\) 为 \(3\times4\) 整数矩阵，秩 \(3\)，且删去任一列后秩仍为 \(3\)。其零空间是一维，取本原整数向量 \(u=(u_1,u_2,u_3,u_4)^T,\ Au=0\)。"删去任一列后秩仍为 \(3\)"等价于每个 \(u_i\neq0\)；反之若 \(u_i\neq0\)，则 \(c_i=-\frac1{u_i}\sum_{k\ne i}u_kc_k\)，故删去 \(c_i\) 仍张成秩 \(3\)。

对任意 \(t\in\mathbb R\)，令 \(x_i(t)=\{t u_i\}\in[0,1]\)，则 \(A x(t)=-A\lfloor tu\rfloor\in\mathbb Z^3\)。因此只需四跑者孤跑定理（四整数孤跑引理：对任意非零整数 \(v_1,\dots,v_4\)，存在 \(t\) 使 \(\min_i\|v_i t\|\ge\frac15\)；孤立跑者猜想 4 个速度的标准已证情形，可按 \(v_i\) 取绝对值、去重、排序后用圆周区间覆盖手验，不涉及秩 2 命题 A）。

代入 \(v_i=u_i\) 得 \(\alpha(A)\ge1/5\)，从而 \(\delta(A)\le\frac12-\frac15=\frac3{10}\)。故所有秩 3、无余列的 4 列矩阵均满足 Q1 结论。

等价的更一般表述：若 \(A\) 有一个 4 列满秩子矩阵 \(B\)，其零空间本原向量四个坐标均非零，且其余列可配成 \(\sum_{i\notin J}c_i\in 2\mathbb Z^3\)，则把其余坐标全取 \(1/2\) 后归约到 4 列论证；此推广仍不依赖命题 A。

### 2. 一般 \(n>4\)：GAP
零空间维数 \(n-3\ge2\)，问题不再是单参数相位 \(\|u_i t\|\)，而是高维子环面 \(K_A=\{x\bmod 1: Ax\equiv0\pmod{\mathbb Z^3}\}\) 与中心方盒 \([1/5,4/5]^n\) 的交。现有推导无法把一般 \(n\) 归约到 \(n=4\)，也无法给出反例。Q1 子情形 n=4：TEST；Q1 一般情形：GAP（OPEN）。

## Q2
### 1. 下界例的精确性：TEST
\(A=\begin{pmatrix}-2&1&0&0\\-3&0&1&0\\-4&0&0&1\end{pmatrix}\)，条件等价于 \(x_2\equiv2x_1,\ x_3\equiv3x_1,\ x_4\equiv4x_1\pmod1\)；令 \(t=x_1\) 得相位 \(t,2t,3t,4t\)。秩 3、删任一列仍秩 3、零空间本原向量 \(u=(1,2,3,4)\)。证明 \(\max_t\min_{k}\|kt\|=1/5\)：下界 \(t=1/5\)；反向若四距离都 \(>1/5\)，对称设 \(t\in[0,1/2]\)，(1) \(\|t\|>1/5\) 迫使 \(t\in(1/5,1/2]\)；(2) \(\|2t\|>1/5\) 排除 \(2t\in(4/5,1]\)，故 \(t<2/5\)；(3) \(\|3t\|>1/5\) 迫使 \(t<4/15\)；(4) 此时 \(4t\in(4/5,16/15)\) 到整数距离必 \(<1/5\)，矛盾。故 \(\delta(A)=3/10\)，任何统一 \(c\) 必有 \(c\ge3/10\)。

### 2. "\(1/5\) 是否就是最优常数"：GAP，且等价于 Q1
若 Q1 成立则 \(\alpha_{\rm opt}(3)=1/5,\ \delta_{\rm opt}(3)=3/10\)；若 Q1 不成立则存在 \(\alpha(A)<1/5\) 的矩阵，最优常数更小。结论：下界例 TEST；"1/5 是否最优" GAP（条件等价于 Q1）。

## Q3
给出两个明确充分条件。第一个不依赖命题 A，第二个依赖 \(r=2\) 命题 A。

**条件一：\(n=4\)（或可归约到 4 列）：TEST，不依赖命题 A。** 如上 Q1 所证；更一般地若存在四列子矩阵 \(B\) 满足无余列，且其余列之和为偶整数向量，则其余坐标置 \(1/2\) 后归约。

**条件二：存在 \(g\ge2\) 的本原倍数列，且商投影满足秩 2 无余列：TEST，依赖命题 A。** 充分条件：存在一列 \(c_j=gp\)，\(p\in\mathbb Z^3\) 本原、\(g\ge2\)，且对删去第 \(j\) 列的 \(A^{(j)}\) 取整数 \(2\times3\) 矩阵 \(Q\) 满足 \(\ker_{\mathbb R}Q=\mathbb R p,\ Q(\mathbb Z^3)=\mathbb Z^2\)，则 \(D:=QA^{(j)}\) 为 \(2\times(n-1)\) 整数矩阵，假定其秩 2 且删任一列后仍秩 2。证明：对 \(D\) 应用 \(r=2\) 命题 A，存在 \(x_i\in[1/4,3/4]\ (i\ne j)\) 使 \(Dx^{(j)}\in\mathbb Z^2\)；取 \(y\in\mathbb Z^3\) 使 \(Qy=Q(A^{(j)}x^{(j)})\)，则 \(A^{(j)}x^{(j)}=y+\lambda p\)；只调节 \(x_j=t\)，总方程 \(Ax=y+(\lambda+gt)p\)，因 \(p\) 本原需 \(\lambda+gt\in\mathbb Z\)，即取整数 \(m\in[\lambda+g/5,\ \lambda+4g/5]\)，该闭区间长度 \(3g/5\ge6/5>1\) 必含整数，故 \(x_j=t\in[1/5,4/5]\)，其余坐标 \(\in[1/4,3/4]\subset[1/5,4/5]\)，于是 \(\alpha(A)\ge1/5,\ \delta(A)\le3/10\)。第 1 步明确依赖 \(r=2\) 命题 A；第 2 步只用 \(p\) 本原与 \(g\ge2\)。

**汇总（页面表格）**：Q1 子情形 n=4 — TEST（四跑者孤跑引理给出 \(\alpha(A)\ge1/5\)，不依赖命题 A）；Q1 一般情形 — GAP（高维子环面归约缺失；无证明，无反例）；Q2 下界例 — TEST（精确 \(\alpha=1/5,\delta=3/10\)）；Q2 最优性 — GAP（若 Q1 真则为最优，否则未知）；Q3 条件一 — TEST（\(n=4\) 或可偶数归约到四列，不依赖命题 A）；Q3 条件二 — TEST（存在本原倍数列 \(gp,\ g\ge2\)，商投影秩 2 无余列；依赖命题 A）。

因此目前可确定的是：\(3/10\) 这个界不能被任何统一常数缩小（下界例已证），但它是否对所有秩 3 无余列矩阵都成立，仍正是 Q1 的开放缺口。
