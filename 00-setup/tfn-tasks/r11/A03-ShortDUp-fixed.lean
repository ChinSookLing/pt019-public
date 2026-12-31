/-
PT-019 · R11 · A02 Opus · ShortDUp.lean：定理 A 的 DUp（Odd.md §4）
拆成两半：
  ParCert   线性代数的证书：J（投影在奇数项关系上单射）与 L ⊆ J（每条奇数项关系在 L 上的非零项为奇数个）
  D_le_cert 计数：有证书 ⇒ D ≤ Aterm(|J|, |L|)；完整证明
  DUp_of_cert  |J| = r、1 ≤ |L| ≤ r ⇒ DUp
  CertExists   具名 GAP：r ≥ 1 时存在 |J| = r 的证书（§4 的 2 进子式论证）
  DUp_rank0、ZLow_rank0、thmA_rank0：r = 0 时 DUp、ZLow 均已证出，定理 A 完整
2026-12-23 (+08) · 未编译，请 A03 编译。无 sorry、无 axiom、无 native_decide。
-/
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.FiniteDimensional.Defs
import ShortRank

namespace PT019Spec.R8Short

open Finset PT019Spec.R8GridAux

set_option maxHeartbeats 1000000

def OddRel (I : Input) (ε : Fin I.v.length → ℤ) : Prop := TRel I ε ∧ (supp ε).card % 2 = 1

structure ParCert (I : Input) (l : ℕ) where
  J : Finset (Fin I.v.length)
  L : Finset (Fin I.v.length)
  hLJ : L ⊆ J
  hl : L.card = l
  inj : ∀ ε δ, OddRel I ε → OddRel I δ → (∀ k ∈ J, ε k = δ k) → ε = δ
  par : ∀ ε, OddRel I ε → (supp ε ∩ L).card % 2 = 1

/-! ## 1 小引理 -/

theorem half_mono (m s : ℕ) (hm : 1 ≤ m) (h : m ≤ s) :
    (s : ℝ) * (1 / 2) ^ s ≤ (m : ℝ) * (1 / 2) ^ m := by
  induction s, h using Nat.le_induction with
  | base => exact le_refl _
  | succ k hk ih =>
    rw [pow_succ]
    push_cast
    have hp : (0 : ℝ) ≤ (1 / 2) ^ k := by positivity
    have hk1 : (1 : ℝ) ≤ (k : ℝ) := by exact_mod_cast le_trans hm hk
    nlinarith [mul_nonneg hp (by linarith : (0 : ℝ) ≤ (k : ℝ) - 1)]

theorem sOdd_le (j s : ℕ) (hs : s % 2 = 1) (h3 : 3 ≤ s) (hj : j ≤ s) : sOdd j ≤ s := by
  unfold sOdd
  split_ifs with h
  · omega
  · have : max 3 j ≤ s := max_le h3 hj
    have : max 3 j ≠ s := fun he => h (he ▸ hs)
    omega

theorem sOdd_ge (j : ℕ) : 3 ≤ sOdd j := by
  unfold sOdd
  split_ifs <;> omega

theorem conv (x : ℝ) (n : ℕ) : x * (1 / 2) ^ n = x / 2 ^ n := by
  rw [one_div_pow, mul_one_div]

theorem card_split {α : Type*} [DecidableEq α] (T L : Finset α) :
    (T ∩ L).card + (T \ L).card = T.card := by
  rw [add_comm]
  first
    | exact Finset.card_sdiff_add_card_inter T L
    | exact Finset.card_inter_add_card_sdiff T L ▸ (add_comm _ _)

/-! ## 2 第一步：D ≤ Σ_奇 s/2^s -/

theorem D_le_odd (I : Input) :
    Dtot I ≤ ∑ ε ∈ (Hit I (modulus I 0) Finset.univ (fun _ => 0)).filter
      (fun ε => (supp ε).card % 2 = 1), ((supp ε).card : ℝ) * (1 / 2) ^ (supp ε).card := by
  have hpt : ∀ ε ∈ Hit I (modulus I 0) Finset.univ (fun _ => 0),
      -(wt ε * ((supp ε).card : ℝ)) ≤
        if (supp ε).card % 2 = 1 then ((supp ε).card : ℝ) * (1 / 2) ^ (supp ε).card else 0 := by
    intro ε _
    rw [wt_card, show (-1 / 2 : ℝ) = -(1 / 2) by norm_num]
    by_cases ho : (supp ε).card % 2 = 1
    · rw [if_pos ho, Odd.neg_pow (Nat.odd_iff.mpr ho)]
      apply le_of_eq
      ring
    · rw [if_neg ho, Even.neg_pow (Nat.even_iff.mpr (by omega))]
      have : (0 : ℝ) ≤ (1 / 2) ^ (supp ε).card * ((supp ε).card : ℝ) := by positivity
      linarith
  unfold Dtot
  rw [← Finset.sum_neg_distrib]
  exact (Finset.sum_le_sum hpt).trans (le_of_eq (Finset.sum_filter _ _).symm)

/-! ## 3 第二步：按 supp ∩ J 分组 -/

noncomputable def phiA (a b : ℕ) : ℝ :=
  if a % 2 = 1 then (sOdd (a + b) : ℝ) * (1 / 2) ^ sOdd (a + b) else 0

theorem phiA_nonneg (a b : ℕ) : 0 ≤ phiA a b := by
  unfold phiA
  split_ifs
  · positivity
  · exact le_refl 0

theorem oddrel_of {I : Input} {ε : Fin I.v.length → ℤ}
    (h : ε ∈ (Hit I (modulus I 0) Finset.univ (fun _ => 0)).filter
      (fun ε => (supp ε).card % 2 = 1)) : OddRel I ε := by
  obtain ⟨h1, h2⟩ := Finset.mem_filter.mp h
  exact ⟨hit_rel h1, h2⟩

theorem fiber_card (I : Input) {l : ℕ} (c : ParCert I l) (T : Finset (Fin I.v.length))
    (hT : T ⊆ c.J) :
    (((Hit I (modulus I 0) Finset.univ (fun _ => 0)).filter
      (fun ε => (supp ε).card % 2 = 1)).filter (fun ε => supp ε ∩ c.J = T)).card ≤ 2 ^ T.card := by
  have hP : (Fintype.piFinset (fun k : Fin I.v.length =>
      if k ∈ T then ({-1, 1} : Finset ℤ) else {0})).card = 2 ^ T.card := by
    rw [Fintype.card_piFinset]
    have h1 : ∀ k ∈ (Finset.univ : Finset (Fin I.v.length)),
        (if k ∈ T then ({-1, 1} : Finset ℤ) else {0}).card = if k ∈ T then 2 else 1 := by
      intro k _
      split_ifs <;> first | rfl | decide | simp
    rw [Finset.prod_congr rfl h1, Finset.prod_ite_mem, Finset.univ_inter, Finset.prod_const]
  rw [← hP]
  apply Finset.card_le_card_of_injOn (fun ε => fun k => if k ∈ c.J then ε k else 0)
  · intro ε hε
    obtain ⟨hO, hS⟩ := Finset.mem_filter.mp hε
    have hrel := oddrel_of hO
    refine Fintype.mem_piFinset.mpr fun k => ?_
    show (if k ∈ c.J then ε k else 0) ∈ (if k ∈ T then ({-1, 1} : Finset ℤ) else {0})
    by_cases hk : k ∈ T
    · have hkJ : k ∈ c.J := hT hk
      have hks : k ∈ supp ε := by
        rw [← hS] at hk
        exact (Finset.mem_inter.mp hk).1
      have h0 := mem_supp.mp hks
      have h1 := hrel.1.1 k
      rw [if_pos hkJ, if_pos hk]
      simp only [Finset.mem_insert, Finset.mem_singleton]
      omega
    · rw [if_neg hk, Finset.mem_singleton]
      by_cases hkJ : k ∈ c.J
      · rw [if_pos hkJ]
        by_contra hne
        apply hk
        rw [← hS]
        exact Finset.mem_inter.mpr ⟨mem_supp.mpr hne, hkJ⟩
      · rw [if_neg hkJ]
  · intro ε hε δ hδ heq
    apply c.inj ε δ (oddrel_of (Finset.mem_filter.mp hε).1) (oddrel_of (Finset.mem_filter.mp hδ).1)
    intro k hk
    have h := congrFun heq k
    simpa [hk] using h

theorem odd_le_cube (I : Input) {l : ℕ} (c : ParCert I l) :
    ∑ ε ∈ (Hit I (modulus I 0) Finset.univ (fun _ => 0)).filter
      (fun ε => (supp ε).card % 2 = 1), ((supp ε).card : ℝ) * (1 / 2) ^ (supp ε).card ≤
    ∑ T ∈ c.J.powerset, (2 : ℝ) ^ T.card * phiA (T ∩ c.L).card (T \ c.L).card := by
  have hmap : ∀ ε ∈ (Hit I (modulus I 0) Finset.univ (fun _ => 0)).filter
      (fun ε => (supp ε).card % 2 = 1), supp ε ∩ c.J ∈ c.J.powerset :=
    fun ε _ => Finset.mem_powerset.mpr Finset.inter_subset_right
  rw [← Finset.sum_fiberwise_of_maps_to hmap]
  refine Finset.sum_le_sum fun T hT => ?_
  have hTJ : T ⊆ c.J := Finset.mem_powerset.mp hT
  have hterm : ∀ ε ∈ ((Hit I (modulus I 0) Finset.univ (fun _ => 0)).filter
      (fun ε => (supp ε).card % 2 = 1)).filter (fun ε => supp ε ∩ c.J = T),
      ((supp ε).card : ℝ) * (1 / 2) ^ (supp ε).card ≤ phiA (T ∩ c.L).card (T \ c.L).card := by
    intro ε hε
    obtain ⟨hO, hS⟩ := Finset.mem_filter.mp hε
    have hrel := oddrel_of hO
    have hodd := hrel.2
    have hpar := c.par ε hrel
    have hTL : T ∩ c.L = supp ε ∩ c.L := by
      rw [← hS, Finset.inter_assoc, Finset.inter_eq_right.mpr c.hLJ]
    have hsum := card_split T c.L
    have hTs : T.card ≤ (supp ε).card := by
      rw [← hS]
      exact Finset.card_le_card Finset.inter_subset_left
    have hne1 := supp_ne_one hrel.1
    have h3 : 3 ≤ (supp ε).card := by omega
    unfold phiA
    rw [if_pos (by rw [hTL]; exact hpar), hsum]
    exact half_mono _ _ (by have := sOdd_ge T.card; omega) (sOdd_le _ _ hodd h3 hTs)
  have hc := fiber_card I c T hTJ
  have hc' : ((((Hit I (modulus I 0) Finset.univ (fun _ => 0)).filter
      (fun ε => (supp ε).card % 2 = 1)).filter (fun ε => supp ε ∩ c.J = T)).card : ℝ) ≤
      (2 : ℝ) ^ T.card := by exact_mod_cast hc
  calc _ ≤ ∑ ε ∈ ((Hit I (modulus I 0) Finset.univ (fun _ => 0)).filter
          (fun ε => (supp ε).card % 2 = 1)).filter (fun ε => supp ε ∩ c.J = T),
          phiA (T ∩ c.L).card (T \ c.L).card := Finset.sum_le_sum hterm
    _ = (((((Hit I (modulus I 0) Finset.univ (fun _ => 0)).filter
          (fun ε => (supp ε).card % 2 = 1)).filter (fun ε => supp ε ∩ c.J = T)).card : ℕ) : ℝ) *
          phiA (T ∩ c.L).card (T \ c.L).card := by
        rw [Finset.sum_const, nsmul_eq_mul]
    _ ≤ (2 : ℝ) ^ T.card * phiA (T ∩ c.L).card (T \ c.L).card :=
        mul_le_mul_of_nonneg_right hc' (phiA_nonneg _ _)

/-! ## 4 第三步：子集按 (|T∩L|, |T\L|) 计数 -/

theorem split_powerset {α : Type*} [DecidableEq α] (J L : Finset α) (hLJ : L ⊆ J)
    (G : Finset α → Finset α → ℝ) :
    ∑ T ∈ J.powerset, G (T ∩ L) (T \ L) = ∑ A ∈ L.powerset, ∑ B ∈ (J \ L).powerset, G A B := by
  rw [← Finset.sum_product']
  refine Finset.sum_nbij' (fun T => (T ∩ L, T \ L)) (fun p => p.1 ∪ p.2) ?_ ?_ ?_ ?_ ?_
  · intro T hT
    have hTJ := Finset.mem_powerset.mp hT
    rw [Finset.mem_product, Finset.mem_powerset, Finset.mem_powerset]
    exact ⟨Finset.inter_subset_right, Finset.sdiff_subset_sdiff hTJ (Finset.Subset.refl L)⟩
  · intro p hp
    rw [Finset.mem_product, Finset.mem_powerset, Finset.mem_powerset] at hp
    rw [Finset.mem_powerset]
    exact Finset.union_subset (hp.1.trans hLJ) (hp.2.trans Finset.sdiff_subset)
  · intro T _
    ext k
    simp only [Finset.mem_union, Finset.mem_inter, Finset.mem_sdiff]
    tauto
  · intro p hp
    rw [Finset.mem_product, Finset.mem_powerset, Finset.mem_powerset] at hp
    have hA : ∀ k, k ∈ p.1 → k ∈ L := fun k hk => hp.1 hk
    have hB : ∀ k, k ∈ p.2 → k ∉ L := fun k hk => (Finset.mem_sdiff.mp (hp.2 hk)).2
    refine Prod.ext ?_ ?_
    · show (p.1 ∪ p.2) ∩ L = p.1
      ext k
      simp only [Finset.mem_union, Finset.mem_inter]
      have := hA k
      have := hB k
      tauto
    · show (p.1 ∪ p.2) \ L = p.2
      ext k
      simp only [Finset.mem_union, Finset.mem_sdiff]
      have := hA k
      have := hB k
      tauto
  · intro T _
    rfl

theorem cube_sum {α : Type*} [DecidableEq α] (J L : Finset α) (hLJ : L ⊆ J) :
    ∑ T ∈ J.powerset, (2 : ℝ) ^ T.card * phiA (T ∩ L).card (T \ L).card =
      ∑ a ∈ range (L.card + 1), ∑ b ∈ range ((J \ L).card + 1),
        (L.card.choose a : ℝ) * ((J \ L).card.choose b : ℝ) * ((2 : ℝ) ^ (a + b) * phiA a b) := by
  have h1 : ∀ T ∈ J.powerset, (2 : ℝ) ^ T.card * phiA (T ∩ L).card (T \ L).card =
      (2 : ℝ) ^ ((T ∩ L).card + (T \ L).card) * phiA (T ∩ L).card (T \ L).card := by
    intro T _
    rw [card_split]
  rw [Finset.sum_congr rfl h1,
    split_powerset J L hLJ (fun A B => (2 : ℝ) ^ (A.card + B.card) * phiA A.card B.card)]
  have h2 : ∀ A ∈ L.powerset, ∑ B ∈ (J \ L).powerset,
      (2 : ℝ) ^ (A.card + B.card) * phiA A.card B.card =
      ∑ b ∈ range ((J \ L).card + 1),
        ((J \ L).card.choose b : ℝ) * ((2 : ℝ) ^ (A.card + b) * phiA A.card b) := by
    intro A _
    have e : ∑ B ∈ (J \ L).powerset, (fun b => (2 : ℝ) ^ (A.card + b) * phiA A.card b) B.card =
        ∑ b ∈ range ((J \ L).card + 1),
          ((J \ L).card.choose b) • (fun b => (2 : ℝ) ^ (A.card + b) * phiA A.card b) b := by
      exact Finset.sum_powerset_apply_card (fun b => (2 : ℝ) ^ (A.card + b) * phiA A.card b) (x := J \ L)
    simp only [nsmul_eq_mul] at e
    exact e
  rw [Finset.sum_congr rfl h2]
  have h3 : ∑ A ∈ L.powerset, (fun a => ∑ b ∈ range ((J \ L).card + 1),
        ((J \ L).card.choose b : ℝ) * ((2 : ℝ) ^ (a + b) * phiA a b)) A.card =
      ∑ a ∈ range (L.card + 1), (L.card.choose a) • (fun a => ∑ b ∈ range ((J \ L).card + 1),
        ((J \ L).card.choose b : ℝ) * ((2 : ℝ) ^ (a + b) * phiA a b)) a := by
    exact Finset.sum_powerset_apply_card (fun a => ∑ b ∈ range ((J \ L).card + 1),
        ((J \ L).card.choose b : ℝ) * ((2 : ℝ) ^ (a + b) * phiA a b)) (x := L)
  simp only [nsmul_eq_mul] at h3
  rw [h3]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  ring

theorem cube_Aterm (r l : ℕ) :
    ∑ a ∈ range (l + 1), ∑ b ∈ range (r - l + 1),
      (l.choose a : ℝ) * ((r - l).choose b : ℝ) * ((2 : ℝ) ^ (a + b) * phiA a b) =
    ((Aterm r l : ℚ) : ℝ) := by
  unfold Aterm
  rw [Rat.cast_sum]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Rat.cast_sum]
  refine Finset.sum_congr rfl fun b _ => ?_
  unfold phiA
  by_cases ha : a % 2 = 1
  · rw [if_pos ha, if_pos ha, conv]
    push_cast
    ring
  · rw [if_neg ha, if_neg ha]
    push_cast
    ring

/-! ## 5 结论 -/

theorem D_le_cert (I : Input) {l : ℕ} (c : ParCert I l) :
    Dtot I ≤ ((Aterm c.J.card l : ℚ) : ℝ) := by
  have h1 := D_le_odd I
  have h2 := odd_le_cube I c
  have h3 := cube_sum c.J c.L c.hLJ
  rw [Finset.card_sdiff c.hLJ, c.hl] at h3
  rw [h3, cube_Aterm] at h2
  exact h1.trans h2

theorem Aterm_le_Aodd (r l : ℕ) (h1 : 1 ≤ l) (h2 : l ≤ r) : Aterm r l ≤ Aodd r := by
  unfold Aodd
  have key : ∀ (L : List ℕ) (m : ℚ), (l - 1) ∈ L →
      Aterm r l ≤ L.foldl (fun m x => max m (Aterm r (x + 1))) m := by
    intro L
    induction L with
    | nil => intro m h; simp at h
    | cons x xs ih =>
      intro m h
      rw [List.foldl_cons]
      rcases List.mem_cons.mp h with h | h
      · have hx : x + 1 = l := by omega
        rw [← hx]
        exact le_trans (le_max_right m (Aterm r (x + 1)))
          (foldl_max_ge (fun y => Aterm r (y + 1)) xs _)
      · exact ih _ h
  exact key _ 0 (List.mem_range.mpr (by omega))

theorem DUp_of_cert (I : Input) {l : ℕ} (c : ParCert I l) (hr : c.J.card = oddRank I)
    (h1 : 1 ≤ l) (h2 : l ≤ oddRank I) : DUp I := by
  unfold DUp
  have h := D_le_cert I c
  rw [hr] at h
  exact h.trans (by exact_mod_cast Aterm_le_Aodd _ _ h1 h2)

/-- 具名 GAP：Odd.md §4 的投影与奇偶线性式。 -/
def CertExists (I : Input) : Prop :=
  1 ≤ oddRank I → ∃ l, ∃ c : ParCert I l, c.J.card = oddRank I ∧ 1 ≤ l ∧ l ≤ oddRank I

/-! ## 6 r = 0：定理 A 完整 -/

theorem no_odd_of_rank0 (I : Input) (h0 : oddRank I = 0) (ε : Fin I.v.length → ℤ)
    (h : OddRel I ε) : False := by
  have hbot : oddSpan I = ⊥ := Submodule.finrank_eq_zero.mp h0
  have hmem : (fun k => (ε k : ℚ)) ∈ oddSpan I :=
    Submodule.subset_span ⟨ε, h.1, h.2, rfl⟩
  rw [hbot, Submodule.mem_bot] at hmem
  have hz : ∀ k, ε k = 0 := fun k => by
    have h := congrFun hmem k
    simpa using h
  have hs : supp ε = ∅ := by
    ext k
    simp [mem_supp, hz k]
  have := h.2
  rw [hs, Finset.card_empty] at this
  omega

theorem DUp_rank0 (I : Input) (h0 : oddRank I = 0) : DUp I := by
  unfold DUp
  have h := D_le_odd I
  have he : (Hit I (modulus I 0) Finset.univ (fun _ => 0)).filter
      (fun ε => (supp ε).card % 2 = 1) = ∅ := by
    ext ε
    simp only [Finset.not_mem_empty, iff_false]
    intro hε
    exact no_odd_of_rank0 I h0 ε (oddrel_of hε)
  rw [he, Finset.sum_empty] at h
  rw [h0]
  have : Aodd 0 = 0 := by unfold Aodd; rfl
  rw [this, Rat.cast_zero]
  exact h

theorem ZLow_rank0 (I : Input) (h0 : oddRank I = 0) : ZLow I := by
  unfold ZLow Ztot
  rw [h0]
  have hev : ∀ ε ∈ Hit I (modulus I 0) Finset.univ (fun _ => 0), 0 ≤ wt ε := by
    intro ε hε
    apply wt_even
    intro ho
    exact no_odd_of_rank0 I h0 ε ⟨hit_rel hε, ho⟩
  have h1 := Finset.single_le_sum (f := fun ε : Fin I.v.length → ℤ => wt ε) hev (zero_hit I)
  have h2 : wt (fun _ : Fin I.v.length => (0 : ℤ)) = 1 := by simp [wt, wc]
  beta_reduce at h1
  rw [h2] at h1
  have e : (((0 : ℕ) : ℝ) + 2) / 2 ^ (0 + 1) = 1 := by norm_num
  rw [e]
  exact h1

/-- 定理 A 在 r = 0：N² ≥ 20(N−1) ⇒ Accept（即 N ≥ 19）。 -/
theorem thmA_rank0 (I : Input) (h0 : oddRank I = 0)
    (hA : 20 * (I.v.length : ℝ) ≤ (I.N : ℝ) ^ 2) : ∃ a D' : ℕ, Accept I a D' := by
  apply thmA_of I (ZLow_rank0 I h0) (DUp_rank0 I h0)
  rw [h0]
  have : Aodd 0 = 0 := by unfold Aodd; rfl
  rw [this, Rat.cast_zero, mul_zero, add_zero]
  exact hA

/-- 定理 A：ZLow 与证书 ⇒ 条件 (A) 下 Accept。 -/
theorem thmA_cert (I : Input) (hZ : ZLow I) {l : ℕ} (c : ParCert I l) (hr : c.J.card = oddRank I)
    (h1 : 1 ≤ l) (h2 : l ≤ oddRank I)
    (hA : 20 * ((I.v.length : ℝ) +
        2 ^ (oddRank I + 1) / ((oddRank I : ℝ) + 2) * ((Aodd (oddRank I) : ℚ) : ℝ)) ≤
      (I.N : ℝ) ^ 2) : ∃ a D' : ℕ, Accept I a D' :=
  thmA_of I hZ (DUp_of_cert I c hr h1 h2) hA

#print axioms D_le_cert
#print axioms DUp_of_cert
#print axioms DUp_rank0
#print axioms thmA_rank0
#print axioms thmA_cert

end PT019Spec.R8Short
