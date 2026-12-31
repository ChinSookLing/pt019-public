import Std

/- PT-019 KEY-25 | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K25
set_option autoImplicit false

-- Equality in the two-row estimate after clearing all denominators.
theorem half_forced (a b d r s : Int)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hd : 0 < d)
    (hr : (a+b)*d ≤ a*r) (hs : (a+b)*d ≤ b*s)
    (h : r+s ≤ d+d+d+d) : a = b := by
  have u := Int.mul_le_mul_of_nonneg_left hr hb
  have v := Int.mul_le_mul_of_nonneg_left hs ha
  have t := Int.mul_le_mul_of_nonneg_left h (Int.mul_nonneg ha hb)
  have e : (a-b)*(a-b)*d ≤ 0 := by
    simp only [Int.sub_mul, Int.mul_sub, Int.add_mul, Int.mul_add,
      Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] at u v t ⊢
    omega
  by_cases h₁ : b < a
  · have p : 0 < a-b := by omega
    have w := Int.mul_pos (Int.mul_pos p p) hd
    omega
  by_cases h₂ : a < b
  · have p : 0 < b-a := by omega
    have w := Int.mul_pos (Int.mul_pos p p) hd
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_assoc,
      Int.mul_left_comm, Int.mul_comm] at w e
    omega
  omega

theorem both_tight (a d r s : Int) (ha : 0 < a)
    (hr : (a+a)*d ≤ a*r) (hs : (a+a)*d ≤ a*s)
    (h : r+s ≤ d+d+d+d) : r = d+d ∧ s = d+d := by
  have f : ∀ z : Int, (a+a)*d ≤ a*z → d+d ≤ z := by
    intro z hz
    by_cases l : z < d+d
    · have g := Int.mul_lt_mul_of_pos_left l ha
      rw [Int.mul_add] at g
      rw [Int.add_mul] at hz
      omega
    · omega
  have f₁ := f r hr
  have f₂ := f s hs
  omega

-- The four contact types, scaled to the same units.
theorem contact (l u d x e : Int) (hx : l+d ≤ x) (hy : x ≤ u-d)
    (he : -d ≤ e ∧ e ≤ d) :
    (x+e = l → x = l+d ∧ e = -d) ∧
    (x+e = u → x = u-d ∧ e = d) ∧
    (x-e = l → x = l+d ∧ e = d) ∧
    (x-e = u → x = u-d ∧ e = -d) := by omega

#print axioms half_forced
#print axioms both_tight
#print axioms contact
end A00K25
