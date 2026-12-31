import Std

/- PT-019 MC1 / Width | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00MCWidth
set_option autoImplicit false

-- Arithmetic of the padded-layer induction. C = number of distinct bases.
-- Inputs of this file are counting inequalities, not unproved existence claims.
theorem budget_at (p C R beta d : Nat)
    (hw : beta*C < (R+1)*(p-R)+beta*R)
    (hb : beta ≤ R+1) (hr : R < p) (hd : d ≤ R) (hc : d ≤ C) :
    beta*(C-d) < (R+1)*(p-d) := by
  have x : beta*(C-d)+beta*d = beta*C := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hc]
  have y : beta*(R-d)+beta*d = beta*R := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hd]
  have z : (R+1)*(p-R)+(R+1)*(R-d) = (R+1)*(p-d) := by
    rw [← Nat.mul_add]
    have e : p-R+(R-d) = p-d := by omega
    rw [e]
  have v := Nat.mul_le_mul_right (R-d) hb
  omega

theorem small_entry (xs : List Nat) (R : Nat)
    (lt : xs.sum < (R+1)*xs.length) : ∃ x ∈ xs, x ≤ R := by
  induction xs with
  | nil => simp at lt
  | cons x xs ih =>
    by_cases low : x ≤ R
    · exact ⟨x, by simp, low⟩
    · simp only [List.sum_cons, List.length_cons, Nat.mul_succ] at lt
      obtain ⟨y,hy,h⟩ := ih (by omega)
      exact ⟨y, List.mem_cons.mpr (Or.inr hy), h⟩

-- xs lists the next danger counts, one per allowed digit.
theorem good_digit (p C R beta d : Nat) (xs : List Nat)
    (hw : beta*C < (R+1)*(p-R)+beta*R)
    (hb : beta ≤ R+1) (hr : R < p) (hd : d ≤ R) (hc : d ≤ C)
    (choices : p-d ≤ xs.length)
    (load : xs.sum ≤ beta*(C-d)) : ∃ x ∈ xs, x ≤ R := by
  have s := budget_at p C R beta d hw hb hr hd hc
  have h := Nat.mul_le_mul_left (R+1) choices
  exact small_entry xs R (by omega)

-- beta = 1. This form avoids divisions and floors in the kernel.
theorem width_one (p C R : Nat)
    (cut : C + R*R < p + R*p) (hr : R < p) :
    1*C < (R+1)*(p-R)+1*R := by
  have h : (R+1)*(p-R)+(R+1)*R = (R+1)*p := by
    rw [← Nat.mul_add, Nat.sub_add_cancel (show R ≤ p by omega)]
  rw [Nat.add_mul R 1 R, Nat.add_mul R 1 p] at h
  simp only [Nat.one_mul] at h ⊢
  omega

#print axioms budget_at
#print axioms small_entry
#print axioms good_digit
#print axioms width_one
end A00MCWidth
