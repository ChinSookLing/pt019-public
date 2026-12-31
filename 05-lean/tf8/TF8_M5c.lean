/-
PT-019 TF-N · M5c: large-speed descent (R65 A00 FINAL v2 §1.1), general N = m + 2
A03 Hesper · 2026-12-22 (+08) · Status: TEST (formal check; PROOF ruled by A00 only).
-/
import PT019.TF8_M5a
import PT019.TF8_M5b
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.FieldSimp

open Finset

namespace TF8

/-- `E_N` in set form: any set of at most `N-1` positive speeds has a time with all folds ≥ 1/N. -/
def Ehyp (N : ℕ) : Prop :=
  ∀ S : Finset ℕ, 0 ∉ S → S.card + 1 ≤ N → ∃ t : ℚ, ∀ x ∈ S, (1 : ℚ) / N ≤ dz (t * x)

theorem descent (m : ℕ) (hE : Ehyp (m + 1)) (v : Fin (m + 1) → ℕ)
    (hinj : Function.Injective v) (hpos : ∀ i, 0 < v i)
    (hmin : ∀ i, v 0 ≤ v i) (hmax : ∀ i, v i ≤ v (Fin.last m))
    (hbez : ∃ u : Fin (m + 1) → ℤ, ∑ i, u i * (v i : ℤ) = 1)
    (hbig : ((m + 2) * (m + 1) / 2) ^ m < v (Fin.last m)) :
    ∃ t : ℚ, ∀ i, (1 : ℚ) / (m + 2) ≤ dz (t * v i) := by
  set b := (m + 2) * (m + 1) / 2 with hbdef
  have h2b : 2 * b = (m + 2) * (m + 1) := by
    rw [hbdef]; apply Nat.mul_div_cancel'
    exact (Nat.even_mul_succ_self (m + 1)).two_dvd |>.trans (by rw [Nat.mul_comm])
  have hb : 0 < b := by nlinarith
  set V := v (Fin.last m) with hVdef
  have hV : 0 < V := hpos _
  obtain ⟨k, hk1, hkB, a', ha'⟩ := simult_approx m b hb V hV (fun i => v i.castSucc)
  have hkV : k < V := lt_of_le_of_lt hkB hbig
  let a : Fin (m + 1) → ℤ := Fin.lastCases (k : ℤ) a'
  have ha_last : a (Fin.last m) = k := by simp [a]
  have ha_cs : ∀ i : Fin m, a i.castSucc = a' i := by intro i; simp [a]
  set τ : ℚ := (k : ℚ) / V with hτ
  have hVq : (0 : ℚ) < V := by exact_mod_cast hV
  have he : ∀ i, |(a i : ℚ) - τ * ((v i : ℤ) : ℚ)| ≤ 1 / b := by
    intro i
    refine Fin.lastCases ?_ (fun j => ?_) i
    · rw [ha_last]; simp only [Int.cast_natCast, hτ, ← hVdef]
      rw [div_mul_cancel₀ _ hVq.ne', sub_self, abs_zero]; positivity
    · rw [ha_cs]
      have := ha' j
      simp only [Int.cast_natCast]
      rw [show τ * (v j.castSucc : ℚ) = (k : ℚ) * v j.castSucc / V by rw [hτ]; ring]
      exact this.le
  -- non-parallel
  let z : Fin (m + 1) → ℤ := fun i => (v 0 : ℤ) * a i - a 0 * v i
  have hz0 : z 0 = 0 := by simp only [z]; ring
  have hz : ∃ i, z i ≠ 0 := by
    by_contra hall
    push_neg at hall
    have hpar : ∀ i, (V : ℤ) * a i = k * v i := by
      intro i
      have h1 := hall i
      have h2 := hall (Fin.last m)
      simp only [z, ha_last] at h1 h2
      have hv0 : (0 : ℤ) < v 0 := by exact_mod_cast hpos 0
      have : (v 0 : ℤ) * ((V : ℤ) * a i) = (v 0 : ℤ) * (k * v i) := by
        have e1 : (v 0 : ℤ) * a i = a 0 * v i := by linarith
        have e2 : (v 0 : ℤ) * k = a 0 * V := by rw [← hVdef] at h2; linarith
        calc (v 0 : ℤ) * ((V : ℤ) * a i) = V * ((v 0 : ℤ) * a i) := by ring
          _ = V * (a 0 * v i) := by rw [e1]
          _ = (a 0 * V) * v i := by ring
          _ = ((v 0 : ℤ) * k) * v i := by rw [e2]
          _ = (v 0 : ℤ) * (k * v i) := by ring
      exact mul_left_cancel₀ hv0.ne' this
    obtain ⟨u, hu⟩ := hbez
    have hdvd : (V : ℤ) ∣ k := by
      have : (k : ℤ) = ∑ i, u i * (k * v i) := by
        rw [show (∑ i, u i * ((k : ℤ) * v i)) = k * ∑ i, u i * (v i : ℤ) by
          rw [Finset.mul_sum]; congr 1; ext i; ring, hu, mul_one]
      rw [this]
      apply Finset.dvd_sum
      intro i _
      rw [← hpar i]; exact ⟨u i * a i, by ring⟩
    have := Int.le_of_dvd (by exact_mod_cast hk1) hdvd
    have : (V : ℤ) ≤ k := this
    omega
  -- orientation
  obtain ⟨ε, hε, hneg⟩ : ∃ ε : ℤ, (ε = 1 ∨ ε = -1) ∧ ∃ i, ε * z i < 0 := by
    obtain ⟨i, hi⟩ := hz
    rcases lt_or_gt_of_ne hi with h | h
    · exact ⟨1, Or.inl rfl, i, by linarith⟩
    · exact ⟨-1, Or.inr rfl, i, by linarith⟩
  let Z : Fin (m + 1) → ℤ := fun i => ε * z i
  have hZ0 : Z 0 = 0 := by simp only [Z, hz0, mul_zero]
  let T := univ.filter (fun i => Z i < 0)
  have hT : T.Nonempty := by
    obtain ⟨i, hi⟩ := hneg; exact ⟨i, by simp [T, Z, hi]⟩
  let ratio : Fin (m + 1) → ℚ := fun i => ((v i : ℚ) - v 0) / (-(Z i : ℚ))
  obtain ⟨istar, hist, hmin'⟩ := Finset.exists_min_image T ratio hT
  have hZs : Z istar < 0 := by simpa [T] using hist
  have hs0 : istar ≠ 0 := by intro h; rw [h, hZ0] at hZs; exact lt_irrefl 0 hZs
  set h : ℚ := ratio istar with hhdef
  have hZsq : (0 : ℚ) < -(Z istar : ℚ) := by
    have : (Z istar : ℚ) < 0 := by exact_mod_cast hZs
    linarith
  have hh0 : 0 ≤ h := by
    apply div_nonneg _ hZsq.le
    have := hmin istar; simp only [sub_nonneg]; exact_mod_cast this
  -- the new vector w = v + h Z
  have hw_ge : ∀ i, (v 0 : ℚ) ≤ v i + h * Z i := by
    intro i
    rcases le_or_lt 0 (Z i) with hz' | hz'
    · have := hmin i
      have h1 : (v 0 : ℚ) ≤ v i := by exact_mod_cast this
      have h2 : 0 ≤ h * (Z i : ℚ) := mul_nonneg hh0 (by exact_mod_cast hz')
      linarith
    · have hiT : i ∈ T := by simp [T, hz']
      have hle := hmin' i hiT
      have hZq : (0 : ℚ) < -(Z i : ℚ) := by
        have : (Z i : ℚ) < 0 := by exact_mod_cast hz'
        linarith
      have : h * (-(Z i : ℚ)) ≤ (v i : ℚ) - v 0 := by
        have := (le_div_iff₀ hZq).mp hle
        linarith
      linarith
  have hw_star : (v istar : ℚ) + h * Z istar = v 0 := by
    simp only [hhdef, ratio]
    field_simp
    ring
  -- clear denominators
  set q : ℕ := h.den
  set p : ℤ := h.num
  have hq : (0 : ℚ) < q := by exact_mod_cast h.den_pos
  have hhq : h = (p : ℚ) / q := (Rat.num_div_den h).symm
  let W : Fin (m + 1) → ℤ := fun i => (q : ℤ) * v i + p * Z i
  have hWq : ∀ i, (W i : ℚ) = q * ((v i : ℚ) + h * Z i) := by
    intro i; simp only [W]; push_cast; rw [hhq]; field_simp; ring
  have hWpos : ∀ i, 0 < W i := by
    intro i
    have h1 := hw_ge i
    have h2 : (0 : ℚ) < v 0 := by exact_mod_cast hpos 0
    have : (0 : ℚ) < W i := by rw [hWq]; exact mul_pos hq (by linarith)
    exact_mod_cast this
  have hWeq : W istar = W 0 := by
    have : (W istar : ℚ) = W 0 := by
      rw [hWq, hWq, hw_star, hZ0]; simp
    exact_mod_cast this
  have hWAB : ∀ i, W i = ((q : ℤ) - p * ε * a 0) * v i + (p * ε * v 0) * a i := by
    intro i; simp only [W, Z, z]; ring
  -- apply the hypothesis on fewer speeds
  let S : Finset ℕ := univ.image (fun i => (W i).toNat)
  have hS0 : 0 ∉ S := by
    simp only [S, mem_image, mem_univ, true_and, not_exists]
    intro i hi; have := hWpos i; omega
  have hScard : S.card + 1 ≤ m + 1 := by
    have hle : S.card ≤ (univ : Finset (Fin (m + 1))).card := Finset.card_image_le
    have hne : S.card ≠ (univ : Finset (Fin (m + 1))).card := by
      intro heq
      have hinj' := Finset.injOn_of_card_image_eq heq
      exact hs0 (hinj' (mem_coe.mpr (mem_univ _)) (mem_coe.mpr (mem_univ _)) (by simp only; rw [hWeq]))
    have : S.card < m + 1 := by
      have := lt_of_le_of_ne hle hne; simpa using this
    omega
  obtain ⟨s0, hs0'⟩ := hE S hS0 hScard
  have hsW : ∀ i, (1 : ℚ) / (m + 1 : ℕ) ≤ dz (s0 * W i) := by
    intro i
    have := hs0' ((W i).toNat) (mem_image.mpr ⟨i, mem_univ _, rfl⟩)
    have hc : (((W i).toNat : ℕ) : ℚ) = (W i : ℚ) := by
      have : (((W i).toNat : ℤ)) = W i := Int.toNat_of_nonneg (hWpos i).le
      exact_mod_cast this
    rwa [hc] at this
  have hrb := readback ((q : ℤ) - p * ε * a 0) (p * ε * v 0) s0 τ ((1 : ℚ) / (m + 1 : ℕ)) (1 / b)
    (fun i => (v i : ℤ)) a W hWAB hsW he
  refine ⟨((((q : ℤ) - p * ε * a 0 : ℤ)) : ℚ) * s0 + ((((p * ε * v 0 : ℤ)) : ℚ) * s0
    - round ((((p * ε * v 0 : ℤ)) : ℚ) * s0)) * τ, fun i => ?_⟩
  have := hrb i
  have hval : (1 : ℚ) / (m + 1 : ℕ) - 1 / b / 2 = 1 / (m + 2) := by
    have hb2 : (b : ℚ) = ((m + 2) * (m + 1) : ℕ) / 2 := by
      rw [← h2b]; push_cast; ring
    rw [hb2]; push_cast; field_simp; ring
  rw [hval] at this
  simpa using this

end TF8
