# PT019 · R37 旁线卡 S5 — Qwen (chat.qwen.ai) answer

Chat URL: https://chat.qwen.ai/c/a958403b-0b5b-4c09-844e-a5057bedbfb2
Chat title (sidebar): "Lean 4 模 p 相位引理"
Settings: New chat, model Qwen3.7-Plus, Thinking mode ON, web search OFF (Select Mode menu never enabled Web search).
Card pasted verbatim and sent; "Thinking completed" then full answer rendered.

## Full final answer (verbatim, as rendered on the page)

Thinking completed

[Code block, language label "lean", 49 numbered lines — copied via the code block's Copy button:]

```lean
import Mathlib.Data.Int.ModEq
import Mathlib.Data.Int.DivMod
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Fin.Basic
import Mathlib.Tactic.Omega

variable {n r : ℕ}
variable (p : ℕ) (A : Fin r → Fin n → ℤ) (v : Fin n → ℤ)

def w (j : Fin n) : ℤ := v j % (p : ℤ)

lemma part1 (hp : 2 ≤ p) (hv : ∀ j, v j % (p : ℤ) ≠ 0) :
    ∀ j, 1 ≤ w p A v j ∧ w p A v j ≤ (p : ℤ) - 1 := by
  intro j
  have h_emod_nonneg : 0 ≤ w p A v j := Int.emod_nonneg (v j) (p : ℤ) (by omega)
  have h_emod_lt : w p A v j < (p : ℤ) := Int.emod_lt_of_pos (v j) (p : ℤ) (by omega)
  have h_w_ne_zero : w p A v j ≠ 0 := hv j
  constructor <;> omega

lemma part2 (hp : 2 ≤ p) (hA : ∀ i, (∑ j, A i j * v j) % (p : ℤ) = 0) :
    ∀ i, (p : ℤ) ∣ ∑ j, A i j * w p A v j := by
  intro i
  have h_dvd_sum_v : (p : ℤ) ∣ ∑ j, A i j * v j := by
    rw [Int.dvd_iff_emod_eq_zero]
    exact hA i
  have h_v_eq : ∀ j, v j = (v j / (p : ℤ)) * (p : ℤ) + w p A v j := by
    intro j
    rw [Int.ediv_add_emod]
  have h_sum_v_eq : (∑ j, A i j * v j) = ∑ j, A i j * ((v j / (p : ℤ)) * (p : ℤ) + w p A v j) := by
    refine Finset.sum_congr rfl ?_
    intro j _
    rw [h_v_eq j]
  rw [h_sum_v_eq] at h_dvd_sum_v
  have h_sum_expand : (∑ j, A i j * ((v j / (p : ℤ)) * (p : ℤ) + w p A v j)) =
      (∑ j, A i j * (v j / (p : ℤ)) * (p : ℤ)) + ∑ j, A i j * w p A v j := by
    calc
      _ = ∑ j, (A i j * (v j / (p : ℤ)) * (p : ℤ) + A i j * w p A v j) := by
        refine Finset.sum_congr rfl ?_
        intro j _
        ring
      _ = (∑ j, A i j * (v j / (p : ℤ)) * (p : ℤ)) + ∑ j, A i j * w p A v j := by
        rw [Finset.sum_add_distrib]
  rw [h_sum_expand] at h_dvd_sum_v
  have h_dvd_first : (p : ℤ) ∣ ∑ j, A i j * (v j / (p : ℤ)) * (p : ℤ) := by
    apply Finset.dvd_sum
    intro j _
    rw [mul_comm]
    exact Int.dvd_mul_right (p : ℤ) _
  exact Int.dvd_add_right h_dvd_first h_dvd_sum_v
```

### 用到的引理名列表
- Int.emod_nonneg
- Int.emod_lt_of_pos
- Int.dvd_iff_emod_eq_zero
- Int.ediv_add_emod
- Finset.sum_congr
- Finset.sum_add_distrib
- Finset.dvd_sum
- Int.dvd_mul_right
- Int.dvd_add_right
- omega (tactic)

### 可能的编译风险点
1. **omega 的跨类型推断**：omega 处理 Nat 到 Int 的强制转换（如 `0 < (p : ℤ)`）在绝大部分情况下是自动的，但若遇到极端边界推断失败，可将其替换为 `exact_mod_cast (by omega)` 或引入 `norm_cast`。
2. **Int.dvd_mul_right 的方向匹配**：Lean 的乘法默认左结合，目标形式为 `X * p` 而引理生成 `p * X`，代码中已经通过 `rw [mul_comm]` 显式对齐，若 Mathlib 底层重写规则变更或许需要微调。
3. **Finset.sum_congr 参数传递**：使用 `refine Finset.sum_congr rfl ?_` 显式留出子目标，避免了直接 `apply` 时因 `Finset.univ` 类型推断造成的失败。

(Footer on page: "AI-generated content may not be accurate.")
