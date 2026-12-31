import Std

/- PT-019 KEY-31 | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K31
set_option autoImplicit false

-- Exact feedback identity, before reduction modulo d*M.
theorem feedback (w R P s a d M u c : Int) :
    w*(R*a*M + u*(c*d-P*a)) =
      M*(R*w-P*s)*a + (c*d-P*a)*(u*w-M*s) + M*s*c*d := by
  simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul,
    Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

-- If |2h| <= d and |Qe| < M then |2h Qe| < d M.
theorem error_bound (d M H E : Int) (hd : 0 < d)
    (hh : -d ≤ H ∧ H ≤ d) (he : -M < E ∧ E < M) :
    -(d*M) < H*E ∧ H*E < d*M := by
  have p := Int.mul_lt_mul_of_pos_left he.1 hd
  have q := Int.mul_lt_mul_of_pos_left he.2 hd
  rw [Int.mul_neg] at p
  by_cases pos : 0 ≤ E
  · have u := Int.mul_le_mul_of_nonneg_right hh.1 pos
    have v := Int.mul_le_mul_of_nonneg_right hh.2 pos
    rw [Int.neg_mul] at u
    omega
  · have n : 0 ≤ -E := by omega
    have u := Int.mul_le_mul_of_nonneg_right hh.1 n
    have v := Int.mul_le_mul_of_nonneg_right hh.2 n
    simp only [Int.neg_mul, Int.mul_neg] at u v
    omega

-- S = n*m*X, F = n*m*(1-X), both at least n in denominator units.
theorem strict_margin (S F nD mD D delta : Int)
    (step : nD = mD+D)
    (a : nD ≤ S) (b : nD ≤ F)
    (err : -D < delta ∧ delta < D) :
    mD < S+delta ∧ mD < F-delta := by omega

-- Conditional induction. Failure of a subproblem is never propagated as
-- failure of an arbitrary parent.
theorem descend {X : Type} (size : X → Nat) (bounded good : X → Prop)
    (base : ∀ x, bounded x → good x)
    (step : ∀ x, ¬ bounded x → ∃ y, size y < size x ∧ (good y → good x)) :
    ∀ x, good x := by
  classical
  have aux : ∀ k : Nat, ∀ x, size x < k → good x := by
    intro k
    induction k with
    | zero =>
      intro x hx
      omega
    | succ k ih =>
      intro x hx
      by_cases h : bounded x
      · exact base x h
      obtain ⟨y, hy, lift⟩ := step x h
      exact lift (ih y (by omega))
  intro x
  exact aux (size x + 1) x (by omega)

#print axioms feedback
#print axioms error_bound
#print axioms strict_margin
#print axioms descend
end A00K31
