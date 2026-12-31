/-
PT-019 TF-N · M6d: grid oracles (small speeds) for N = 3..7 (L0 grids) and N = 8 (8p grid)
A03 Hesper · 2026-12-22 (+08) · Status: TEST.
-/
import PT019.TF8_M6c
import PT019.TF8_M6b
import PT019.TF8_M3
import PT019.TF8_M4

open Finset

namespace TF8

theorem dz_of_fold_bound (N a D x : ℕ) (hD : 0 < D) (h : D ≤ N * fold (a * x) D) :
    (1 : ℚ) / N ≤ dz ((a : ℚ) / D * x) := by
  rw [dz_frac a x D hD]
  have hDq : (0 : ℚ) < D := by exact_mod_cast hD
  have hN : 0 < N := by
    rcases Nat.eq_zero_or_pos N with h0 | h0
    · rw [h0, Nat.zero_mul] at h; omega
    · exact h0
  have hNq : (0 : ℚ) < N := by exact_mod_cast hN
  rw [div_le_div_iff₀ hNq hDq, one_mul]
  have : (D : ℚ) ≤ N * fold (a * x) D := by exact_mod_cast h
  linarith

theorem zmod_val_nat (D x : ℕ) [NeZero D] : (((x : ℤ) : ZMod D)).val = x % D := by
  rw [Int.cast_natCast, ZMod.val_natCast]

theorem oracleN (N K r : ℕ) (hr : r + 2 = N) (ks qs : List ℕ) (P : Finset ℕ)
    (hP : ∀ p ∈ P, p.Prime ∧ 131 ≤ p) (c B : ℕ) (hB : B < 131 ^ (c + 1)) (hPcard : (r + 1) * c < P.card)
    (hgrid : ∀ p ∈ P, gridCheckN N p r ks qs = true) (hD : ∀ p, topD ks p = p * K) (hK : 0 < K)
    (hcop : ∀ p ∈ P, Nat.Coprime p K) (hqK : ∀ q ∈ qs, q ∣ K) (hq1 : ∀ q ∈ qs, 1 < q) :
    ∀ S : Finset ℕ, 0 ∉ S → S.card = r + 1 → S.gcd id = 1 → (∀ x ∈ S, x ≤ B) →
      ∃ t : ℚ, ∀ x ∈ S, (1 : ℚ) / (N : ℕ) ≤ dz (t * x) := by
  classical
  intro S h0 hcard hg hle
  let e := S.orderEmbOfFin hcard
  have hvS : ∀ i, e i ∈ S := fun i => S.orderEmbOfFin_mem hcard i
  have hSv : ∀ x ∈ S, ∃ i, e i = x := by
    intro x hx
    have : x ∈ Set.range e := by rw [Finset.range_orderEmbOfFin]; exact hx
    obtain ⟨i, hi⟩ := this; exact ⟨i, hi⟩
  obtain ⟨p, hpP, hpnd⟩ := prime_avoid P hP (r + 1) c B hB hPcard (fun i => e i)
    (fun i => Nat.pos_of_ne_zero (fun h' => h0 (h' ▸ hvS i))) (fun i => hle _ (hvS i))
  have hpS : ∀ x ∈ S, ¬ p ∣ x := by
    intro x hx; obtain ⟨i, rfl⟩ := hSv x hx; exact hpnd i
  set L := S.sort (· ≤ ·) with hLdef
  have hLmem : ∀ x, x ∈ L ↔ x ∈ S := fun x => Finset.mem_sort _
  have hLlen : L.length = r + 1 := by rw [hLdef, Finset.length_sort]; exact hcard
  obtain ⟨x0, rest, hL⟩ : ∃ x0 rest, L = x0 :: rest := by
    cases h : L with
    | nil => rw [h] at hLlen; simp at hLlen
    | cons x0 rest => exact ⟨x0, rest, rfl⟩
  have hrest : rest.length = r := by rw [hL] at hLlen; simpa using hLlen
  let li : List ℤ := (x0 : ℤ) :: rest.map (fun y : ℕ => (y : ℤ))
  have hli : ∀ z ∈ li, ∃ y ∈ S, z = (y : ℤ) := by
    intro z hz
    rcases List.mem_cons.mp hz with rfl | hz
    · exact ⟨x0, (hLmem x0).mp (by rw [hL]; exact List.mem_cons_self _ _), rfl⟩
    · obtain ⟨y, hy, rfl⟩ := List.mem_map.mp hz
      exact ⟨y, (hLmem y).mp (by rw [hL]; exact List.mem_cons_of_mem _ hy), rfl⟩
  have hSli : ∀ y ∈ S, (y : ℤ) ∈ li := by
    intro y hy
    have : y ∈ x0 :: rest := hL ▸ (hLmem y).mpr hy
    rcases List.mem_cons.mp this with rfl | h'
    · exact List.mem_cons_self _ _
    · exact List.mem_cons_of_mem _ (List.mem_map.mpr ⟨y, h', rfl⟩)
  have hnd : ∀ z ∈ li, ¬ (p : ℤ) ∣ z := by
    intro z hz hdz
    obtain ⟨y, hy, rfl⟩ := hli z hz
    exact hpS y hy (Int.natCast_dvd_natCast.mp hdz)
  have hprim : ∀ q ∈ qs, ∃ z ∈ li, ¬ (q : ℤ) ∣ z := by
    intro q hq
    by_contra hcon
    push_neg at hcon
    have hall : ∀ y ∈ S, q ∣ y := fun y hy => Int.natCast_dvd_natCast.mp (hcon _ (hSli y hy))
    have : q ∣ S.gcd id := Finset.dvd_gcd hall
    rw [hg] at this
    have := Nat.le_of_dvd Nat.one_pos this
    have := hq1 q hq; omega
  have hpr := (hP p hpP).1
  obtain ⟨a, ha0, haD, ha⟩ := gridN_int N p r K ks qs hpr (hgrid p hpP) (hD p) hK (hcop p hpP) hqK
    (x0 : ℤ) (rest.map (fun y : ℕ => (y : ℤ))) (by simpa using hrest) hnd hprim
  have hD0 : 0 < p * K := Nat.mul_pos hpr.pos hK
  haveI : NeZero (p * K) := ⟨by omega⟩
  refine ⟨(a : ℚ) / (p * K : ℕ), fun x hx => ?_⟩
  have h1 := ha (x : ℤ) (hSli x hx)
  rw [zmod_val_nat, fold_mul_mod] at h1
  exact dz_of_fold_bound N a (p * K) x hD0 h1

end TF8
