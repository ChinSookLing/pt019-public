/-
PT-019 TF-N · M5b: pigeonhole simultaneous approximation (R65 A00 FINAL v2 §1.1, boxes b^(N-2))
A03 Hesper · 2026-12-22 (+08) · Status: TEST.
-/
import Mathlib.Algebra.Order.Floor
import Mathlib.Data.Rat.Floor
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Combinatorics.Pigeonhole
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace TF8

theorem box_close (b : ℕ) (hb : 0 < b) (x y : ℚ) (hx0 : 0 ≤ x) (hx1 : x < 1) (hy0 : 0 ≤ y) (hy1 : y < 1)
    (h : ⌊(b : ℚ) * x⌋₊ = ⌊(b : ℚ) * y⌋₊) : |x - y| < 1 / b := by
  have hbq : (0 : ℚ) < b := by exact_mod_cast hb
  have a1 := Nat.floor_le (mul_nonneg hbq.le hx0)
  have a2 := Nat.lt_floor_add_one ((b : ℚ) * x)
  have b1 := Nat.floor_le (mul_nonneg hbq.le hy0)
  have b2 := Nat.lt_floor_add_one ((b : ℚ) * y)
  rw [h] at a1 a2
  have k1 : (b : ℚ) * x - b * y < 1 := by linarith
  have k2 : (b : ℚ) * x - b * y > -1 := by linarith
  have hk : |(b : ℚ) * (x - y)| < 1 := by rw [abs_lt]; constructor <;> linarith
  rw [abs_mul, abs_of_pos hbq] at hk
  rw [lt_div_iff₀ hbq]; linarith

theorem box_index_lt (b : ℕ) (hb : 0 < b) (x : ℚ) (hx0 : 0 ≤ x) (hx1 : x < 1) : ⌊(b : ℚ) * x⌋₊ < b := by
  have hbq : (0 : ℚ) < b := by exact_mod_cast hb
  rw [Nat.floor_lt (mul_nonneg hbq.le hx0)]
  nlinarith

/-- Dirichlet-type box principle. -/
theorem simult_approx (m b : ℕ) (hb : 0 < b) (V : ℕ) (hV : 0 < V) (v : Fin m → ℕ) :
    ∃ k : ℕ, 1 ≤ k ∧ k ≤ b ^ m ∧ ∃ a : Fin m → ℤ,
      ∀ i, |(a i : ℚ) - (k : ℚ) * v i / V| < 1 / b := by
  let g : ℕ → Fin m → ℚ := fun k i => Int.fract ((k : ℚ) * v i / V)
  let f : Fin (b ^ m + 1) → (Fin m → Fin b) := fun k i =>
    ⟨⌊(b : ℚ) * g k i⌋₊, box_index_lt b hb _ (Int.fract_nonneg _) (Int.fract_lt_one _)⟩
  have hcard : Fintype.card (Fin m → Fin b) < Fintype.card (Fin (b ^ m + 1)) := by
    simp
  obtain ⟨k1, k2, hne, heq⟩ := Fintype.exists_ne_map_eq_of_card_lt f hcard
  -- order them
  wlog hlt : (k1 : ℕ) < k2 generalizing k1 k2
  · exact this k2 k1 (Ne.symm hne) heq.symm (by
      have : (k1 : ℕ) ≠ k2 := fun h => hne (Fin.ext h)
      omega)
  refine ⟨k2 - k1, by omega, by have := k2.isLt; omega, fun i => ⌊(k2 : ℚ) * v i / V⌋ - ⌊(k1 : ℚ) * v i / V⌋, ?_⟩
  intro i
  have hi : ⌊(b : ℚ) * g k1 i⌋₊ = ⌊(b : ℚ) * g k2 i⌋₊ := by
    have := congrFun heq i
    simp only [f, Fin.mk.injEq] at this
    exact this
  have hc := box_close b hb _ _ (Int.fract_nonneg _) (Int.fract_lt_one _) (Int.fract_nonneg _)
    (Int.fract_lt_one _) hi
  have e : ((⌊(k2 : ℚ) * v i / V⌋ - ⌊(k1 : ℚ) * v i / V⌋ : ℤ) : ℚ) - ((k2 - k1 : ℕ) : ℚ) * v i / V
      = g k1 i - g k2 i := by
    simp only [g, Int.fract]
    rw [Nat.cast_sub hlt.le]
    push_cast; ring
  rw [e]; exact hc

end TF8
