# PT019-R11-CertExists — Qwen (审读席甲) answer, verbatim

Chat: https://chat.qwen.ai/c/ea503bb5-568f-493a-9efa-9ce06e78fa1d (new chat, Thinking mode, web search OFF, attachment PT019-R11-CertExists-card.txt 2.7 KB)
Prompt sent: 请按附件审读卡作答（你是审读席甲 Qwen）。独立作答，关网，不写暴力程序。按卡里的任务 A、B、C 回复。
Chat title auto-generated: 审读卡任务独立作答 — "Thinking completed"

# PT019-R11-CE｜审读回复（甲 Qwen）

## A. 逐步核

**第 1 步 — TEST**
Λ = W ∩ ℤⁿ 是 ℤⁿ 的饱和子格（saturated sublattice），秩为 r = dim_ℚ W，这是标准事实。ℤⁿ/Λ 无挠正是饱和性的等价表述：若 mx ∈ Λ（m > 0），则 mx ∈ W，故 x = (mx)/m ∈ W，又 x ∈ ℤⁿ，故 x ∈ Λ。✓

**第 2 步 — TEST**
约化映射 Λ → F₂ⁿ 的核是 Λ ∩ 2ℤⁿ。证明论证：x ∈ Λ ∩ 2ℤⁿ ⇒ x = 2y（y ∈ ℤⁿ）⇒ y = x/2 ∈ W（W 是 ℚ-子空间，对除以 2 封闭）⇒ y ∈ W ∩ ℤⁿ = Λ ⇒ x ∈ 2Λ。故 ker = 2Λ，诱导映射 Λ/2Λ ↪ F₂ⁿ 单射。Λ ≅ ℤʳ ⇒ Λ/2Λ ≅ F₂ʳ ⇒ 像 Λ̄ 维数为 r。✓

**第 3 步 — TEST**
F₂ 上标准线性代数：r 维子空间 Λ̄ ⊆ F₂ⁿ 必存在 r 个坐标使投影为同构。取 Λ̄ 的一组基作 r×n 矩阵，行化简取主元列即得 J。✓

**第 4 步 — TEST**
关键链条：
1. Λ 的 ℤ-基 B（n×r）也是 W 的 ℚ-基（因 Λ 饱和，标准事实）；
2. 第 3 步同构 ⇒ B_J（r×r 子矩阵）模 2 可逆 ⇒ det(B_J) 为奇数 ⇒ det(B_J) ≠ 0；
3. B_J 列在 ℚ 上线性无关 ⇒ 投影 π_J: W → ℚ^J 单射；
4. ε − δ ∈ W 且 (ε − δ)|_J = 0 ⇒ ε − δ = 0。

逻辑完整。✓

**第 5 步 — TEST**
σ(x) = Σ_k x_k 是 F₂ⁿ 上线性函数，限制在 Λ̄ 上仍是线性函数。由 π_J: Λ̄ ≅ F₂^J，拉回得 F₂^J 上线性函数，必为某 L ⊆ J 的坐标和（F₂^J 的对偶基即坐标函数）。对奇数项关系 ε：ε_k ∈ {−1, 0, 1}，mod 2 后 −1 ≡ 1，故 ε̄_k = 1 ⟺ k ∈ supp ε，即 ε̄ 是 supp ε 的指示向量。σ(ε̄) = |supp ε| mod 2 = 1（奇数项关系定义）。又 σ(ε̄) = Σ_{k∈L} ε̄_k = |supp ε ∩ L| mod 2，故 |supp ε ∩ L| 为奇数。✓

**第 6 步 — TEST**
r ≥ 1 ⇒ dim W ≥ 1 ⇒ W ≠ {0} ⇒ H ≠ ∅（因 W = span_ℚ(H)）。取 ε ∈ H，由第 5 步 |supp ε ∩ L| 为奇 ⇒ L ≠ ∅ ⇒ l ≥ 1。L ⊆ J ⇒ l ≤ r。✓

---

## B. Lean4/Mathlib 形式化路线

**核心概念映射：**
| 草稿概念 | Mathlib 对应 |
|---|---|
| W = span_ℚ(H) | `Submodule.span ℚ (Set.range …)` |
| Λ = W ∩ ℤⁿ | `Submodule.comap (↑ : (Fin n → ℤ) →ₗ[ℤ] (Fin n → ℚ)) W`，或显式 `{x | (x : ℚⁿ) ∈ W}` 并证 `IsSaturated` |
| rank r | `Module.finrank ℤ Λ = r`（需先证 Λ 是自由 ℤ-模） |
| Λ/2Λ → F₂ⁿ 单射 | 构造 `Λ →ₗ[ℤ] (Fin n → ZMod 2)`，证 `ker = ⊥` |
| dim Λ̄ = r | `Module.finrank (ZMod 2) Λ̄ = r`（用 `LinearMap.rank_eq_finrank_of_injective`） |
| 找 J 使投影同构 | 对 Λ̄ 的基矩阵做行化简（`Matrix.isRef` 相关），取主元列 |
| det B_J 为奇数 | `Odd (Matrix.det B_J)`，用 `ZMod 2` 上可逆 ⇔ 行列式 mod 2 ≠ 0 |
| (inj) | `LinearMap.ker_eq_bot` 于 `W →ₗ[ℚ] (J → ℚ)` |
| (par) | F₂-线性函数 σ 在 Λ̄ 上的表示，用 `Basis.coord` 找 L |

**最难一步：** 证 Λ/2Λ → F₂ⁿ 单射（即 Λ ∩ 2ℤⁿ = 2Λ）。需精细处理 ℤ-模与 ℚ-子空间的交互：x ∈ 2ℤⁿ ∩ W ⇒ x/2 ∈ W 这一步在 Lean 中要显式调用 `Submodule.div_mem` 或 `Submodule.smul_mem`（W 对 ℚ 标量封闭）。Mathlib 中 `IsSaturated` 的引理不够直接，可能需要手动展开饱和性定义。

**更短路线评估：** "有理矩阵 → 通分整矩阵 → 取 2-进赋值最小的 r 阶子式" 路线看似避开格论，但"最小赋值子式必为奇"的论证仍需：若所有 r 阶子式为偶，则矩阵可整体除以 2 后列仍在 ℤⁿ 中且仍张成 W —— 这本质上等价于构造饱和基，并未真正避开饱和性推理。形式化难度相当，且丢失了 Λ̄ ⊆ F₂ⁿ 的几何直观。**建议仍走饱和格路线**，Mathlib 中 `Submodule.comap` + `ZMod 2` 的工具链已足够。

---

## C.

我认为最弱的一步是：**第 4 步中"Λ 的 ℤ-基 B 也是 W 的 ℚ-基"这一关键事实未被显式陈述**。证明直接从"B 是 Λ 的 ℤ-基"跳到"投影 W → ℚ^J 单射"，中间缺失"饱和子格的 ℤ-基张成整个 W"这一环节的说明。虽然这是饱和子格的标准性质（可由"Λ 饱和 ⇒ ℤⁿ/Λ 无挠 ⇒ 自由 ⇒ Λ 是 ℤⁿ 直和项"推出），但对不熟悉格论的读者此处会产生 GAP 感；在 Lean 形式化中这也对应一个非平凡的引理（Λ.span_ℚ = W），需单独证明。

---

TF OPEN · 关网（WEB OFF）· 不上墙、不改台账

## Pages from the result
- 审读卡任务独立作答 (chat_url): https://chat.qwen.ai/c/ea653bb5-placeholder

---
A03 补第 4 步：任取 w∈W，取公分母 m 使 mw∈ℤ^n，则 mw∈Λ，故 span_ℚ Λ = W，Λ 的 ℤ 基即 W 的 ℚ 基。
