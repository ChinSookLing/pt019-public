import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! PT019 R37 side S5: mod-p phase lemma G1 (integer version).
Draft by Qwen (A10); A03 fixes: Ring/Linarith imports, emod_add_ediv step, final dvd via dvd_sub. -/

variable {n r : ℕ}
variable (p : ℕ) (A : Fin r → Fin n → ℤ) (v : Fin n → ℤ)

def w (j : Fin n) : ℤ := v j % (p : ℤ)

lemma part1 (hp : 2 ≤ p) (hv : ∀ j, v j % (p : ℤ) ≠ 0) :
    ∀ j, 1 ≤ w p v j ∧ w p v j ≤ (p : ℤ) - 1 := by
  intro j
  have h0 : 0 ≤ w p v j := Int.emod_nonneg (v j) (by omega)
  have h1 : w p v j < (p : ℤ) := Int.emod_lt_of_pos (v j) (by omega)
  have h2 : w p v j ≠ 0 := hv j
  constructor <;> omega

lemma part2 (hA : ∀ i, (∑ j, A i j * v j) % (p : ℤ) = 0) :
    ∀ i, (p : ℤ) ∣ ∑ j, A i j * w p v j := by
  intro i
  have hs : (p : ℤ) ∣ ∑ j, A i j * v j := Int.dvd_of_emod_eq_zero (hA i)
  have hv : ∀ j, v j = (p : ℤ) * (v j / (p : ℤ)) + w p v j := by
    intro j
    have := Int.emod_add_ediv (v j) (p : ℤ)
    unfold w
    linarith
  have hsplit : (∑ j, A i j * v j) =
      (∑ j, (p : ℤ) * (A i j * (v j / (p : ℤ)))) + ∑ j, A i j * w p v j := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl ?_
    intro j _
    have e : A i j * v j = A i j * ((p : ℤ) * (v j / (p : ℤ)) + w p v j) := by
      rw [← hv j]
    rw [e]
    ring
  have hfirst : (p : ℤ) ∣ ∑ j, (p : ℤ) * (A i j * (v j / (p : ℤ))) :=
    Finset.dvd_sum (fun j _ => dvd_mul_right _ _)
  rw [hsplit] at hs
  simpa using dvd_sub hs hfirst
