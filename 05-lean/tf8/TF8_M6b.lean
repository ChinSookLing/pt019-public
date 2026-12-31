/-
PT-019 TF-N · M6b: integer bridge for the general-N L0 grid (R65 A00 FINAL v2 §3, L0)
A03 Hesper · 2026-12-22 (+08) · Status: TEST.
-/
import Mathlib.Data.ZMod.Basic
import TF8G.GridN
import PT019.TF8_M3

namespace TF8

theorem gridN_int (N p r K : ℕ) (ks qs : List ℕ) (hpr : p.Prime) (hc : gridCheckN N p r ks qs = true)
    (hD : topD ks p = p * K) (hK : 0 < K) (hco : Nat.Coprime p K) (hqK : ∀ q ∈ qs, q ∣ K)
    (x0 : ℤ) (rest : List ℤ) (hl : rest.length = r)
    (hnd : ∀ x ∈ x0 :: rest, ¬ (p : ℤ) ∣ x)
    (hprim : ∀ q ∈ qs, ∃ x ∈ x0 :: rest, ¬ (q : ℤ) ∣ x) :
    ∃ a : ℕ, 0 < a ∧ a < p * K ∧
      ∀ x ∈ x0 :: rest, p * K ≤ N * fold (a * ((x : ZMod (p * K)).val)) (p * K) := by
  have hp2 := hpr.two_le
  set D := p * K with hDdef
  have hD0 : 0 < D := Nat.mul_pos (by omega) hK
  haveI : NeZero D := ⟨by omega⟩
  haveI : Fact p.Prime := ⟨hpr⟩
  have hpD : p ∣ D := ⟨K, rfl⟩
  -- inverse of the anchor mod p
  have hx0 : ((x0 : ZMod p)) ≠ 0 := by
    intro h; exact hnd x0 (List.mem_cons_self _ _) ((ZMod.intCast_zmod_eq_zero_iff_dvd x0 p).mp h)
  set u : ZMod p := (x0 : ZMod p)⁻¹
  have hu : u * (x0 : ZMod p) = 1 := inv_mul_cancel₀ hx0
  -- CRT unit
  let U : ℕ := (Nat.chineseRemainder hco u.val 1).val
  have hUp : (U : ZMod p) = u := by
    have := (Nat.chineseRemainder hco u.val 1).prop.1
    have h2 : (U : ZMod p) = ((u.val : ℕ) : ZMod p) := (ZMod.natCast_eq_natCast_iff _ _ p).mpr this
    rw [h2, ZMod.natCast_zmod_val]
  have hUq : ∀ q ∈ qs, (U : ZMod q) = 1 := by
    intro q hq
    have h1 := (Nat.chineseRemainder hco u.val 1).prop.2
    have h2 : U ≡ 1 [MOD q] := Nat.ModEq.of_dvd (hqK q hq) h1
    rw [(ZMod.natCast_eq_natCast_iff _ _ q).mpr h2, Nat.cast_one]
  -- the normalised list
  let f : ℤ → ℕ := fun x => ((U : ZMod D) * (x : ZMod D)).val
  have hcastp : ∀ x : ℤ, ((f x : ℕ) : ZMod p) = u * (x : ZMod p) := by
    intro x
    have := congrArg (ZMod.castHom hpD (ZMod p)) (ZMod.natCast_zmod_val ((U : ZMod D) * (x : ZMod D)))
    rw [map_natCast, map_mul, map_natCast, map_intCast, hUp] at this
    exact this
  let w : List ℕ := (x0 :: rest).map f
  have hQ : QpN p r w := by
    refine ⟨f x0, rest.map f, rfl, ?_, by simp [hl], ?_⟩
    · have h1 : ((f x0 : ℕ) : ZMod p) = 1 := by rw [hcastp, hu]
      have := congrArg ZMod.val h1
      rw [ZMod.val_natCast, ZMod.val_one] at this
      exact this
    · intro y hy hzero
      obtain ⟨x, hx, rfl⟩ := List.mem_map.mp hy
      have h1 : ((f x : ℕ) : ZMod p) = 0 := (ZMod.natCast_zmod_eq_zero_iff_dvd _ _).mpr (Nat.dvd_of_mod_eq_zero hzero)
      rw [hcastp] at h1
      have hxp : (x : ZMod p) ≠ 0 := by
        intro h; exact hnd x (List.mem_cons_of_mem _ hx) ((ZMod.intCast_zmod_eq_zero_iff_dvd x p).mp h)
      have hu0 : u ≠ 0 := inv_ne_zero hx0
      exact mul_ne_zero hu0 hxp h1
  -- some time is safe for w
  have hsafe : ∃ a, safeN N D w a := by
    apply Classical.byContradiction
    intro hne
    have hf : failsN N (topD ks p) w := by rw [hD]; exact fun a ha => hne ⟨a, ha⟩
    have hqs' : ∀ q ∈ qs, q ∣ topD ks p := by
      intro q hq; rw [hD]; exact Dvd.dvd.mul_left (hqK q hq) p
    obtain ⟨q, hq, hall⟩ := gridN_of_check N p r ks qs hc w hQ hqs' hf
    obtain ⟨x, hx, hnx⟩ := hprim q hq
    apply hnx
    have hqD : q ∣ D := Dvd.dvd.mul_left (hqK q hq) p
    have h0 : ((f x : ℕ) : ZMod q) = 0 :=
      (ZMod.natCast_zmod_eq_zero_iff_dvd _ _).mpr (Nat.dvd_of_mod_eq_zero (hall _ (List.mem_map.mpr ⟨x, hx, rfl⟩)))
    have := congrArg (ZMod.castHom hqD (ZMod q)) (ZMod.natCast_zmod_val ((U : ZMod D) * (x : ZMod D)))
    rw [map_natCast, map_mul, map_natCast, map_intCast, hUq q hq, one_mul, h0] at this
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd x q).mp this.symm
  obtain ⟨a, ha⟩ := hsafe
  have key : ∀ x : ℤ, fold (((a : ZMod D) * (U : ZMod D)).val * (x : ZMod D).val) D
      = fold (a * f x) D := by
    intro x
    rw [fold_zmod, fold_zmod, ZMod.natCast_zmod_val, ZMod.natCast_zmod_val, ZMod.natCast_zmod_val, mul_assoc]
  have hall : ∀ x ∈ x0 :: rest, D ≤ N * fold (((a : ZMod D) * (U : ZMod D)).val * (x : ZMod D).val) D := by
    intro x hx; rw [key]; exact ha (f x) (List.mem_map.mpr ⟨x, hx, rfl⟩)
  refine ⟨((a : ZMod D) * (U : ZMod D)).val, ?_, ZMod.val_lt _, hall⟩
  rcases Nat.eq_zero_or_pos (((a : ZMod D) * (U : ZMod D)).val) with h0 | h0
  · have := hall x0 (List.mem_cons_self _ _)
    rw [h0, Nat.zero_mul, fold_zero_mod, Nat.mul_zero] at this; omega
  · exact h0

end TF8
