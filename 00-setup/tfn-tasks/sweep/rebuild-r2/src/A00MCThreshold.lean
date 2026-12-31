import Std

/- PT-019 MC1 | A00 / R2 | Lean 4.16.0
   Standalone arithmetic supplement. No claim of a geometric lift.
   R = p/2, and p*p/4 is natural-number division.
   The inequalities on digit lists are explicit hypotheses.
-/
namespace A00MCThreshold
set_option autoImplicit false

theorem half_square (p : Nat) :
    p*p/4 + (p/2)*(p/2) = (p/2)*p := by
  obtain ⟨r, parity⟩ : ∃ r : Nat, p = r+r ∨ p = r+r+1 :=
    ⟨p/2, by omega⟩
  have hr : p/2 = r := by omega
  rw [hr]
  rcases parity with he | ho
  · have sq : p*p = (r*r+r*r)+(r*r+r*r) := by
      rw [he, Nat.add_mul r r (r+r), Nat.mul_add r r r]
    have hRect : r*p = r*r+r*r := by rw [he, Nat.mul_add r r r]
    omega
  · have sq : p*p = ((r*r+r*r)+r)+((r*r+r*r)+r)+(r+r+1) := by
      rw [ho, Nat.add_mul (r+r) 1 (r+r+1), Nat.one_mul (r+r+1),
        Nat.add_mul r r (r+r+1), Nat.mul_add r (r+r) 1, Nat.mul_one r,
        Nat.mul_add r r r]
    have hRect : r*p = (r*r+r*r)+r := by
      rw [ho, Nat.mul_add r (r+r) 1, Nat.mul_add r r r, Nat.mul_one r]
    omega

-- The RHS here is precisely the cut hypothesis of A00MCWidth.width_one.
theorem floor_cut (p C : Nat) :
    C < p + p*p/4 ↔ C + (p/2)*(p/2) < p + (p/2)*p := by
  have eq := half_square p
  omega

-- This pair supplies hr and hw in A00MCWidth.good_digit for beta = 1.
theorem threshold_budget (p C : Nat) (hp : 2 ≤ p)
    (hc : C < p + p*p/4) :
    p/2 < p ∧ 1*C < (p/2+1)*(p-p/2) + 1*(p/2) := by
  have cut := (floor_cut p C).mp hc
  have hr : p/2 < p := by omega
  have sum : (p/2+1)*(p-p/2)+(p/2+1)*(p/2) = (p/2+1)*p := by
    rw [← Nat.mul_add, Nat.sub_add_cancel (show p/2 ≤ p by omega)]
  rw [Nat.add_mul (p/2) 1 (p/2), Nat.add_mul (p/2) 1 p] at sum
  simp only [Nat.one_mul] at sum ⊢
  exact ⟨hr, by omega⟩

theorem sum_floor (xs : List Nat) (R : Nat) (h : ∀ x ∈ xs, R < x) :
    (R+1)*xs.length ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have tail := ih (fun y hy => h y (List.mem_cons.mpr (Or.inr hy)))
    simp only [List.sum_cons, List.length_cons, Nat.mul_succ]
    omega

-- If the input stage is within the invariant but no permissible digit
-- preserves it, then C must meet the stated lower bound. The link from
-- actual speed rows to the list xs still needs its own geometric proof.
theorem blocked_step_bound (p C d : Nat) (xs : List Nat)
    (hp : 2 ≤ p) (hd : d ≤ p/2) (hc : d ≤ C)
    (choices : p-d ≤ xs.length) (load : xs.sum ≤ C-d)
    (stuck : ∀ x ∈ xs, p/2 < x) : p + p*p/4 ≤ C := by
  by_cases hDone : p + p*p/4 ≤ C
  · exact hDone
  have cap := (threshold_budget p C hp (by omega)).2
  simp only [Nat.one_mul] at cap
  have m := sum_floor xs (p/2) stuck
  have low := Nat.mul_le_mul_left (p/2+1) choices
  have hSplit : (p/2+1)*(p-p/2)+(p/2+1)*(p/2-d) = (p/2+1)*(p-d) := by
    rw [← Nat.mul_add, show p-p/2+(p/2-d) = p-d by omega]
  have grow := Nat.mul_le_mul_right (p/2-d) (show 1 ≤ p/2+1 by omega)
  rw [Nat.one_mul] at grow
  omega

#print axioms half_square
#print axioms floor_cut
#print axioms threshold_budget
#print axioms sum_floor
#print axioms blocked_step_bound
end A00MCThreshold
