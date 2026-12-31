import Std

/- PT-019 KEY-28 | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K28
set_option autoImplicit false

-- No pair approximation on the 15-row table, after subtracting the first slope.
-- Denominator d is positive. Even the weaker single-row bounds suffice.
theorem normalized_zero (a d t : Int) (hd : 0 < d)
    (ha : -d ≤ 60*a ∧ 60*a ≤ d)
    (h30 : -d ≤ 60*(30*a-d*t) ∧ 60*(30*a-d*t) ≤ d) :
    t = 0 ∧ -d ≤ 1800*a ∧ 1800*a ≤ d := by
  have tz : t = 0 := by
    by_cases h : 1 ≤ t
    · have v := Int.mul_le_mul_of_nonneg_left h (show 0 ≤ d by omega)
      rw [Int.mul_one] at v
      omega
    by_cases k : t ≤ -1
    · have v := Int.mul_le_mul_of_nonneg_left k (show 0 ≤ d by omega)
      rw [Int.mul_neg, Int.mul_one] at v
      omega
    omega
  rw [tz, Int.mul_zero] at h30
  omega

theorem any_row_zero (a d t w b : Int) (hd : 0 < d)
    (ha : -d ≤ 60*a ∧ 60*a ≤ d)
    (h30 : -d ≤ 60*(30*a-d*t) ∧ 60*(30*a-d*t) ≤ d)
    (hw : 0 ≤ w ∧ w ≤ 210)
    (hb : -d ≤ 60*(w*a-d*b) ∧ 60*(w*a-d*b) ≤ d) :
    b = 0 := by
  have ht := normalized_zero a d t hd ha h30
  have h : -(210*d) ≤ 1800*(w*a) ∧ 1800*(w*a) ≤ 210*d := by
    have l := Int.mul_le_mul_of_nonneg_left ht.2.1 hw.1
    have u := Int.mul_le_mul_of_nonneg_left ht.2.2 hw.1
    have z := Int.mul_le_mul_of_nonneg_right hw.2 (show 0 ≤ d by omega)
    rw [Int.mul_neg, Int.mul_left_comm w 1800 a] at l
    rw [Int.mul_left_comm w 1800 a] at u
    omega
  by_cases h1 : 1 ≤ b
  · have v := Int.mul_le_mul_of_nonneg_left h1 (show 0 ≤ d by omega)
    rw [Int.mul_one] at v
    omega
  by_cases h2 : b ≤ -1
  · have v := Int.mul_le_mul_of_nonneg_left h2 (show 0 ≤ d by omega)
    rw [Int.mul_neg, Int.mul_one] at v
    omega
  omega

def table : List Nat := [1,2,3,4,5,30,42,66,77,105,120,143,182,195,210]
def safeAtOne (d : Nat) : Bool :=
  table.all (fun w => decide (d ≤ 16 * min (w%d) (d-w%d)))

theorem small_times : safeAtOne 9 = true ∧ safeAtOne 16 = true := by decide

#print axioms normalized_zero
#print axioms any_row_zero
#print axioms small_times
end A00K28
