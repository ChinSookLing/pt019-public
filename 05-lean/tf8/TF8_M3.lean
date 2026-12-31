/-
PT-019 TF-N · N = 8 · M3 integer bridge for the 8p fixed grid (R65 A00 FINAL v2 §3.1 normalisation)
A03 Hesper · 2026-12-22 (+08) · Status: TEST (formal check; PROOF ruled by A00 only).
From `gridCheck p = true` (decided by native_decide per prime) to: seven integer speeds, the first odd,
none divisible by p, have a common numerator a (0 < a < 8p) with fold(a*v, 8p) ≥ p.
-/
import Mathlib.Data.ZMod.Basic
import TF8G.Grid

namespace TF8

theorem fold_zmod (M b c : ℕ) : fold (b * c) M = fold (((b : ZMod M) * (c : ZMod M)).val) M := by
  rw [← Nat.cast_mul, ZMod.val_natCast, fold_mod]

theorem coprime8_of_odd (n : ℕ) (h : n % 2 = 1) : Nat.Coprime n 8 := by
  unfold Nat.Coprime
  rw [Nat.gcd_comm, Nat.gcd_rec]
  rcases (by omega : n % 8 = 1 ∨ n % 8 = 3 ∨ n % 8 = 5 ∨ n % 8 = 7) with h' | h' | h' | h' <;>
    rw [h'] <;> decide

theorem grid8_int (p : ℕ) (hpr : p.Prime) (hc : gridCheck p = true)
    (x0 : ℤ) (rest : List ℤ) (hl : rest.length = 6) (hodd : x0.natAbs % 2 = 1)
    (hnd : ∀ x ∈ x0 :: rest, ¬ (p : ℤ) ∣ x) :
    ∃ a : ℕ, 0 < a ∧ a < 8 * p ∧
      ∀ x ∈ x0 :: rest, p ≤ fold (a * ((x : ZMod (8 * p)).val)) (8 * p) := by
  have hp0 : 0 < p := hpr.pos
  set M := 8 * p with hMdef
  have hM : 0 < M := by omega
  haveI : NeZero M := ⟨by omega⟩
  have hMeq : 2 * (2 * (2 * p)) = M := by omega
  -- the anchor is a unit
  have hx0p : ¬ p ∣ x0.natAbs := fun h => hnd x0 (List.mem_cons_self _ _) (Int.ofNat_dvd_left.mpr h)
  have hcop : Nat.Coprime x0.natAbs M :=
    Nat.Coprime.mul_right (coprime8_of_odd _ hodd)
      (Nat.Coprime.symm ((Nat.Prime.coprime_iff_not_dvd hpr).mpr hx0p))
  let e : (ZMod M)ˣ := ZMod.unitOfCoprime _ hcop
  have hx0 : (x0 : ZMod M) = (e : ZMod M) ∨ (x0 : ZMod M) = -(e : ZMod M) := by
    rw [ZMod.coe_unitOfCoprime]
    rcases Int.natAbs_eq x0 with h | h
    · left; exact (congrArg (fun z : ℤ => (z : ZMod M)) h).trans (Int.cast_natCast _)
    · right
      exact (congrArg (fun z : ℤ => (z : ZMod M)) h).trans (by rw [Int.cast_neg, Int.cast_natCast])
  obtain ⟨u, hu⟩ : ∃ u : ZMod M, u * (x0 : ZMod M) = 1 := by
    rcases hx0 with h | h
    · exact ⟨(e⁻¹ : (ZMod M)ˣ), by rw [h]; simp⟩
    · exact ⟨-(e⁻¹ : (ZMod M)ˣ), by rw [h]; simp⟩
  -- the normalised list
  let w : List ℕ := rest.map (fun (x : ℤ) => (u * (x : ZMod M)).val)
  have hwl : w.length = 6 := by simp [w, hl]
  have hwp : ∀ y ∈ w, y % p ≠ 0 := by
    intro y hy hzero
    obtain ⟨x, hx, rfl⟩ := List.mem_map.mp hy
    apply hnd x (List.mem_cons_of_mem _ hx)
    have hdvd : p ∣ M := ⟨8, by omega⟩
    have hval : (((u * (x : ZMod M)).val : ℕ) : ZMod p) = 0 :=
      (ZMod.natCast_zmod_eq_zero_iff_dvd _ _).mpr (Nat.dvd_of_mod_eq_zero hzero)
    have hxe : (x : ZMod M) = (x0 : ZMod M) * (((u * (x : ZMod M)).val : ℕ) : ZMod M) := by
      rw [ZMod.natCast_zmod_val, ← mul_assoc, mul_comm (x0 : ZMod M) u, hu, one_mul]
    have := congrArg (ZMod.castHom hdvd (ZMod p)) hxe
    rw [map_mul, map_intCast, map_intCast, map_natCast, hval, mul_zero] at this
    exact (ZMod.intCast_zmod_eq_zero_iff_dvd x p).mp this
  obtain ⟨a, ha⟩ := (Classical.byContradiction fun hne => by
    have := grid_core_of_check p hc w hwl hwp
    exact hne this : ∃ a, safeAt (2 * (2 * (2 * p))) w a)
  rw [hMeq] at ha
  obtain ⟨ha0, haw⟩ := ha
  -- the actual numerator
  have key : ∀ x : ℤ, fold (((a : ZMod M) * u).val * ((x : ZMod M)).val) M
      = fold ((((a : ZMod M) * u) * (x : ZMod M)).val) M := by
    intro x; rw [fold_zmod, ZMod.natCast_zmod_val, ZMod.natCast_zmod_val]
  have hall : ∀ x ∈ x0 :: rest, p ≤ fold (((a : ZMod M) * u).val * ((x : ZMod M)).val) M := by
    intro x hx
    rw [key]
    rcases List.mem_cons.mp hx with rfl | hx
    · rw [mul_assoc, hu, mul_one, ZMod.val_natCast, fold_mod]; omega
    · have := haw ((u * (x : ZMod M)).val) (List.mem_map.mpr ⟨x, hx, rfl⟩)
      rw [fold_zmod, ZMod.natCast_zmod_val, ← mul_assoc] at this
      omega
  refine ⟨((a : ZMod M) * u).val, ?_, ZMod.val_lt _, hall⟩
  rcases Nat.eq_zero_or_pos (((a : ZMod M) * u).val) with h0 | h0
  · have := hall x0 (List.mem_cons_self _ _)
    rw [h0, Nat.zero_mul, fold_zero_mod] at this; omega
  · exact h0

end TF8
