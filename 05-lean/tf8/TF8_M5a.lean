/-
PT-019 TF-N · M5a: distance to nearest integer and the descent read-back (R65 A00 FINAL v2 §1.1)
A03 Hesper · 2026-12-22 (+08) · Status: TEST (formal check; PROOF ruled by A00 only).
-/
import Mathlib.Algebra.Order.Round
import Mathlib.Algebra.Order.Floor
import Mathlib.Data.Rat.Floor
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TF8

/-- distance to the nearest integer -/
def dz (x : ℚ) : ℚ := min (Int.fract x) (1 - Int.fract x)

theorem dz_le (x : ℚ) (j : ℤ) : dz x ≤ |x - j| := by
  unfold dz
  have hf := Int.floor_le x
  have hf2 := Int.lt_floor_add_one x
  have hfr : Int.fract x = x - ⌊x⌋ := rfl
  rcases le_or_lt (j : ℚ) ⌊x⌋ with h | h
  · -- j ≤ ⌊x⌋
    apply min_le_of_left_le
    rw [abs_of_nonneg (by linarith)]; linarith
  · -- j ≥ ⌊x⌋ + 1
    have h' : (⌊x⌋ : ℚ) + 1 ≤ j := by exact_mod_cast (Int.cast_lt.mp h)
    apply min_le_of_right_le
    rw [abs_of_nonpos (by linarith)]; linarith

theorem dz_exists (x : ℚ) : ∃ j : ℤ, dz x = |x - j| := by
  unfold dz
  have hf := Int.fract_nonneg x
  have hf1 := Int.fract_lt_one x
  rcases le_total (Int.fract x) (1 - Int.fract x) with h | h
  · refine ⟨⌊x⌋, ?_⟩
    rw [min_eq_left h, abs_of_nonneg (by have := Int.floor_le x; linarith)]
    rfl
  · refine ⟨⌊x⌋ + 1, ?_⟩
    rw [min_eq_right h]
    have : x - ((⌊x⌋ + 1 : ℤ) : ℚ) = Int.fract x - 1 := by
      push_cast; rw [Int.fract]; ring
    rw [this, abs_of_nonpos (by linarith)]; ring

theorem dz_lip (x y : ℚ) : dz y - |x - y| ≤ dz x := by
  obtain ⟨j, hj⟩ := dz_exists x
  have := dz_le y j
  have h2 : |y - j| ≤ |y - x| + |x - j| := abs_sub_le y x j
  rw [abs_sub_comm y x] at h2
  linarith

theorem dz_add_int (x : ℚ) (j : ℤ) : dz (x + j) = dz x := by
  unfold dz; rw [Int.fract_add_int]

theorem dz_sub_int (x : ℚ) (j : ℤ) : dz (x - j) = dz x := by
  unfold dz; rw [Int.fract_sub_int]

/-- Read-back (§1.1): from a child time `s` for `w = A v + B a` to a parent time. -/
theorem readback (A B : ℤ) (s τ : ℚ) (c e : ℚ) {ι : Type*} (v a w : ι → ℤ)
    (hw : ∀ i, w i = A * v i + B * a i) (hs : ∀ i, c ≤ dz (s * w i))
    (he : ∀ i, |(a i : ℚ) - τ * v i| ≤ e) :
    ∀ i, c - e / 2 ≤ dz ((A * s + (B * s - round (B * s)) * τ) * v i) := by
  intro i
  set j : ℤ := round ((B : ℚ) * s)
  set r : ℚ := B * s - j
  have hr : |r| ≤ 1 / 2 := abs_sub_round _
  have key : (A * s + r * τ) * v i = s * w i - (j * a i : ℤ) - r * ((a i : ℚ) - τ * v i) := by
    rw [hw i]; push_cast; simp only [r]; ring
  have e2 : s * w i - ((j * a i : ℤ) : ℚ) - r * ((a i : ℚ) - τ * v i)
      = (s * w i - r * ((a i : ℚ) - τ * v i)) - ((j * a i : ℤ) : ℚ) := by ring
  rw [key, e2, dz_sub_int]
  have hl := dz_lip (s * w i - r * ((a i : ℚ) - τ * v i)) (s * w i)
  have hb : |s * w i - r * ((a i : ℚ) - τ * v i) - s * w i| ≤ e / 2 := by
    rw [show s * w i - r * ((a i : ℚ) - τ * v i) - s * w i = -(r * ((a i : ℚ) - τ * v i)) by ring,
      abs_neg, abs_mul]
    have h0 : 0 ≤ |(a i : ℚ) - τ * v i| := abs_nonneg _
    have := he i
    nlinarith [abs_nonneg r]
  have := hs i
  linarith

end TF8
