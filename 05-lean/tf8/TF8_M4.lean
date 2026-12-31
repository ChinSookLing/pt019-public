/-
PT-019 TF-N · N = 8 · M4 prime assignment (R65 A00 FINAL v2 §1.1 "素數及半周", first half)
A03 Hesper · 2026-12-22 (+08) · Status: TEST (formal check; PROOF ruled by A00 only).
Uses `native_decide` once (fact `no_two_disjoint4`), i.e. trusts the Lean compiler (axiom Lean.ofReduceBool).
-/
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Nat.Squarefree
import Mathlib.Tactic.NormNum.Prime

open Finset

namespace TFN.TF8

def seeds : Finset ℕ :=
  {131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229,233,239,241,251}

def B8 : ℕ := 481890304

lemma seeds_card : seeds.card = 23 := by decide

lemma seeds_prime : ∀ p ∈ seeds, p.Prime := by
  intro p hp
  simp only [seeds, mem_insert, mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;>
    norm_num

lemma seeds_ge : ∀ p ∈ seeds, 131 ≤ p := by
  intro p hp
  simp only [seeds, mem_insert, mem_singleton] at hp
  omega

/-- A subset of seeds with product ≤ B8 has at most four elements. -/
lemma card_le_four (T : Finset ℕ) (hT : T ⊆ seeds) (hP : ∏ p ∈ T, p ≤ B8) : T.card ≤ 4 := by
  by_contra h
  push_neg at h
  have h1 : 131 ^ T.card ≤ ∏ p ∈ T, p := by
    rw [← Finset.prod_const]
    exact Finset.prod_le_prod' (fun p hp => seeds_ge p (hT hp))
  have h2 : 131 ^ 5 ≤ 131 ^ T.card := Nat.pow_le_pow_right (by norm_num) h
  have : (131:ℕ) ^ 5 > B8 := by norm_num [B8]
  omega

/-- Finite fact: no two disjoint 4-subsets of seeds both have product ≤ B8. -/
theorem no_two_disjoint4 :
    ∀ A ∈ seeds.powersetCard 4, ∀ B ∈ seeds.powersetCard 4,
      ∏ p ∈ A, p ≤ B8 → ∏ p ∈ B, p ≤ B8 → ¬ Disjoint A B := by
  native_decide

/-- §1.1 prime assignment: if every seed prime divides one of seven positive speeds,
    some speed exceeds B8. -/
theorem prime_assignment (x : Fin 7 → ℕ) (hpos : ∀ i, 0 < x i)
    (hall : ∀ p ∈ seeds, ∃ i, p ∣ x i) : ∃ i, B8 < x i := by
  classical
  by_contra hcon
  push_neg at hcon
  choose! f hf using hall
  -- fibres
  let F : Fin 7 → Finset ℕ := fun i => seeds.filter (fun p => f p = i)
  have hFsub : ∀ i, F i ⊆ seeds := fun i => filter_subset _ _
  have hFdvd : ∀ i, ∏ p ∈ F i, p ∣ x i := by
    intro i
    apply Finset.prod_primes_dvd
    · intro p hp; exact (seeds_prime p (hFsub i hp)).prime
    · intro p hp
      have hp' := (mem_filter.mp hp)
      have := hf p hp'.1
      rw [hp'.2] at this; exact this
  have hFle : ∀ i, ∏ p ∈ F i, p ≤ B8 :=
    fun i => (Nat.le_of_dvd (hpos i) (hFdvd i)).trans (hcon i)
  have hF4 : ∀ i, (F i).card ≤ 4 := fun i => card_le_four _ (hFsub i) (hFle i)
  have hdisj : ∀ i j, i ≠ j → Disjoint (F i) (F j) := by
    intro i j hij
    rw [Finset.disjoint_left]
    intro p hpi hpj
    exact hij ((mem_filter.mp hpi).2.symm.trans (mem_filter.mp hpj).2)
  -- total count
  have hsum : ∑ i, (F i).card = 23 := by
    rw [← seeds_card]
    have := Finset.card_eq_sum_card_fiberwise (f := f) (s := seeds) (t := (univ : Finset (Fin 7)))
      (fun p _ => mem_univ _)
    rw [this]
  -- at most one fibre of size four
  have hone : ∀ i j, i ≠ j → (F i).card = 4 → (F j).card = 4 → False := by
    intro i j hij hi hj
    exact no_two_disjoint4 (F i) (mem_powersetCard.mpr ⟨hFsub i, hi⟩)
      (F j) (mem_powersetCard.mpr ⟨hFsub j, hj⟩) (hFle i) (hFle j) (hdisj i j hij)
  -- 23 ≤ 4 + 6*3 contradiction
  have key : ∑ i, (F i).card ≤ 22 := by
    by_cases h : ∃ i, (F i).card = 4
    · obtain ⟨i, hi⟩ := h
      have hrest : ∀ j, j ≠ i → (F j).card ≤ 3 := by
        intro j hj
        have := hF4 j
        rcases Nat.lt_or_ge (F j).card 4 with h' | h'
        · omega
        · exact absurd (hone i j (Ne.symm hj) hi (by omega)) id
      rw [← Finset.add_sum_erase _ _ (mem_univ i)]
      have : ∑ j ∈ univ.erase i, (F j).card ≤ ∑ j ∈ univ.erase i, 3 :=
        Finset.sum_le_sum (fun j hj => hrest j (ne_of_mem_erase hj))
      simp only [sum_const, card_erase_of_mem (mem_univ i), card_univ, Fintype.card_fin,
        smul_eq_mul] at this
      omega
    · push_neg at h
      have : ∑ i, (F i).card ≤ ∑ _i : Fin 7, 3 :=
        Finset.sum_le_sum (fun i _ => by have := hF4 i; have := h i; omega)
      simp at this
      omega
  omega

end TFN.TF8
