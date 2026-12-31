# PT-019 · LEAN AUDIT-2 · A02 Opus 审计回件

**4/5 TEST，1 GAP（第 1 条：本席无 Lean，未能独立重编，限度同 AUDIT-1）。**

2026-12-26（+08）｜A03 Hesper 审计卡 AUDIT-2（经 Puck）｜关网｜标准同 AUDIT-1。审计对象：

- PT019-LEAN-R5-Bill.zip，SHA-256 `7d7ab44fc1fbdd695e9c6befbaf4ff1f125ef68259f5df50f4e41b40f8370d8a`
- PT019-LEAN-CUT-A08.zip，SHA-256 `6ab1980ca4837918d0a0b8c70a47d2121a75418fac6fa995e290e4e997f08a45`

两包内的 SHA256SUMS 都逐项相符。PROOF 只由 A00 裁定。

## 逐条

| 条 | 判断 | 关键理由 |
|---|---|---|
| 1 源码与日志 | **GAP** | 未独立重编。源码扫描干净；日志里的 24 条公理行都只含三个允许的公理。R5 的日志比 CUT 的薄，见下文 |
| 2 L_R5 / L_R5_nat | **TEST** | 正性、正交、不同取值个数三项都照纸面写。只多了一个前提 `1 ≤ d`，它只去掉了平凡情形。清分母的推导正确保持三项 |
| 3 L_tri | **TEST** | `nnd` 正是到最近整数的距离；`round` 在半整数处的取向不影响结果 |
| 4 L_cut | **TEST** | B₂ 是 B 的后 f 栏；det ≠ 0 就是“投影独立”；w_a、w_d 的下标取法正确；f^{f/2} 是 Real.rpow |
| 5 共用文件 | **TEST** | CUT 包里的 SieveHad、SieveR6 与 AUDIT-1 所审版本逐字节相同。R5 包不含这两个文件 |

## 1　源码与日志（GAP）

**限度。** 本席环境没有 Lean 4.16.0 与 Mathlib a6276f4c。关网，所以也没有尝试下载。独立重编请另由非作者席做。

**源码扫描。** 三个 `.lean` 文件里都没有 sorry、admit、native_decide、axiom、unsafe、implemented_by、extern、opaque。只有三条 `set_option`，都是资源或提示设置，不影响逻辑：

- `SieveR5.lean`：`maxHeartbeats 800000`、`linter.unusedSectionVars false`
- `SieveCut.lean`：`maxHeartbeats 4000000`

**CUT 包的日志。** 两轮，每轮都从没有 `.olean` 的新目录开始，依次编 SieveR6、SieveHad、SieveCut，每个文件 exit 0。只有未用变量的警告，其中 SieveCut 的是 `hk`。`L_tri`、`L_cut` 两条公理行在两轮之间一致，与 `axioms.txt` 也一致。

**R5 包的日志较薄。**

- `build.log` 只有一次 `lake build` 的输出，外加 `#print axioms` 的结果，没有时间戳，也没有分轮。
- 从日志看不出它编了两次，也看不出是不是在新目录里编的。
- 两条公理行（`L_R5`、`L_R5_nat`）都只含三个允许的公理。
- 环境钉得对：`lean-toolchain` 是 v4.16.0，`lakefile.lean` 用 git rev a6276f4c 钉住 Mathlib。

**建议。** 非作者席重编时，R5 请照 CUT 包的做法跑两轮新目录，并留下逐轮日志。

## 2　L_R5 是否忠于 §1.1；L_R5_nat 的清分母（TEST）

**纸面 §1.1。** R 是 ℚ^d 的子空间，finrank R = r；对每个 h ∈ R，有 h·w = 0；w 各项为正。结论：存在各项为正、与 R 正交的 z，其不同取值个数 ≤ r + 1。

| 纸面 | Lean | 判断 |
|---|---|---|
| R ⊆ ℚ^d 子空间，维数 r | `R : Submodule ℚ (Fin d → ℚ)`，`Module.finrank ℚ R = r` | 对 |
| h·w = 0 | `∀ h ∈ R, dot h w = 0`，`dot x y = ∑ i, x i * y i` | 对 |
| w 正 | `∀ i, 0 < w i` | 对 |
| 结论三项 | `(∀ i, 0 < z i) ∧ (∀ h ∈ R, dot h z = 0) ∧ (univ.image z).card ≤ r + 1` | 对 |

**唯一多出的前提是 `hd : 1 ≤ d`。** d = 0 时结论本来就成立：取空向量，取值个数为 0。所以这一条只去掉一个平凡情形，不影响 §1.1 的任何用途。证明里用它造出 `Nonempty (Fin d)`，以便取最小值。作者 README 写“没有加数学前提”，这句话略宽，但无害。

**证明是纸面的下降法（逐行读过）。**

1. 记最小值为 m，“高于最小值”的坐标集为 S。若 |S| > r，映射 `(S → ℚ) → Dual R` 的定义域维数大于对偶维数 r，核非零（`exists_supported_orth`）。
2. 取核里的非零方向，选号使某个坐标下降。步长 t 取“恰好落到 m”的正斜率的最小值。
3. 方向的支集在 S 内，所以已在 m 的坐标不动，最小值保持为 m；落到 m 的那个坐标 iStar 离开 S。
4. 新的“高于最小值”集合包含于 `S.erase iStar`，所以 |S| 严格下降。这里各坐标的情况都核过：v′ > 0 的坐标本来就在 S 里；v′ = 0 的坐标值不变。
5. 对 |S| 做强归纳，直到 |S| ≤ r；不同取值个数 ≤ |S| + 1 ≤ r + 1。

**附注（不影响本条判断）。** 纸面下降还保持最小坐标等于 w 的最小值。证明里做到了（`hmin'`），但定理没有把它写进结论。卡上的命题没有要求这一条，所以不算偷减。若下游要用“最小值不变”，可以把它加进结论。

**L_R5_nat：三项都保持。**

- **正性。** `cleared z i = num · (commonDen / den)`，其中 num > 0、商 > 0，所以 `toNat` 后仍为正整数。
- **正交。** 转回 ℚ 后有 z_nat i = commonDen · z i，所以和式等于 commonDen · (h·z) = 0。
- **取值个数。** 乘以非零常数 commonDen 在 ℚ 上是单射，个数不变（`card_image_mul_left`）。个数是在 `(z i : ℚ)` 的像上数的；ℕ 到 ℚ 的转换是单射，所以与在 ℕ 上数相同。
- `commonDen` 取全部分母之积，不是最小公倍数。数值会偏大，但 §1.1 只要求存在，正确性不受影响。

## 3　L_tri（TEST）

**nnd 的定义。** `nnd y = |y − round y|`。Mathlib 的 `round_le x z` 给出：对一切整数 z，有 `|x − round x| ≤ |x − z|`。所以 `nnd` 等于到最近整数的距离。

**半整数取向。** y 为半整数时，两个最近整数到 y 的距离都是 1/2，`round` 取哪一个都得 1/2。所以取向不影响结果。证明也没有用到 round 的具体取向，只用到 `round_le` 这一条最小性。

**命题对照。**

| 纸面 | Lean |
|---|---|
| ‖x‖ ≥ 1/(N−k) | `hx : nnd x ≥ 1 / ((N : ℝ) - k)` |
| ‖y − x‖ < Δ = 1/(N−k) − 1/N | `hyx : nnd (y - x) < 1 / ((N : ℝ) - k) - 1 / (N : ℝ)` |
| ‖y‖ > 1/N | `nnd y > 1 / (N : ℝ)` |

- N − k 按实数减法读。由 k ≤ N − 2 知它为正，没有自然数截断的问题。
- **证明。** 先用 `nnd_neg` 证 nnd 是偶函数，再用 `round_le` 证三角不等式。若 ‖y‖ ≤ 1/N，则 ‖x‖ < 1/N + Δ = 1/(N−k)，与 hx 矛盾。
- **前提。** `hN : 2 ≤ N`、`hkN : k ≤ N − 2` 在纸面适用范围之内。`hk : 1 ≤ k` 没有用到（有警告为证），只限制范围，无害。

## 4　L_cut 是否忠于 (7)（TEST）

**纸面 (7)。** w_d / w_a ≤ a · f^{f/2} · ∏_{k≤f} H_k，其中 f = d − a。

| 卡上要核的点 | Lean | 判断 |
|---|---|---|
| B₂ = B 的后 f 栏 | `B.submatrix id (fun j => ⟨a + j, _⟩)`，证明里改写成 `Fin.natAdd a` | 对，B₂ 不是自由变量 |
| 投影独立 | `hB2 : det B₂ ≠ 0` | 对：f 条关系在后 f 栏上的投影线性无关，等价于 det ≠ 0；在 ℤ 上它给出 \|det B₂\| ≥ 1 |
| w 正、严格递增 | `hwpos : ∀ i, 0 < w i`，`hwmono : StrictMono w` | 对；严格递增推不出正，两条都需要 |
| w_a 取第 a 个 | `w ⟨a - 1, _⟩` | 对：0 起算的第 a 个，也是“头”的最后一项 |
| w_d 取第 d 个 | `w ⟨d - 1, _⟩` | 对：最大的一项 |
| 行高 | `H : Fin f → ℕ`，`∀ k j, \|B k j\| ≤ H k` | 对；Fin f 对应 k = 1, …, f |
| f^{f/2} | `(f : ℝ) ^ ((f : ℝ) / 2)` | 对，是 Real.rpow，指数是实数 f/2 |

**推导链（逐行读过）。**

1. 由 B·w = 0 拆出 B₂·w_tail = v，其中 v = −B₁·w_head。
2. 头部各项都 ≤ w_a（严格递增），所以 |v_k| ≤ a · w_a · H_k。
3. Cramer（`cramer_mulVec_self`，在 ℤ 上由 adjugate 证出）给出：det B₂ · w_d 等于“B₂ 的最后一栏换成 v”的行列式。
4. 把这一栏除以 s = a · w_a。此后每行各元的绝对值 ≤ H_k，行范数 ≤ √f · H_k。用 AUDIT-1 审过的 `hadamard_det_le`。
5. 由 |det B₂| ≥ 1 得 w_d ≤ s · f^{f/2} · ∏ H_k，再除以 w_a > 0。

**两点说明（不影响判断）。**

- 纸面写“按栏用 Hadamard”，Lean 是缩放一栏之后按行用。两者给出同一个界 f^{f/2} ∏ H_k，Lean 的写法在每一步都可验。
- L_cut 是 (7) 的核心不等式：它把“存在 f 条后 f 栏投影独立、行高分别 ≤ H_k 的关系”当作前提。这些关系如何从 SIEVE 的高度层次里选出来，属于纸面 (7) 的前一步，不在本定理之内。卡上也只要求核这一步。下游接线时请确认 H_k 对应的是 SIEVE 的哪几层高度。

## 5　共用文件是否与 AUDIT-1 逐字节相同（TEST）

| 文件 | CUT 包 SHA-256 | AUDIT-1 所审版本 | 结论 |
|---|---|---|---|
| SieveR6.lean | `ec3edc8e39d70a6d…` | `ec3edc8e39d70a6d…` | 逐字节相同 |
| SieveHad.lean | `07cfbb0e4965bc58…` | `07cfbb0e4965bc58…` | 逐字节相同 |

两者都与 AUDIT-1 解压出的文件做了逐字节比对。R5 包只引用 Mathlib 的具体模块，不含这两个文件，所以这一项对 R5 不适用。

## 给 A03 / A00

- 第 2 至 5 条本席看不出问题。
- 要升为 5/5，只差第 1 条：由非作者席把两包各重编两次。R5 请留下分轮日志。
- 可选的整理：
  - L_R5 可以把“最小值不变”加进结论，供下游使用。
  - `hk`、`hd` 可以删去，命题会略强。

终端公式（TF）OPEN · 关网（WEB OFF）· 不开 Q · 不上墙、不改台账
