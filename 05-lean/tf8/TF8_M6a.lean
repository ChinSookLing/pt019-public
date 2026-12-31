/-
PT-019 TF-N · M6a: small lemmas for the assembly (fold ↔ dz, Bezout over a finset, prime avoidance)
A03 Hesper · 2026-12-22 (+08) · Status: TEST.
-/
import Mathlib.Data.Rat.Floor
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Algebra.GCDMonoid.Nat
import Mathlib.Data.Int.GCD
import Mathlib.Data.Finset.Sort
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Nat.Squarefree
import PT019.TF8_M5a
import TF8G.Grid

open Finset

namespace TF8

theorem dz_frac (a x D : ℕ) (hD : 0 < D) :
    dz ((a : ℚ) / D * x) = (fold (a * x) D : ℚ) / D := by
  have hDq : (0 : ℚ) < D := by exact_mod_cast hD
  have e : (a : ℚ) / D * x = ((a * x : ℕ) : ℚ) / D := by push_cast; ring
  rw [e]
  unfold dz fold
  rw [Int.fract_div_natCast_eq_div_natCast_mod]
  have hr := Nat.mod_lt (a * x) hD
  rw [show (1 : ℚ) - ((a * x % D : ℕ) : ℚ) / D = ((D - a * x % D : ℕ) : ℚ) / D by
    rw [Nat.cast_sub hr.le]; field_simp]
  rw [min_div_div_right hDq.le]
  norm_cast

theorem bezout_finset (S : Finset ℕ) : ∃ u : ℕ → ℤ, ∑ x ∈ S, u x * x = ((S.gcd id : ℕ) : ℤ) := by
  classical
  induction S using Finset.induction_on with
  | empty => exact ⟨fun _ => 0, by simp⟩
  | @insert a s has ih =>
    obtain ⟨u, hu⟩ := ih
    refine ⟨fun x => if x = a then (a.gcdA (s.gcd id)) else (a.gcdB (s.gcd id)) * u x, ?_⟩
    rw [Finset.sum_insert has, Finset.gcd_insert]
    simp only [if_pos rfl, id]
    have hs : ∑ x ∈ s, (if x = a then a.gcdA (s.gcd id) else a.gcdB (s.gcd id) * u x) * (x : ℤ)
        = a.gcdB (s.gcd id) * ∑ x ∈ s, u x * x := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro x hx
      have : x ≠ a := fun h => has (h ▸ hx)
      rw [if_neg this]; ring
    rw [hs, hu]
    have := Nat.gcd_eq_gcd_ab a (s.gcd id)
    have hg : (gcd a (s.gcd id) : ℕ) = Nat.gcd a (s.gcd id) := rfl
    rw [hg, this]; simp only [if_true]; ring

/-- prime avoidance by counting fibres -/
theorem prime_avoid (P : Finset ℕ) (hP : ∀ p ∈ P, p.Prime ∧ 131 ≤ p) (r c B : ℕ)
    (hB : B < 131 ^ (c + 1)) (hcard : r * c < P.card) (x : Fin r → ℕ) (hpos : ∀ i, 0 < x i)
    (hle : ∀ i, x i ≤ B) : ∃ p ∈ P, ∀ i, ¬ p ∣ x i := by
  classical
  rcases Nat.eq_zero_or_pos r with hr | hr
  · subst hr
    obtain ⟨p, hp⟩ : P.Nonempty := Finset.card_pos.mp (by omega)
    exact ⟨p, hp, fun i => i.elim0⟩
  haveI : Nonempty (Fin r) := ⟨⟨0, hr⟩⟩
  by_contra hcon
  push_neg at hcon
  choose! f hf using hcon
  let F : Fin r → Finset ℕ := fun i => P.filter (fun p => f p = i)
  have hFsub : ∀ i, F i ⊆ P := fun i => filter_subset _ _
  have hFdvd : ∀ i, ∏ p ∈ F i, p ∣ x i := by
    intro i
    apply Finset.prod_primes_dvd
    · intro p hp; exact (hP p (hFsub i hp)).1.prime
    · intro p hp
      have hp' := (mem_filter.mp hp)
      have := hf p hp'.1
      rw [hp'.2] at this; exact this
  have hFc : ∀ i, (F i).card ≤ c := by
    intro i
    by_contra h
    push_neg at h
    have h1 : 131 ^ (F i).card ≤ ∏ p ∈ F i, p := by
      rw [← Finset.prod_const]
      exact Finset.prod_le_prod' (fun p hp => (hP p (hFsub i hp)).2)
    have h2 : 131 ^ (c + 1) ≤ 131 ^ (F i).card := Nat.pow_le_pow_right (by norm_num) h
    have h3 := (Nat.le_of_dvd (hpos i) (hFdvd i)).trans (hle i)
    omega
  have hsum : ∑ i, (F i).card = P.card := by
    have := Finset.card_eq_sum_card_fiberwise (f := f) (s := P) (t := (univ : Finset (Fin r)))
      (fun p _ => mem_univ _)
    rw [this]
  have : ∑ i, (F i).card ≤ ∑ _i : Fin r, c := Finset.sum_le_sum (fun i _ => hFc i)
  simp at this
  omega

end TF8
