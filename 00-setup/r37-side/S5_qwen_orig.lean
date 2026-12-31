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
