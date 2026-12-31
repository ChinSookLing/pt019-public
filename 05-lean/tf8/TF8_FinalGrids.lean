/-
PT-019 TF-N · N = 8 · final assembly (R65 A00 FINAL v2: L0 + descent + prime seed + 8p grid)
A03 Hesper · 2026-12-22 (+08) · Status: TEST (Lean-checked, uses native_decide: axiom Lean.ofReduceBool).
PROOF status is ruled by A00 only.
-/
import TF8G.P131
import TF8G.P137
import TF8G.P139
import TF8G.P149
import TF8G.P151
import TF8G.P157
import TF8G.P163
import TF8G.P167
import TF8G.P173
import TF8G.P179
import TF8G.P181
import TF8G.P191
import TF8G.P193
import TF8G.P197
import TF8G.P199
import TF8G.P211
import TF8G.P223
import TF8G.P227
import TF8G.P229
import TF8G.P233
import TF8G.P239
import TF8G.P241
import TF8G.P251
import TF8G.L3P131
import TF8G.L3P137
import TF8G.L3P139
import TF8G.L3P149
import TF8G.L3P151
import TF8G.L3P157
import TF8G.L3P163
import TF8G.L3P167
import TF8G.L3P173
import TF8G.L3P179
import TF8G.L3P181
import TF8G.L4P131
import TF8G.L4P137
import TF8G.L4P139
import TF8G.L4P149
import TF8G.L4P151
import TF8G.L4P157
import TF8G.L4P163
import TF8G.L4P167
import TF8G.L4P173
import TF8G.L4P179
import TF8G.L4P181
import TF8G.L5P131
import TF8G.L5P137
import TF8G.L5P139
import TF8G.L5P149
import TF8G.L5P151
import TF8G.L5P157
import TF8G.L5P163
import TF8G.L5P167
import TF8G.L5P173
import TF8G.L5P179
import TF8G.L5P181
import TF8G.L6P131
import TF8G.L6P137
import TF8G.L6P139
import TF8G.L6P149
import TF8G.L6P151
import TF8G.L6P157
import TF8G.L6P163
import TF8G.L6P167
import TF8G.L6P173
import TF8G.L6P179
import TF8G.L6P181
import TF8G.L7P131
import TF8G.L7P137
import TF8G.L7P139
import TF8G.L7P149
import TF8G.L7P151
import TF8G.L7P157
import TF8G.L7P163
import TF8G.L7P167
import TF8G.L7P173
import TF8G.L7P179
import TF8G.L7P181
import TF8G.L7P191
import TF8G.L7P193
import TF8G.L7P197
import TF8G.L7P199
import TF8G.L7P211
import TF8G.L7P223
import TF8G.L7P227
import TF8G.L7P229
import PT019.TF8_M6d

open Finset

namespace TF8

def P11 : Finset ℕ := {131,137,139,149,151,157,163,167,173,179,181}
def P19 : Finset ℕ := {131,137,139,149,151,157,163,167,173,179,181,191,193,197,199,211,223,227,229}

theorem P11_spec : ∀ p ∈ P11, p.Prime ∧ 131 ≤ p := by
  intro p hp; simp only [P11, mem_insert, mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> norm_num

theorem P19_spec : ∀ p ∈ P19, p.Prime ∧ 131 ≤ p := by
  intro p hp; simp only [P19, mem_insert, mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> norm_num

theorem grids8 : ∀ p ∈ TFN.TF8.seeds, gridCheck p = true := by
  intro p hp; simp only [TFN.TF8.seeds, mem_insert, mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact TF8.grid131
  · exact TF8.grid137
  · exact TF8.grid139
  · exact TF8.grid149
  · exact TF8.grid151
  · exact TF8.grid157
  · exact TF8.grid163
  · exact TF8.grid167
  · exact TF8.grid173
  · exact TF8.grid179
  · exact TF8.grid181
  · exact TF8.grid191
  · exact TF8.grid193
  · exact TF8.grid197
  · exact TF8.grid199
  · exact TF8.grid211
  · exact TF8.grid223
  · exact TF8.grid227
  · exact TF8.grid229
  · exact TF8.grid233
  · exact TF8.grid239
  · exact TF8.grid241
  · exact TF8.grid251

theorem gridsL3 : ∀ p ∈ P11, gridCheckN 3 p 1 [3] [3] = true := by
  intro p hp; simp only [P11, mem_insert, mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact TF8.gridN_3_131
  · exact TF8.gridN_3_137
  · exact TF8.gridN_3_139
  · exact TF8.gridN_3_149
  · exact TF8.gridN_3_151
  · exact TF8.gridN_3_157
  · exact TF8.gridN_3_163
  · exact TF8.gridN_3_167
  · exact TF8.gridN_3_173
  · exact TF8.gridN_3_179
  · exact TF8.gridN_3_181

theorem oracle3 : ∀ S : Finset ℕ, 0 ∉ S → S.card = 1 + 1 → S.gcd id = 1 → (∀ x ∈ S, x ≤ 3) →
    ∃ t : ℚ, ∀ x ∈ S, (1 : ℚ) / (3 : ℕ) ≤ dz (t * x) :=
  oracleN 3 3 1 rfl [3] [3] P11 P11_spec 1 3 (by norm_num) (by decide) gridsL3
  (fun p => by simp [topD]; ring) (by norm_num)
  (by intro p hp; simp only [P11, mem_insert, mem_singleton] at hp; rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide)
  (by decide) (by decide)

theorem gridsL4 : ∀ p ∈ P11, gridCheckN 4 p 2 [4] [2] = true := by
  intro p hp; simp only [P11, mem_insert, mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact TF8.gridN_4_131
  · exact TF8.gridN_4_137
  · exact TF8.gridN_4_139
  · exact TF8.gridN_4_149
  · exact TF8.gridN_4_151
  · exact TF8.gridN_4_157
  · exact TF8.gridN_4_163
  · exact TF8.gridN_4_167
  · exact TF8.gridN_4_173
  · exact TF8.gridN_4_179
  · exact TF8.gridN_4_181

theorem oracle4 : ∀ S : Finset ℕ, 0 ∉ S → S.card = 2 + 1 → S.gcd id = 1 → (∀ x ∈ S, x ≤ 36) →
    ∃ t : ℚ, ∀ x ∈ S, (1 : ℚ) / (4 : ℕ) ≤ dz (t * x) :=
  oracleN 4 4 2 rfl [4] [2] P11 P11_spec 1 36 (by norm_num) (by decide) gridsL4
  (fun p => by simp [topD]; ring) (by norm_num)
  (by intro p hp; simp only [P11, mem_insert, mem_singleton] at hp; rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide)
  (by decide) (by decide)

theorem gridsL5 : ∀ p ∈ P11, gridCheckN 5 p 3 [5] [5] = true := by
  intro p hp; simp only [P11, mem_insert, mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact TF8.gridN_5_131
  · exact TF8.gridN_5_137
  · exact TF8.gridN_5_139
  · exact TF8.gridN_5_149
  · exact TF8.gridN_5_151
  · exact TF8.gridN_5_157
  · exact TF8.gridN_5_163
  · exact TF8.gridN_5_167
  · exact TF8.gridN_5_173
  · exact TF8.gridN_5_179
  · exact TF8.gridN_5_181

theorem oracle5 : ∀ S : Finset ℕ, 0 ∉ S → S.card = 3 + 1 → S.gcd id = 1 → (∀ x ∈ S, x ≤ 1000) →
    ∃ t : ℚ, ∀ x ∈ S, (1 : ℚ) / (5 : ℕ) ≤ dz (t * x) :=
  oracleN 5 5 3 rfl [5] [5] P11 P11_spec 1 1000 (by norm_num) (by decide) gridsL5
  (fun p => by simp [topD]; ring) (by norm_num)
  (by intro p hp; simp only [P11, mem_insert, mem_singleton] at hp; rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide)
  (by decide) (by decide)

theorem gridsL6 : ∀ p ∈ P11, gridCheckN 6 p 4 [6] [2, 3] = true := by
  intro p hp; simp only [P11, mem_insert, mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact TF8.gridN_6_131
  · exact TF8.gridN_6_137
  · exact TF8.gridN_6_139
  · exact TF8.gridN_6_149
  · exact TF8.gridN_6_151
  · exact TF8.gridN_6_157
  · exact TF8.gridN_6_163
  · exact TF8.gridN_6_167
  · exact TF8.gridN_6_173
  · exact TF8.gridN_6_179
  · exact TF8.gridN_6_181

theorem oracle6 : ∀ S : Finset ℕ, 0 ∉ S → S.card = 4 + 1 → S.gcd id = 1 → (∀ x ∈ S, x ≤ 50625) →
    ∃ t : ℚ, ∀ x ∈ S, (1 : ℚ) / (6 : ℕ) ≤ dz (t * x) :=
  oracleN 6 6 4 rfl [6] [2, 3] P11 P11_spec 2 50625 (by norm_num) (by decide) gridsL6
  (fun p => by simp [topD]; ring) (by norm_num)
  (by intro p hp; simp only [P11, mem_insert, mem_singleton] at hp; rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide)
  (by decide) (by decide)

theorem gridsL7 : ∀ p ∈ P19, gridCheckN 7 p 5 [2, 7] [2, 7] = true := by
  intro p hp; simp only [P19, mem_insert, mem_singleton] at hp
  rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl
  · exact TF8.gridN_7_131
  · exact TF8.gridN_7_137
  · exact TF8.gridN_7_139
  · exact TF8.gridN_7_149
  · exact TF8.gridN_7_151
  · exact TF8.gridN_7_157
  · exact TF8.gridN_7_163
  · exact TF8.gridN_7_167
  · exact TF8.gridN_7_173
  · exact TF8.gridN_7_179
  · exact TF8.gridN_7_181
  · exact TF8.gridN_7_191
  · exact TF8.gridN_7_193
  · exact TF8.gridN_7_197
  · exact TF8.gridN_7_199
  · exact TF8.gridN_7_211
  · exact TF8.gridN_7_223
  · exact TF8.gridN_7_227
  · exact TF8.gridN_7_229

theorem oracle7 : ∀ S : Finset ℕ, 0 ∉ S → S.card = 5 + 1 → S.gcd id = 1 → (∀ x ∈ S, x ≤ 4084101) →
    ∃ t : ℚ, ∀ x ∈ S, (1 : ℚ) / (7 : ℕ) ≤ dz (t * x) :=
  oracleN 7 14 5 rfl [2, 7] [2, 7] P19 P19_spec 3 4084101 (by norm_num) (by decide) gridsL7
  (fun p => by simp [topD]; ring) (by norm_num)
  (by intro p hp; simp only [P19, mem_insert, mem_singleton] at hp; rcases hp with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> decide)
  (by decide) (by decide)

theorem oracle8 : ∀ S : Finset ℕ, 0 ∉ S → S.card = 6 + 1 → S.gcd id = 1 → (∀ x ∈ S, x ≤ 481890304) →
    ∃ t : ℚ, ∀ x ∈ S, (1 : ℚ) / (8 : ℕ) ≤ dz (t * x) := by
  classical
  intro S h0 hcard hg hle
  let e := S.orderEmbOfFin hcard
  have hvS : ∀ i, e i ∈ S := fun i => S.orderEmbOfFin_mem hcard i
  have hSv : ∀ x ∈ S, ∃ i, e i = x := by
    intro x hx
    have : x ∈ Set.range e := by rw [Finset.range_orderEmbOfFin]; exact hx
    obtain ⟨i, hi⟩ := this; exact ⟨i, hi⟩
  -- a seed prime dividing no speed
  obtain ⟨p, hpP, hpnd⟩ : ∃ p ∈ TFN.TF8.seeds, ∀ x ∈ S, ¬ p ∣ x := by
    by_contra hcon
    push_neg at hcon
    have hall : ∀ p ∈ TFN.TF8.seeds, ∃ i, p ∣ (fun i => e i) i := by
      intro p hp
      obtain ⟨x, hx, hdx⟩ := hcon p hp
      obtain ⟨i, rfl⟩ := hSv x hx
      exact ⟨i, hdx⟩
    obtain ⟨i, hi⟩ := TFN.TF8.prime_assignment (fun i => e i)
      (fun i => Nat.pos_of_ne_zero (fun h' => h0 (h' ▸ hvS i))) hall
    have := hle _ (hvS i)
    simp only [TFN.TF8.B8] at hi
    omega
  have hpr : p.Prime := TFN.TF8.seeds_prime p hpP
  -- an odd anchor
  obtain ⟨x0, hx0S, hx0odd⟩ : ∃ x0 ∈ S, x0 % 2 = 1 := by
    by_contra hcon
    push_neg at hcon
    have hall : ∀ y ∈ S, 2 ∣ y := by
      intro y hy; have := hcon y hy; omega
    have : 2 ∣ S.gcd id := Finset.dvd_gcd hall
    rw [hg] at this; omega
  let L := S.sort (· ≤ ·)
  have hLmem : ∀ x, x ∈ L ↔ x ∈ S := fun x => Finset.mem_sort _
  have hLnd : L.Nodup := Finset.sort_nodup _ _
  have hLlen : L.length = 7 := by simp [L, Finset.length_sort, hcard]
  let rest := L.erase x0
  have hrestlen : rest.length = 6 := by
    rw [List.length_erase_of_mem ((hLmem x0).mpr hx0S), hLlen]
  have hmem : ∀ y, y ∈ x0 :: rest ↔ y ∈ S := by
    intro y
    constructor
    · intro hy
      rcases List.mem_cons.mp hy with rfl | hy
      · exact hx0S
      · exact (hLmem y).mp (List.mem_of_mem_erase hy)
    · intro hy
      by_cases hyx : y = x0
      · rw [hyx]; exact List.mem_cons_self _ _
      · exact List.mem_cons_of_mem _ ((List.mem_erase_of_ne hyx).mpr ((hLmem y).mpr hy))
  let li : List ℤ := (x0 : ℤ) :: rest.map (fun y : ℕ => (y : ℤ))
  have hli : ∀ z ∈ li, ∃ y ∈ S, z = (y : ℤ) := by
    intro z hz
    rcases List.mem_cons.mp hz with rfl | hz
    · exact ⟨x0, hx0S, rfl⟩
    · obtain ⟨y, hy, rfl⟩ := List.mem_map.mp hz
      exact ⟨y, (hmem y).mp (List.mem_cons_of_mem _ hy), rfl⟩
  have hSli : ∀ y ∈ S, (y : ℤ) ∈ li := by
    intro y hy
    rcases List.mem_cons.mp ((hmem y).mpr hy) with rfl | h'
    · exact List.mem_cons_self _ _
    · exact List.mem_cons_of_mem _ (List.mem_map.mpr ⟨y, h', rfl⟩)
  have hnd : ∀ z ∈ li, ¬ (p : ℤ) ∣ z := by
    intro z hz hdz
    obtain ⟨y, hy, rfl⟩ := hli z hz
    exact hpnd y hy (Int.natCast_dvd_natCast.mp hdz)
  obtain ⟨a, ha0, haD, ha⟩ := grid8_int p hpr (grids8 p hpP) (x0 : ℤ) (rest.map (fun y : ℕ => (y : ℤ)))
    (by simpa using hrestlen) (by simpa using hx0odd) hnd
  have hD0 : 0 < 8 * p := by have := hpr.pos; omega
  haveI : NeZero (8 * p) := ⟨by omega⟩
  refine ⟨(a : ℚ) / (8 * p : ℕ), fun x hx => ?_⟩
  have h1 := ha (x : ℤ) (hSli x hx)
  rw [zmod_val_nat, fold_mul_mod] at h1
  exact dz_of_fold_bound 8 a (8 * p) x hD0 (by omega)

end TF8
