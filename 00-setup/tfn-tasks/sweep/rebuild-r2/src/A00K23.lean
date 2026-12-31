import Std

/- PT-019 KEY-23 | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K23
set_option autoImplicit false

-- A and B are the distances to the two adjacent integers, scaled by A+B.
-- D is a lower bound for each directional slack. R,S are error magnitudes.
theorem square_gap (a b : Int) : a*b + a*b ≤ a*a + b*b := by
  by_cases h : a ≤ b
  · have z := Int.mul_nonneg (show 0 ≤ b-a by omega) (show 0 ≤ b-a by omega)
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm] at z ⊢
    omega
  · have z := Int.mul_nonneg (show 0 ≤ a-b by omega) (show 0 ≤ a-b by omega)
    simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm] at z ⊢
    omega

theorem split_bound (a b d r s : Int) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hd : 0 ≤ d) (h : r+s ≤ d+d+d+d) :
    a*r ≤ (a+b)*d ∨ b*s ≤ (a+b)*d := by
  by_cases u : a*r ≤ (a+b)*d
  · exact Or.inl u
  by_cases v : b*s ≤ (a+b)*d
  · exact Or.inr v
  have hD := Int.mul_nonneg (show 0 ≤ a+b by omega) hd
  have pa : 0 < a := by
    by_cases h0 : a = 0
    · rw [h0, Int.zero_mul] at u
      rw [h0] at hD
      omega
    · omega
  have u' := Int.mul_le_mul_of_nonneg_left (show (a+b)*d ≤ a*r by omega) hb
  have v' := Int.mul_lt_mul_of_pos_left (show (a+b)*d < b*s by omega) pa
  have t := Int.mul_le_mul_of_nonneg_left h (Int.mul_nonneg ha hb)
  have z := Int.mul_le_mul_of_nonneg_right (square_gap a b) hd
  simp only [Int.add_mul, Int.mul_add, Int.mul_assoc, Int.mul_left_comm,
    Int.mul_comm] at u' v' t z
  omega

-- Same limiting row. Its two actual slacks must be added.
theorem same_row (a b l u r : Int) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h : r ≤ l + u) :
    a*r ≤ (a+b)*l ∨ b*r ≤ (a+b)*u := by
  have t := Int.mul_le_mul_of_nonneg_left h (show 0 ≤ a+b by omega)
  simp only [Int.add_mul, Int.mul_add] at t ⊢
  omega

-- The pairwise test selects ONE direction for every row.
theorem common_direction {I : Type} (a b d : Int) (r l u : I → Int)
    (ha : 0 ≤ a) (hb : 0 ≤ b) (hd : 0 ≤ d)
    (hl : ∀ i, d ≤ l i) (hu : ∀ i, d ≤ u i)
    (self : ∀ i, r i ≤ l i + u i)
    (pair : ∀ i j, i ≠ j → r i + r j ≤ d+d+d+d) :
    (∀ i, a*r i ≤ (a+b)*l i) ∨ (∀ i, b*r i ≤ (a+b)*u i) := by
  classical
  by_cases allLeft : ∀ i, a*r i ≤ (a+b)*l i
  · exact Or.inl allLeft
  right
  obtain ⟨i, hi⟩ := Classical.not_forall.mp allLeft
  intro j
  by_cases hij : i = j
  · subst j
    exact (same_row a b (l i) (u i) (r i) ha hb (self i)).resolve_left hi
  have hsum : 0 ≤ a+b := by omega
  have h1 := Int.mul_le_mul_of_nonneg_left (hl i) hsum
  have h2 := Int.mul_le_mul_of_nonneg_left (hu j) hsum
  rcases split_bound a b d (r i) (r j) ha hb hd (pair i j hij) with h | h
  · omega
  · omega

#print axioms square_gap
#print axioms split_bound
#print axioms same_row
#print axioms common_direction
end A00K23
