/-
PT-019 TF-N · M6c: assembly core — Exact n from E_{n-1}, descent (large) and a grid oracle (small)
A03 Hesper · 2026-12-22 (+08) · Status: TEST.
-/
import PT019.TF8_M5c
import PT019.TF8_M6a
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Finset.Sort

open Finset

namespace TF8

def Exact (n : ℕ) : Prop :=
  ∀ S : Finset ℕ, 0 ∉ S → S.card + 1 = n → ∃ t : ℚ, ∀ x ∈ S, (1 : ℚ) / n ≤ dz (t * x)

theorem ehyp_of_exact (n : ℕ) (h : ∀ k, k ≤ n → Exact k) : Ehyp n := by
  intro S h0 hc
  obtain ⟨t, ht⟩ := h (S.card + 1) hc S h0 rfl
  refine ⟨t, fun x hx => le_trans ?_ (ht x hx)⟩
  have : (0 : ℚ) < (S.card + 1 : ℕ) := by exact_mod_cast Nat.succ_pos _
  apply one_div_le_one_div_of_le this; exact_mod_cast hc

/-- primitive reduction -/
theorem exact_of_prim (n : ℕ)
    (h : ∀ S : Finset ℕ, 0 ∉ S → S.card + 1 = n → S.gcd id = 1 →
      ∃ t : ℚ, ∀ x ∈ S, (1 : ℚ) / n ≤ dz (t * x)) : Exact n := by
  classical
  intro S h0 hc
  set g := S.gcd id with hg
  rcases S.eq_empty_or_nonempty with he | hne
  · exact ⟨0, by simp [he]⟩
  have hgpos : 0 < g := by
    obtain ⟨x, hx⟩ := hne
    have hd : g ∣ x := Finset.gcd_dvd hx
    have hx0 : 0 < x := Nat.pos_of_ne_zero (fun h' => h0 (h' ▸ hx))
    exact Nat.pos_of_ne_zero (fun h' => by rw [h', zero_dvd_iff] at hd; omega)
  have hdiv : ∀ x ∈ S, g ∣ x := fun x hx => Finset.gcd_dvd hx
  let S' := S.image (· / g)
  have hinj : Set.InjOn (· / g) (S : Set ℕ) := by
    intro x hx y hy hxy
    simp only at hxy
    rw [← Nat.div_mul_cancel (hdiv x hx), ← Nat.div_mul_cancel (hdiv y hy), hxy]
  have hc' : S'.card = S.card := Finset.card_image_of_injOn hinj
  have h0' : 0 ∉ S' := by
    simp only [S', mem_image, not_exists, not_and]
    intro x hx hx0
    have := Nat.div_mul_cancel (hdiv x hx)
    rw [hx0, Nat.zero_mul] at this
    exact h0 (this ▸ hx)
  have hg' : S'.gcd id = 1 := by
    set g' := S'.gcd id
    have hall : ∀ x ∈ S, g * g' ∣ x := by
      intro x hx
      have h1 : g' ∣ x / g := Finset.gcd_dvd (mem_image.mpr ⟨x, hx, rfl⟩)
      rw [← Nat.div_mul_cancel (hdiv x hx), Nat.mul_comm (x / g) g]
      exact Nat.mul_dvd_mul_left g h1
    have : g * g' ∣ g := Finset.dvd_gcd hall
    have h2 : g * g' ≤ g * 1 := by rw [Nat.mul_one]; exact Nat.le_of_dvd hgpos this
    have h3 : g' ≤ 1 := Nat.le_of_mul_le_mul_left h2 hgpos
    have h4 : g' ≠ 0 := by
      intro hz
      obtain ⟨x, hx⟩ := hne
      have := Finset.gcd_eq_zero_iff.mp hz (x / g) (mem_image.mpr ⟨x, hx, rfl⟩)
      exact h0' (this ▸ mem_image.mpr ⟨x, hx, rfl⟩)
    omega
  obtain ⟨t', ht'⟩ := h S' h0' (by rw [hc']; exact hc) hg'
  refine ⟨t' / g, fun x hx => ?_⟩
  have := ht' (x / g) (mem_image.mpr ⟨x, hx, rfl⟩)
  have hgq : (g : ℚ) ≠ 0 := by exact_mod_cast hgpos.ne'
  have e : t' / g * x = t' * ((x / g : ℕ) : ℚ) := by
    rw [Nat.cast_div (hdiv x hx) hgq]; field_simp
  rw [e]; exact this

/-- the core step for one `n = m + 2`: large speeds by descent, small speeds by a grid oracle. -/
theorem exact_core (m : ℕ) (hE : Ehyp (m + 1)) (B : ℕ) (hB : ((m + 2) * (m + 1) / 2) ^ m ≤ B)
    (oracle : ∀ S : Finset ℕ, 0 ∉ S → S.card = m + 1 → S.gcd id = 1 → (∀ x ∈ S, x ≤ B) →
      ∃ t : ℚ, ∀ x ∈ S, (1 : ℚ) / (m + 2 : ℕ) ≤ dz (t * x)) :
    Exact (m + 2) := by
  classical
  apply exact_of_prim
  intro S h0 hc hg
  have hcard : S.card = m + 1 := by omega
  by_cases hsmall : ∀ x ∈ S, x ≤ B
  · exact oracle S h0 hcard hg hsmall
  push_neg at hsmall
  obtain ⟨xb, hxb, hxbB⟩ := hsmall
  -- sorted enumeration
  let e := S.orderEmbOfFin hcard
  let v : Fin (m + 1) → ℕ := fun i => e i
  have hvS : ∀ i, v i ∈ S := fun i => S.orderEmbOfFin_mem hcard i
  have hSv : ∀ x ∈ S, ∃ i, v i = x := by
    intro x hx
    have : x ∈ Set.range e := by rw [Finset.range_orderEmbOfFin]; exact hx
    obtain ⟨i, hi⟩ := this; exact ⟨i, hi⟩
  have hmono : Monotone v := e.monotone
  have hpos : ∀ i, 0 < v i := fun i => Nat.pos_of_ne_zero (fun h' => h0 (h' ▸ hvS i))
  have hmin : ∀ i, v 0 ≤ v i := fun i => hmono (Fin.zero_le i)
  have hmax : ∀ i, v i ≤ v (Fin.last m) := fun i => hmono (Fin.le_last i)
  have hinjv : Function.Injective v := e.injective
  have himg : univ.image v = S := by
    ext x; simp only [mem_image, mem_univ, true_and]
    exact ⟨fun ⟨i, hi⟩ => hi ▸ hvS i, fun hx => hSv x hx⟩
  have hbez : ∃ u : Fin (m + 1) → ℤ, ∑ i, u i * (v i : ℤ) = 1 := by
    obtain ⟨u, hu⟩ := bezout_finset S
    refine ⟨fun i => u (v i), ?_⟩
    rw [hg] at hu
    rw [← himg, Finset.sum_image (fun i _ j _ h => hinjv h)] at hu
    simpa using hu
  have hbig : ((m + 2) * (m + 1) / 2) ^ m < v (Fin.last m) := by
    obtain ⟨i, rfl⟩ := hSv xb hxb
    exact lt_of_le_of_lt hB (lt_of_lt_of_le hxbB (hmax i))
  obtain ⟨t, ht⟩ := descent m hE v hinjv hpos hmin hmax hbez hbig
  refine ⟨t, fun x hx => ?_⟩
  obtain ⟨i, rfl⟩ := hSv x hx
  have := ht i
  push_cast; exact this

end TF8
