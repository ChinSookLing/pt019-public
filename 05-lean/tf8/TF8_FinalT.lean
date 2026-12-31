/-
PT-019 TF-N · N = 8 · TOP THEOREM
A03 Hesper · 2026-12-22 (+08) · Status: TEST (Lean-checked; native_decide ⇒ axiom Lean.ofReduceBool).
`TF8.E8 : Ehyp 8`: any set of at most seven positive integer speeds has a rational time t
with every ‖t·x‖ ≥ 1/8 (‖·‖ = distance to the nearest integer). PROOF status ruled by A00 only.
-/
import PT019.TF8_FinalGrids

open Finset

namespace TF8

theorem exact0 : Exact 0 := by
  intro S _ h
  exact absurd h (Nat.succ_ne_zero _)

theorem exact1 : Exact 1 := by
  intro S _ h
  have : S = ∅ := Finset.card_eq_zero.mp (by omega)
  exact ⟨0, by simp [this]⟩

theorem exact2 : Exact 2 := by
  intro S h0 h
  obtain ⟨x, rfl⟩ := (Finset.card_eq_one (s := S)).mp (by omega)
  have hx : x ≠ 0 := fun h' => h0 (by simp [h'])
  have hxq : (x : ℚ) ≠ 0 := by exact_mod_cast hx
  refine ⟨1 / (2 * x), fun y hy => ?_⟩
  rw [Finset.mem_singleton] at hy; subst hy
  rw [show 1 / (2 * (y : ℚ)) * y = 1 / 2 by field_simp; ring]
  have hf : Int.fract ((1 : ℚ) / 2) = 1 / 2 := Int.fract_eq_self.mpr ⟨by norm_num, by norm_num⟩
  unfold dz
  rw [hf]
  norm_num

theorem ehyp2 : Ehyp 2 := ehyp_of_exact 2 (fun k hk => by
  interval_cases k
  · exact exact0
  · exact exact1
  · exact exact2)

theorem exact3 : Exact 3 := exact_core 1 ehyp2 3 (by norm_num) oracle3
theorem ehyp3 : Ehyp 3 := ehyp_of_exact 3 (fun k hk => by
  interval_cases k
  · exact exact0
  · exact exact1
  · exact exact2
  · exact exact3)
theorem exact4 : Exact 4 := exact_core 2 ehyp3 36 (by norm_num) oracle4
theorem ehyp4 : Ehyp 4 := ehyp_of_exact 4 (fun k hk => by
  interval_cases k
  · exact exact0
  · exact exact1
  · exact exact2
  · exact exact3
  · exact exact4)
theorem exact5 : Exact 5 := exact_core 3 ehyp4 1000 (by norm_num) oracle5
theorem ehyp5 : Ehyp 5 := ehyp_of_exact 5 (fun k hk => by
  interval_cases k
  · exact exact0
  · exact exact1
  · exact exact2
  · exact exact3
  · exact exact4
  · exact exact5)
theorem exact6 : Exact 6 := exact_core 4 ehyp5 50625 (by norm_num) oracle6
theorem ehyp6 : Ehyp 6 := ehyp_of_exact 6 (fun k hk => by
  interval_cases k
  · exact exact0
  · exact exact1
  · exact exact2
  · exact exact3
  · exact exact4
  · exact exact5
  · exact exact6)
theorem exact7 : Exact 7 := exact_core 5 ehyp6 4084101 (by norm_num) oracle7
theorem ehyp7 : Ehyp 7 := ehyp_of_exact 7 (fun k hk => by
  interval_cases k
  · exact exact0
  · exact exact1
  · exact exact2
  · exact exact3
  · exact exact4
  · exact exact5
  · exact exact6
  · exact exact7)
theorem exact8 : Exact 8 := exact_core 6 ehyp7 481890304 (by norm_num) oracle8
theorem E8 : Ehyp 8 := ehyp_of_exact 8 (fun k hk => by
  interval_cases k
  · exact exact0
  · exact exact1
  · exact exact2
  · exact exact3
  · exact exact4
  · exact exact5
  · exact exact6
  · exact exact7
  · exact exact8)

end TF8

#print axioms TF8.E8

namespace TF8

theorem dz_neg (x : ℚ) : dz (-x) = dz x := by
  unfold dz
  rcases eq_or_ne (Int.fract x) 0 with h | h
  · have : Int.fract (-x) = 0 := by
      rw [Int.fract_neg_eq_zero]; exact h
    rw [this, h]
  · rw [Int.fract_neg h, min_comm]; ring_nf

/-- TF-N at N = 8 for any seven nonzero integer speeds (repeats and signs allowed). -/
theorem E8_int (v : Fin 7 → ℤ) (hv : ∀ i, v i ≠ 0) :
    ∃ t : ℚ, ∀ i, (1 : ℚ) / 8 ≤ dz (t * v i) := by
  classical
  let S : Finset ℕ := Finset.univ.image (fun i => (v i).natAbs)
  have h0 : 0 ∉ S := by
    simp only [S, Finset.mem_image, Finset.mem_univ, true_and, not_exists]
    intro i h; exact hv i (Int.natAbs_eq_zero.mp h)
  have hc : S.card + 1 ≤ 8 := by
    have := Finset.card_image_le (s := (Finset.univ : Finset (Fin 7))) (f := fun i => (v i).natAbs)
    rw [Finset.card_univ, Fintype.card_fin] at this
    show (Finset.univ.image (fun i => (v i).natAbs)).card + 1 ≤ 8
    omega
  obtain ⟨t, ht⟩ := E8 S h0 hc
  refine ⟨t, fun i => ?_⟩
  have hm : (v i).natAbs ∈ S := Finset.mem_image.mpr ⟨i, Finset.mem_univ _, rfl⟩
  have := ht _ hm
  have hcast : (((v i).natAbs : ℕ) : ℚ) = |((v i : ℤ) : ℚ)| := by
    rw [Nat.cast_natAbs, Int.cast_abs]
  rw [hcast] at this
  rcases abs_choice ((v i : ℤ) : ℚ) with h | h
  · rw [h] at this; simpa using this
  · rw [h, mul_neg, dz_neg] at this; simpa using this

end TF8

#print axioms TF8.E8_int
