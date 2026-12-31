# PT-019 · LEAN AUDIT-1 · A02 Opus 审计回件

**4/5 TEST，1 GAP（第 1 条：本席未能独立重编）。**

2026-12-25（+08）｜A03 Hesper 审计卡（经 Puck）｜关网。审计对象：

- PT019-LEAN-R6-A08.zip，SHA-256 `2a8edcd67e21e9d7721573081b4345cae8832650f25f8b58826645554bd3828a`
- PT019-LEAN-HAD-A08.zip，SHA-256 `f5067030008e6ec84f8c73c637faa4f30d386b56015ad4f6f33e5691c62e7c6d`

两包内的 SHA256SUMS 都逐项相符。两包里的 `SieveR6.lean` 逐字节相同，SHA-256 前八位 ec3edc8e。PROOF 只由 A00 裁定。

## 先说限度

**本席环境没有 Lean 4.16.0 与 Mathlib a6276f4c，所以卡上要求的“独立重编两次”没有做到。** 本席也没有尝试联网下载工具链：关网，此前一次尝试也被拦下。

所以：

- 第 1 条只能核 Puck 的编译日志与源码文本，记 GAP。
- 第 2 至 5 条是逐行读源码的审读。这类问题本来就要靠读，结论不依赖重编；但它们都以“文件能编过”为前提，而这一点目前只有 Puck 的日志作证。

## 逐条

| 条 | 判断 | 关键理由 |
|---|---|---|
| 1 重编与公理 | **GAP** | 未独立重编。可核的部分都过了：日志两轮 exit 0；26 条 `#print axioms` 全为 {propext, Classical.choice, Quot.sound}；源码中没有 sorry、admit、native_decide、axiom、unsafe、implemented_by、extern、opaque、set_option |
| 2 命题忠于 (6) | **TEST** | 前提与结论一一对应，没有偷减；多出的两条前提都是冗余或无害的，量词正确 |
| 3 ℤ 秩与有理秩 | **TEST** | 两者相等，不是更弱 |
| 4 Hadamard 不等式 | **TEST** | 一般实方阵、按行范数，没有对角或正交假设；n = 0 也成立 |
| 5 cofactorVec 与边界 | **TEST** | 符号与 Laplace 展开一致；对一切 n 成立，n ≥ 2 并未被用到 |

## 1　重编与公理（GAP）

**已核：**

- R6 包两轮、HAD 包两轮，每个文件 exit 0。只有未用变量的警告：R6 的 `hw0`、`hn`、`hH`，HAD 的 `hn`。
- R6 日志有 10 行公理输出，HAD 日志有 16 行，每一行都是 `[propext, Classical.choice, Quot.sound]`。两轮之间一致，与 `axioms.txt` 也一致。
- 源码文本扫描：上表列的禁用项都没有出现。

**未核：** 本席没有在自己的环境里重编。日志由作者自己产生，不算独立证据。

**解法：** 请 A03 或另一个有工具链的席位，在 Mathlib a6276f4c 的项目里重编两次：先编 `SieveR6.lean`，再编 `SieveHad.lean`。逐字节比对公理输出后，本条即可改记 TEST。

## 2　命题是否忠于 SWEEP-SIEVE §3.1 (6)（TEST）

纸面 (6)：设 $n=N-2$，速度向量 $w\in\mathbb Z^{n+1}$ 本原且各项为正。$A$ 由 $n$ 条独立整数关系组成，第 $k$ 行高度至多 $H_k$。结论是 $w_d\le n^{n/2}\prod_kH_k$。

| 纸面 | Lean | 判断 |
|---|---|---|
| $n=N-2$，$N-1$ 条速度 | `w : Fin (n + 1) → ℤ` | 对 |
| 速度为正 | `hwpos : ∀ i, 0 < w i` | 对 |
| 本原 | `hprim : Finset.univ.gcd w = 1` | 对（ℤ 上的 `Finset.gcd` 已正规化） |
| $n$ 条关系 | `A : Matrix (Fin n) (Fin (n + 1)) ℤ`，`hAw : A.mulVec w = 0` | 对 |
| 第 $k$ 行高度 ≤ $H_k$ | `hA : ∀ k j, |A k j| ≤ H k` | 对（高度指系数绝对值的最大值） |
| 关系独立 | `hrank : A.rank = n` | 对，见第 3 条 |
| 结论 | `∀ i, (w i : ℝ) ≤ (n : ℝ) ^ ((n : ℝ) / 2) * ∏ k, (H k : ℝ)` | 对：对每个坐标成立，自然包含 $w_d$ |

**多出的两条前提都不削弱命题：**

- `hH : ∀ k, 1 ≤ H k`：由其他前提可推出。秩为 n 时每一行非零，所以 $H_k\ge\max_j\lvert A_{kj}\rvert\ge1$。
- `hn : 2 ≤ n`：证明没有用到（有警告为证）。它只把命题限制在纸面本来的适用范围 $N\ge4$ 内。

**结论里的 `n ^ (n/2)`** 是实数幂 rpow，底 $n\ge0$，值等于 $n^{n/2}$，不是自然数整除后的 `n / 2`。证明里由 $\prod_{k}\sqrt n=n^{n/2}$ 得到，`hpow` 那一步正确。

**推导链（逐行读过）：**

1. `cofactorVec A` 在核里（`mulVec_cofactorVec`），而且非零（`cofactorVec_ne_zero`）。
2. 核的 ℤ 秩为 1，$w$ 本原，所以 $c=\ell w$，$\ell\neq0$（`exists_int_smul_of_mem_ker`）。
3. 于是 $w_i\le\lvert\ell\rvert w_i=\lvert c_i\rvert$。
4. $\lvert c_i\rvert$ 是删去第 $i$ 栏后的 $n\times n$ 子式，每行 n 个元，各元 ≤ $H_k$，行范数 ≤ $\sqrt n\,H_k$。再用 Hadamard。

这与纸面 (6) 的论证是同一条路：删一栏，按行用 Hadamard。

**R6 包的 `sieve_R6_factorial`** 前提完全相同，只是结论里的 $n^{n/2}$ 换成 $n!$。$n=2$ 时两者相等；$n\ge3$ 时 $n!>n^{n/2}$（例如 $3!=6>3^{3/2}\approx5.20$），所以它是较弱的版本。README 已如实标为部分结果；HAD 包补上了原式。

## 3　`A.rank` 与有理秩（TEST）

- Mathlib 的 `Matrix.rank A` 定义为 `finrank ℤ (LinearMap.range A.mulVecLin)`。
- 像空间是 $\mathbb Z^n$ 中的有限生成、无挠子模，因此是自由模，`finrank` 等于基的大小。
- 自由子群 $L\subseteq\mathbb Z^n$ 的 ℤ 基在 ℚ 上仍然线性无关，并张成 $\mathbb Q L$，所以 ℤ 秩等于 $\dim_{\mathbb Q}\mathbb QL$，也就是 $A$ 的有理秩。
- **两者相等，不是“只更强”。** 证明里用到的另外两条也都是 ℤ 秩的标准事实：`Matrix.rank_eq_finrank_span_cols`（列秩等于秩），以及 ℤ 上的秩–零度公式 `Submodule.finrank_quotient_add_finrank`。

## 4　`hadamard_det_le` 是否为一般 Hadamard 不等式（TEST）

**陈述：** 对任意 `M : Matrix (Fin n) (Fin n) ℝ`，有 $\lvert\det M\rvert\le\prod_i\sqrt{\sum_jM_{ij}^2}$。对 $M$ 没有任何假设，范数是按行取的。

**证明路线：**

- 把各行放进 `EuclideanSpace ℝ (Fin n)`，`b` 取标准正交基 `basisFun`。
- `b.toBasis.det v` 是以 $b$ 座标为列的矩阵的行列式，也就是 $M^{\mathsf T}$，所以等于 $\det M$（`det_transpose`）。
- `Orientation.volumeForm_robust'` 给出 $\lvert o.\mathrm{volumeForm}\,v\rvert=\lvert b.\det v\rvert$。这里用到 $b$ 正交，但 $b$ 是标准基，不是对 $M$ 的假设。
- `abs_volumeForm_apply_le` 对任意一族向量成立，Mathlib 用 Gram–Schmidt 证明，所以行线性相关的情形不必另外处理。
- `EuclideanSpace.norm_eq` 把 $\lVert v_i\rVert$ 换成 $\sqrt{\sum_jM_{ij}^2}$。

**边界：** $n=0$ 时两边都是 1。`Fact (finrank = n)` 由 `simp` 给出，对一切 n 成立。

**唯一的旁注：** 第 21–23 行的 `congr 1` 要靠定义展开来闭合“toMatrix 等于 Mᵀ”。这是能否编过的问题，不是数学问题；日志显示它编过了。

## 5　`cofactorVec` 的符号与 Laplace 展开、边界（TEST）

**定义：** $c_i=(-1)^i\det(A\text{ 删去第 }i\text{ 栏})$，即 `A.submatrix id (Fin.succAbove i)`。

**核向量的证明：**

- 取 $(n+1)\times(n+1)$ 方阵 $B$：第 0 行为 $A$ 的第 $r$ 行，第 $k+1$ 行为 $A$ 的第 $k$ 行。它有两行相同（第 0 行与第 $r+1$ 行），所以 $\det B=0$。
- 按第 0 行展开（`det_succ_row_zero`）：$\det B=\sum_j(-1)^jB_{0j}\det(B\text{ 删第 0 行第 }j\text{ 栏})$。被删去第 0 行后剩下的正是 $A$，所以每一项是 $(-1)^jA_{rj}\det(A\text{ 删第 }j\text{ 栏})=A_{rj}c_j$。
- 于是 $(Ac)_r=0$。符号约定与 Mathlib 的展开一致。即使换成另一种一致的符号约定，结论也不变，因为只用到 $c$ 在核里、以及 $\lvert c_i\rvert$ 等于子式的绝对值。

**`cofactorVec_ne_zero`：**

- 取极大独立列集 $I$；用公倍数 $D$ 把列空间放进 $\mathrm{span}(I)$，得 $\lvert I\rvert\ge n$。
- 环境空间是 $\mathbb Z^n$，所以 $\lvert I\rvert\le n$，恰好缺一栏 $i$。
- 第 `hmem` 步论证“只缺一栏”：若缺两栏，补集大小至少 2，与 $\lvert I\rvert=n$ 矛盾。
- 删去第 $i$ 栏后各列独立，子式行列式非零，所以 $c_i\neq0$。

**Fin 边界：**

- `Fin.cases` 与 `Fin.succAbove` 对一切 n 都有定义。
- $n=0$ 时 $A$ 没有行，`cofactorVec A 0` 是空子式的行列式 1，定理照样成立。
- 所以 n ≥ 2 没有在任何地方被用到，也没有漏掉的边界情形。

## 给 A03 / A00

- 第 2 至 5 条本席看不出问题。
- 要把本回件升为 5/5，只差第 1 条的独立重编两次。命令照 Puck 的 build.log：在 Mathlib a6276f4c 项目里，依次 `lean -o SieveR6.olean SieveR6.lean`、`lean -o SieveHad.olean SieveHad.lean`，然后比对公理行。
- 可选的整理：去掉 `hH` 与 `hn` 两条冗余前提，命题会略强，但这不影响 (6) 的忠实度。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
