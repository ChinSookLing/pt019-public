/-
PT-019 · R8 · A02 Opus · ShortCoef.lean（补 GAP-1：格点上的系数层 CoefLayer）
路线（Short.md §3、Critical.md §2 的格点版）：
  expand     ∏_{k∈s}(1 − cos θ_k)·e(Σ m_k θ_k) = Σ_{ε∈Pat s} wt(ε)·e(Σ (ε_k+m_k) θ_k)
  orth       Σ_{j<Q} e(2πFj/Q) = Q·[Q ∣ F]
  grid_sum   Σ_j ∏(1 − cos θ_k)·cos(Σ m_k θ_k) = Q·Σ_{ε∈Hit} wt(ε)
  hit_*      由 A00 的 GridAux（noAlias / ternaryZero / sameSupport / shortCollision）做 H 的组合计数
  coefLayer / coefLayerT   结论（T 版把三元支撑收紧为至多一个）
参数 B：NoUnit I B，I.v.length ≤ B。Short 取 B = N，Critical 取 B = N−1，同一证明。
2026-12-23 (+08) · 未编译，请 A03 编译。无 sorry、无 axiom、无 native_decide。
-/
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.GeomSum
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.LinearCombination
import TFN_Spec_v02
import GridAux
import ShortTrig
import ShortAvg

namespace PT019Spec.R8Short

open Finset PT019Spec.R8GridAux

/-! ## 1 单位根与正交 -/

theorem e_zero : e 0 = 1 := by simp [e]

theorem e_add (a b : ℝ) : e (a + b) = e a * e b := by
  unfold e
  rw [← Complex.exp_add]
  congr 1
  push_cast
  ring

theorem e_sum {ι : Type*} (s : Finset ι) (f : ι → ℝ) :
    ∏ k ∈ s, e (f k) = e (∑ k ∈ s, f k) := by
  classical
  refine Finset.induction_on s ?_ ?_
  · rw [Finset.prod_empty, Finset.sum_empty, e_zero]
  · intro a t ha ih
    rw [Finset.prod_insert ha, Finset.sum_insert ha, ih, e_add]

theorem e_two_pi (k : ℤ) : e (2 * Real.pi * (k : ℝ)) = 1 := by
  unfold e
  exact Complex.exp_eq_one_iff.mpr ⟨k, by push_cast; ring⟩

theorem orth (Q : ℕ) (hQ : 0 < Q) (F : ℤ) :
    ∑ j ∈ range Q, e (2 * Real.pi * ((F : ℝ) * (j : ℝ)) / (Q : ℝ)) =
      (((if (Q : ℤ) ∣ F then (Q : ℝ) else 0) : ℝ) : ℂ) := by
  have hq : (Q : ℝ) ≠ 0 := by exact_mod_cast hQ.ne'
  have hp : (2 * Real.pi) ≠ 0 := mul_ne_zero two_ne_zero Real.pi_ne_zero
  have hz : ∀ j ∈ range Q, e (2 * Real.pi * ((F : ℝ) * (j : ℝ)) / (Q : ℝ)) =
      e (2 * Real.pi * (F : ℝ) / (Q : ℝ)) ^ j := by
    intro j _
    rw [e_pow]
    exact congrArg e (by ring)
  rw [Finset.sum_congr rfl hz]
  by_cases hd : (Q : ℤ) ∣ F
  · rw [if_pos hd]
    obtain ⟨k, hk⟩ := hd
    have h2 : 2 * Real.pi * (F : ℝ) / (Q : ℝ) = 2 * Real.pi * (k : ℝ) := by
      rw [div_eq_iff hq, hk]
      push_cast
      ring
    rw [h2, e_two_pi]
    simp
  · rw [if_neg hd]
    have hzQ : e (2 * Real.pi * (F : ℝ) / (Q : ℝ)) ^ Q = 1 := by
      have h3 : (Q : ℝ) * (2 * Real.pi * (F : ℝ) / (Q : ℝ)) = 2 * Real.pi * (F : ℝ) := by
        rw [mul_comm]
        exact div_mul_cancel₀ _ hq
      rw [e_pow, h3, e_two_pi]
    have hz1 : e (2 * Real.pi * (F : ℝ) / (Q : ℝ)) ≠ 1 := by
      intro h
      have hc := congrArg Complex.re h
      rw [e_re, Complex.one_re] at hc
      obtain ⟨n, hn⟩ := (Real.cos_eq_one_iff _).mp hc
      rw [eq_div_iff hq] at hn
      have h3 : (2 * Real.pi) * ((F : ℝ) - (Q : ℝ) * (n : ℝ)) = 0 := by
        linear_combination (-1 : ℝ) * hn
      have h4 := (mul_eq_zero.mp h3).resolve_left hp
      have h5 : (F : ℝ) = (((Q : ℤ) * n : ℤ) : ℝ) := by
        push_cast
        linarith
      exact hd ⟨n, by exact_mod_cast h5⟩
    have g := geom_sum_mul (e (2 * Real.pi * (F : ℝ) / (Q : ℝ))) Q
    rw [hzQ, sub_self] at g
    exact ((mul_eq_zero.mp g).resolve_right (sub_ne_zero.mpr hz1)).trans Complex.ofReal_zero.symm

/-! ## 2 乘积展开 -/

def tern : Finset ℤ := {-1, 0, 1}

noncomputable def wc (c : ℤ) : ℝ := if c = 0 then 1 else -1 / 2

theorem tern_sum (θ : ℝ) :
    ∑ c ∈ tern, (wc c : ℂ) * e ((c : ℝ) * θ) = ((1 - Real.cos θ : ℝ) : ℂ) := by
  have a : wc (-1) = -1 / 2 := by unfold wc; exact if_neg (by decide)
  have b : wc 0 = 1 := by unfold wc; exact if_pos rfl
  have c : wc 1 = -1 / 2 := by unfold wc; exact if_neg (by decide)
  have t1 : (((-1 : ℤ) : ℝ)) * θ = -θ := by push_cast; ring
  have t2 : (((0 : ℤ) : ℝ)) * θ = 0 := by push_cast; ring
  have t3 : (((1 : ℤ) : ℝ)) * θ = θ := by push_cast; ring
  unfold tern
  rw [Finset.sum_insert (by decide : (-1 : ℤ) ∉ ({0, 1} : Finset ℤ)),
    Finset.sum_insert (by decide : (0 : ℤ) ∉ ({1} : Finset ℤ)), Finset.sum_singleton,
    a, b, c, t1, t2, t3]
  apply Complex.ext
  · simp only [Complex.add_re, Complex.re_ofReal_mul, e_re, Complex.ofReal_re, Real.cos_neg,
      Real.cos_zero]
    ring
  · simp only [Complex.add_im, Complex.im_ofReal_mul, e_im, Complex.ofReal_im, Real.sin_neg,
      Real.sin_zero]
    ring

/-- 支撑在 s 内的三值向量。 -/
def Pat {n : ℕ} (s : Finset (Fin n)) : Finset (Fin n → ℤ) :=
  Fintype.piFinset (fun k => if k ∈ s then tern else ({0} : Finset ℤ))

noncomputable def wt {n : ℕ} (ε : Fin n → ℤ) : ℝ := ∏ k, wc (ε k)

theorem expand {n : ℕ} (s : Finset (Fin n)) (θ : Fin n → ℝ) (m : Fin n → ℤ) :
    ((∏ k ∈ s, (1 - Real.cos (θ k)) : ℝ) : ℂ) * e (∑ k, (m k : ℝ) * θ k) =
      ∑ ε ∈ Pat s, (wt ε : ℂ) * e (∑ k, ((ε k + m k : ℤ) : ℝ) * θ k) := by
  have hf : ∀ k : Fin n,
      ∑ c ∈ (if k ∈ s then tern else ({0} : Finset ℤ)), (wc c : ℂ) * e ((c : ℝ) * θ k) =
        (((if k ∈ s then 1 - Real.cos (θ k) else 1) : ℝ) : ℂ) := by
    intro k
    by_cases hk : k ∈ s
    · rw [if_pos hk, if_pos hk]
      exact tern_sum (θ k)
    · rw [if_neg hk, if_neg hk, Finset.sum_singleton]
      simp [wc, e_zero]
  have hp : (∏ k ∈ s, (1 - Real.cos (θ k)) : ℝ) =
      ∏ k, (if k ∈ s then 1 - Real.cos (θ k) else 1) := by
    first
      | rw [Finset.prod_ite_mem, Finset.univ_inter]
      | simp [Finset.prod_ite_mem]
  have h1 : ((∏ k ∈ s, (1 - Real.cos (θ k)) : ℝ) : ℂ) =
      ∏ k, ∑ c ∈ (if k ∈ s then tern else ({0} : Finset ℤ)), (wc c : ℂ) * e ((c : ℝ) * θ k) := by
    rw [hp, Complex.ofReal_prod]
    exact Finset.prod_congr rfl (fun k _ => (hf k).symm)
  rw [h1, Finset.prod_univ_sum, Finset.sum_mul]
  unfold Pat
  refine Finset.sum_congr rfl fun ε _ => ?_
  have h2 : (wt ε : ℂ) = ∏ k, (wc (ε k) : ℂ) := by
    unfold wt
    rw [Complex.ofReal_prod]
  have h3 : (∑ k, ((ε k + m k : ℤ) : ℝ) * θ k) =
      ∑ k, (ε k : ℝ) * θ k + ∑ k, (m k : ℝ) * θ k := by
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    push_cast
    ring
  rw [Finset.prod_mul_distrib, e_sum, h2, h3, e_add, mul_assoc]

/-! ## 3 频率、Hit、格点和 -/

theorem dot_eq {n : ℕ} (a v : Fin n → ℤ) : dot a v = ∑ k, a k * v k := by
  unfold dot
  first
    | exact List.sum_ofFn
    | simp [List.sum_ofFn]

theorem l1_eq {n : ℕ} (a : Fin n → ℤ) : l1 a = ∑ k, (a k).natAbs := by
  unfold l1
  first
    | exact List.sum_ofFn
    | simp [List.sum_ofFn]

theorem phase (I : Input) (Q : ℕ) (a : Fin I.v.length → ℤ) (j : ℕ) :
    ∑ k, (a k : ℝ) * θg I Q k j =
      2 * Real.pi * (((dot a I.v.get : ℤ) : ℝ) * (j : ℝ)) / (Q : ℝ) := by
  unfold θg
  rw [dot_eq, Int.cast_sum, Finset.sum_mul, Finset.mul_sum, Finset.sum_div]
  refine Finset.sum_congr rfl fun k _ => ?_
  rw [Int.cast_mul]
  ring

/-- 格点平均后保留下来的展开项。 -/
def Hit (I : Input) (Q : ℕ) (s : Finset (Fin I.v.length)) (m : Fin I.v.length → ℤ) :
    Finset (Fin I.v.length → ℤ) :=
  (Pat s).filter (fun ε => (Q : ℤ) ∣ dot (fun k => ε k + m k) I.v.get)

theorem mem_hit {I : Input} {Q : ℕ} {s : Finset (Fin I.v.length)} {m ε : Fin I.v.length → ℤ} :
    ε ∈ Hit I Q s m ↔ ε ∈ Pat s ∧ (Q : ℤ) ∣ dot (fun k => ε k + m k) I.v.get := by
  unfold Hit
  exact Finset.mem_filter

theorem grid_sum (I : Input) (Q : ℕ) (hQ : 0 < Q) (s : Finset (Fin I.v.length))
    (m : Fin I.v.length → ℤ) :
    ∑ j ∈ range Q, (∏ k ∈ s, (1 - Real.cos (θg I Q k j))) *
        Real.cos (∑ k, (m k : ℝ) * θg I Q k j) =
      (Q : ℝ) * ∑ ε ∈ Hit I Q s m, wt ε := by
  have h : ∑ j ∈ range Q, ((∏ k ∈ s, (1 - Real.cos (θg I Q k j)) : ℝ) : ℂ) *
        e (∑ k, (m k : ℝ) * θg I Q k j) =
      ∑ ε ∈ Pat s, (wt ε : ℂ) *
        (((if (Q : ℤ) ∣ dot (fun k => ε k + m k) I.v.get then (Q : ℝ) else 0) : ℝ) : ℂ) := by
    refine (Finset.sum_congr rfl fun j _ => expand s (fun k => θg I Q k j) m).trans ?_
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun ε _ => ?_
    rw [← Finset.mul_sum]
    congr 1
    refine (Finset.sum_congr rfl fun j _ => ?_).trans
      (orth Q hQ (dot (fun k => ε k + m k) I.v.get))
    exact congrArg e (phase I Q (fun k => ε k + m k) j)
  have h2 := congrArg Complex.re h
  rw [Complex.re_sum, Complex.re_sum] at h2
  simp only [Complex.re_ofReal_mul, e_re, Complex.ofReal_re] at h2
  refine h2.trans ?_
  unfold Hit
  rw [Finset.mul_sum, Finset.sum_filter]
  refine Finset.sum_congr rfl fun ε _ => ?_
  split_ifs <;> ring

/-! ## 4 Pat、支撑、权重 -/

theorem pat_tern {n : ℕ} {s : Finset (Fin n)} {ε : Fin n → ℤ} (h : ε ∈ Pat s) (k : Fin n) :
    (ε k).natAbs ≤ 1 := by
  have h1 : ε k ∈ (if k ∈ s then tern else ({0} : Finset ℤ)) := Fintype.mem_piFinset.mp h k
  by_cases hk : k ∈ s
  · rw [if_pos hk] at h1
    simp only [tern, Finset.mem_insert, Finset.mem_singleton] at h1
    omega
  · rw [if_neg hk, Finset.mem_singleton] at h1
    omega

theorem pat_out {n : ℕ} {s : Finset (Fin n)} {ε : Fin n → ℤ} (h : ε ∈ Pat s) {k : Fin n}
    (hk : k ∉ s) : ε k = 0 := by
  have h1 : ε k ∈ (if k ∈ s then tern else ({0} : Finset ℤ)) := Fintype.mem_piFinset.mp h k
  rw [if_neg hk, Finset.mem_singleton] at h1
  exact h1

theorem zero_pat {n : ℕ} (s : Finset (Fin n)) : (fun _ => (0 : ℤ)) ∈ Pat s := by
  refine Fintype.mem_piFinset.mpr fun k => ?_
  show (0 : ℤ) ∈ (if k ∈ s then tern else ({0} : Finset ℤ))
  split_ifs
  · simp [tern]
  · exact Finset.mem_singleton_self 0

def supp {n : ℕ} (ε : Fin n → ℤ) : Finset (Fin n) := Finset.univ.filter (fun k => ¬ ε k = 0)

theorem mem_supp {n : ℕ} {ε : Fin n → ℤ} {k : Fin n} : k ∈ supp ε ↔ ¬ ε k = 0 := by
  unfold supp
  rw [Finset.mem_filter]
  exact ⟨fun h => h.2, fun h => ⟨Finset.mem_univ k, h⟩⟩

theorem wt_card {n : ℕ} (ε : Fin n → ℤ) : wt ε = (-1 / 2 : ℝ) ^ (supp ε).card := by
  unfold wt wc supp
  rw [Finset.prod_ite, Finset.prod_const_one, one_mul, Finset.prod_const]

theorem l1_tern {n : ℕ} {ε : Fin n → ℤ} (h : ∀ k, (ε k).natAbs ≤ 1) :
    l1 ε = (supp ε).card := by
  rw [l1_eq]
  unfold supp
  rw [Finset.card_filter]
  refine Finset.sum_congr rfl fun k _ => ?_
  have := h k
  split_ifs <;> omega

/-- 主行放系数 K，其余为零。 -/
def piv {n : ℕ} (i : Fin n) (K : ℤ) : Fin n → ℤ := fun l => if l = i then K else 0

theorem piv_self {n : ℕ} (i : Fin n) (K : ℤ) : piv i K i = K := by
  unfold piv; rw [if_pos rfl]

theorem piv_ne {n : ℕ} {i l : Fin n} (K : ℤ) (h : ¬ l = i) : piv i K l = 0 := by
  unfold piv; rw [if_neg h]

theorem piv_phase {n : ℕ} (i : Fin n) (K : ℤ) (θ : Fin n → ℝ) :
    ∑ l, (piv i K l : ℝ) * θ l = (K : ℝ) * θ i := by
  rw [Finset.sum_eq_single i]
  · rw [piv_self]
  · intro b _ hb
    rw [piv_ne K hb, Int.cast_zero, zero_mul]
  · intro h
    exact absurd (Finset.mem_univ i) h

theorem dot_add {n : ℕ} (a b v : Fin n → ℤ) :
    dot (fun k => a k + b k) v = dot a v + dot b v := by
  rw [dot_eq, dot_eq, dot_eq, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun k _ => add_mul _ _ _

theorem dot_piv {n : ℕ} (i : Fin n) (K : ℤ) (v : Fin n → ℤ) : dot (piv i K) v = K * v i := by
  rw [dot_eq, Finset.sum_eq_single i]
  · rw [piv_self]
  · intro b _ hb
    rw [piv_ne K hb, zero_mul]
  · intro h
    exact absurd (Finset.mem_univ i) h

/-! ## 5 总质量 Σ W = Σ W_i = Q，以及 C_i(1) = 0 -/

theorem hit_zero (I : Input) (d B : ℕ) (hH : NoUnit I B) (hb : I.v.length ≤ B)
    (s : Finset (Fin I.v.length)) :
    ∑ ε ∈ Hit I (modulus I d) s (fun _ => 0), wt ε = 1 := by
  rw [Finset.sum_eq_single (fun _ => (0 : ℤ))]
  · simp [wt, wc]
  · intro ε hε hne
    exfalso
    apply hne
    funext k
    obtain ⟨h1, h2⟩ := mem_hit.mp hε
    have h3 : ε k + 0 = 0 := ternaryZero (d := d) (a := fun k => ε k + 0) hH hb
      (fun l => by
        show (ε l + 0).natAbs ≤ 1
        rw [add_zero]
        exact pat_tern h1 l) h2 k
    rw [add_zero] at h3
    exact h3
  · intro h
    refine absurd (mem_hit.mpr ⟨zero_pat s, ?_⟩) h
    have h0 : dot (fun _ : Fin I.v.length => (0 : ℤ) + 0) I.v.get = 0 := by
      rw [dot_eq]
      simp
    exact ⟨0, by rw [mul_zero]; exact h0⟩

theorem mass (I : Input) (d B : ℕ) (hH : NoUnit I B) (hb : I.v.length ≤ B)
    (s : Finset (Fin I.v.length)) :
    ∑ j ∈ range (modulus I d), ∏ k ∈ s, (1 - Real.cos (θg I (modulus I d) k j)) =
      (modulus I d : ℝ) := by
  have h := grid_sum I (modulus I d) (modulusPos I d) s (fun _ => 0)
  rw [hit_zero I d B hH hb s, mul_one] at h
  refine Eq.trans (Finset.sum_congr rfl fun j _ => ?_) h
  have h0 : ∑ k, (((0 : ℤ) : ℝ)) * θg I (modulus I d) k j = 0 := by simp
  exact (by rw [h0, Real.cos_zero, mul_one] :
    ∏ k ∈ s, (1 - Real.cos (θg I (modulus I d) k j)) =
      (∏ k ∈ s, (1 - Real.cos (θg I (modulus I d) k j))) *
        Real.cos (∑ k, (((0 : ℤ) : ℝ)) * θg I (modulus I d) k j))

theorem cg_eq (I : Input) (d : ℕ) (i : Fin I.v.length) (K : ℤ) :
    Cg I (modulus I d) i (K : ℝ) =
      (modulus I d : ℝ) *
        ∑ ε ∈ Hit I (modulus I d) (Finset.univ.erase i) (piv i K), wt ε := by
  rw [← grid_sum I (modulus I d) (modulusPos I d) (Finset.univ.erase i) (piv i K)]
  unfold Cg Wgi
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [piv_phase i K (fun l => θg I (modulus I d) l j)]

theorem cg_one (I : Input) (d B : ℕ) (hH : NoUnit I B) (hb : I.v.length ≤ B)
    (i : Fin I.v.length) : Cg I (modulus I d) i 1 = 0 := by
  have h := cg_eq I d i 1
  rw [Int.cast_one] at h
  rw [h, Finset.sum_eq_zero, mul_zero]
  intro ε hε
  exfalso
  obtain ⟨h1, h2⟩ := mem_hit.mp hε
  have hi : ε i = 0 := pat_out h1 (Finset.not_mem_erase i _)
  have h3 : ε i + piv i 1 i = 0 := ternaryZero (d := d) (a := fun k => ε k + piv i 1 k) hH hb
    (fun l => by
      show (ε l + piv i 1 l).natAbs ≤ 1
      by_cases hl : l = i
      · rw [hl, hi, piv_self]
        decide
      · rw [piv_ne 1 hl, add_zero]
        exact pat_tern h1 l) h2 i
  rw [hi, piv_self] at h3
  omega

/-! ## 6 Hit 的组合结构（1 ≤ K ≤ d+1） -/

/-- 保留项的四条事实。 -/
theorem hit_facts {I : Input} {d B K : ℕ} (hH : NoUnit I B) (hK : 1 ≤ K) (hKd : K ≤ d + 1)
    {i : Fin I.v.length} {ε : Fin I.v.length → ℤ}
    (hε : ε ∈ Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ))) :
    ε i = 0 ∧ (∀ k, (ε k).natAbs ≤ 1) ∧ dot (fun k => ε k + piv i (K : ℤ) k) I.v.get = 0 ∧
      B < (supp ε).card + K := by
  obtain ⟨h1, h2⟩ := mem_hit.mp hε
  have hi : ε i = 0 := pat_out h1 (Finset.not_mem_erase i _)
  have ht : ∀ k, (ε k).natAbs ≤ 1 := pat_tern h1
  have hd : dot (fun k => ε k + piv i (K : ℤ) k) I.v.get = 0 :=
    (noAlias (d := d) (a := fun k => ε k + piv i (K : ℤ) k) (fun l => by
      show (ε l + piv i (K : ℤ) l).natAbs ≤ d + 1
      by_cases hl : l = i
      · rw [hl, hi, piv_self]
        omega
      · rw [piv_ne _ hl, add_zero]
        have := ht l
        omega)).mp h2
  refine ⟨hi, ht, hd, ?_⟩
  have hlen : l1 (fun k => ε k + piv i (K : ℤ) k) = (supp ε).card + K := by
    rw [l1_eq]
    have hp : ∀ l ∈ (Finset.univ : Finset (Fin I.v.length)),
        (ε l + piv i (K : ℤ) l).natAbs =
          (if ¬ ε l = 0 then 1 else 0) + (if l = i then K else 0) := by
      intro l _
      by_cases hl : l = i
      · rw [hl, hi, piv_self, if_neg (fun h : ¬ (0 : ℤ) = 0 => h rfl), if_pos rfl]
        omega
      · rw [piv_ne _ hl, if_neg hl]
        have := ht l
        split_ifs <;> omega
    rw [Finset.sum_congr rfl hp, Finset.sum_add_distrib, Finset.sum_ite_eq',
      if_pos (Finset.mem_univ i)]
    unfold supp
    rw [Finset.card_filter]
  by_cases hu : ∃ k, (ε k).natAbs = 1
  · obtain ⟨k, hk⟩ := hu
    have hki : ¬ k = i := by
      intro h
      rw [h, hi] at hk
      omega
    by_contra hle
    refine hH (fun k => ε k + piv i (K : ℤ) k) ⟨k, ?_⟩ (by rw [hlen]; omega) hd
    show (ε k + piv i (K : ℤ) k).natAbs = 1
    rw [piv_ne _ hki, add_zero]
    exact hk
  · exfalso
    have hz : ∀ k, ε k = 0 := by
      intro k
      have h3 := ht k
      have h4 : ¬ (ε k).natAbs = 1 := fun h => hu ⟨k, h⟩
      omega
    have hd2 := dot_add ε (piv i (K : ℤ)) I.v.get
    have hd3 : dot ε I.v.get = 0 := by
      rw [dot_eq]
      exact Finset.sum_eq_zero fun k _ => by rw [hz k, zero_mul]
    rw [hd, hd3, dot_piv, zero_add] at hd2
    have hv : I.v.get i ≠ 0 := I.hnz _ (List.mem_iff_get.mpr ⟨i, rfl⟩)
    rcases mul_eq_zero.mp hd2.symm with h | h
    · omega
    · exact hv h

theorem hit_inj {I : Input} {d B K : ℕ} (hH : NoUnit I B) (hb : I.v.length ≤ B) (hK : 1 ≤ K)
    (hKd : K ≤ d + 1) {i : Fin I.v.length} {ε δ : Fin I.v.length → ℤ}
    (hε : ε ∈ Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ)))
    (hδ : δ ∈ Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ)))
    (hs : supp ε = supp δ) : ε = δ := by
  obtain ⟨e1, e2, e3, _⟩ := hit_facts hH hK hKd hε
  obtain ⟨d1, d2, d3, _⟩ := hit_facts hH hK hKd hδ
  funext l
  have h : ε l + piv i (K : ℤ) l = δ l + piv i (K : ℤ) l :=
    sameSupport (a := fun k => ε k + piv i (K : ℤ) k) (b := fun k => δ k + piv i (K : ℤ) k)
      hH hb (e3.trans d3.symm) (fun k => by
        show ε k + piv i (K : ℤ) k = δ k + piv i (K : ℤ) k ∨
          (ε k + piv i (K : ℤ) k = -(δ k + piv i (K : ℤ) k) ∧
            (ε k + piv i (K : ℤ) k).natAbs ≤ 1)
        by_cases hk : k = i
        · left
          rw [hk, e1, d1]
        · rw [piv_ne _ hk]
          have h1 := e2 k
          have h2 := d2 k
          have h3 : k ∈ supp ε ↔ k ∈ supp δ := by rw [hs]
          rw [mem_supp, mem_supp] at h3
          by_cases h4 : ε k = 0
          · have h5 : δ k = 0 := by
              by_contra h6
              exact (h3.mpr h6) h4
            left
            rw [h4, h5]
          · have h5 : ¬ δ k = 0 := h3.mp h4
            omega) l
  exact add_right_cancel h

/-! ## 7 负项下界与支撑计数 -/

/-- 允许的负项大小：s 奇且 s + K > B。 -/
noncomputable def gk (B K s : ℕ) : ℝ := if s % 2 = 1 ∧ B < s + K then (1 / 2 : ℝ) ^ s else 0

theorem gk_nonneg (B K s : ℕ) : 0 ≤ gk B K s := by
  unfold gk
  split_ifs
  · positivity
  · exact le_refl 0

theorem wt_lb {n B K : ℕ} (ε : Fin n → ℤ) (h : B < (supp ε).card + K) :
    -gk B K (supp ε).card ≤ wt ε := by
  rw [wt_card]
  have hn : (-1 / 2 : ℝ) = -(1 / 2) := by norm_num
  by_cases ho : (supp ε).card % 2 = 1
  · refine le_of_eq ?_
    unfold gk
    rw [if_pos ⟨ho, h⟩, hn, Odd.neg_pow (Nat.odd_iff.mpr ho)]
  · have hev : (supp ε).card % 2 = 0 := by omega
    have he : (-1 / 2 : ℝ) ^ (supp ε).card = (1 / 2) ^ (supp ε).card := by
      rw [hn, Even.neg_pow (Nat.even_iff.mpr hev)]
    have hg : gk B K (supp ε).card = 0 := by
      unfold gk
      exact if_neg (fun hh => ho hh.1)
    rw [hg, neg_zero, he]
    positivity

/-- 支撑唯一 ⇒ 按支撑大小的二项计数。 -/
theorem hit_count {I : Input} {d B K : ℕ} (hH : NoUnit I B) (hb : I.v.length ≤ B) (hK : 1 ≤ K)
    (hKd : K ≤ d + 1) (i : Fin I.v.length) (G : ℕ → ℝ) (hG : ∀ s, 0 ≤ G s) :
    ∑ ε ∈ Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ)), G (supp ε).card ≤
      ∑ s ∈ range (I.v.length - 1 + 1), ((I.v.length - 1).choose s : ℝ) * G s := by
  classical
  have h1 : ∑ T ∈ (Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ))).image supp,
        G T.card =
      ∑ ε ∈ Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ)), G (supp ε).card :=
    Finset.sum_image (f := fun T : Finset (Fin I.v.length) => G T.card)
      (fun ε hε δ hδ hs => hit_inj hH hb hK hKd hε hδ hs)
  have h2 : (Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ))).image supp ⊆
      (Finset.univ.erase i).powerset := by
    intro T hT
    obtain ⟨ε, hε, rfl⟩ := Finset.mem_image.mp hT
    rw [Finset.mem_powerset]
    intro k hk
    have hk0 := mem_supp.mp hk
    refine Finset.mem_erase.mpr ⟨fun h => hk0 ?_, Finset.mem_univ k⟩
    rw [h]
    exact (hit_facts hH hK hKd hε).1
  have h3 : ∑ T ∈ (Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ))).image supp,
        G T.card ≤ ∑ T ∈ (Finset.univ.erase i).powerset, G T.card :=
    Finset.sum_le_sum_of_subset_of_nonneg h2 (fun T _ _ => hG T.card)
  have h4 : ∑ T ∈ (Finset.univ.erase i).powerset, G T.card =
      ∑ s ∈ range ((Finset.univ.erase i).card + 1), ((Finset.univ.erase i).card.choose s) • G s := by
    first
      | exact Finset.sum_powerset_apply_card G
      | exact Finset.sum_powerset_apply_card (f := G)
      | exact Finset.sum_powerset_apply_card G _
  have hc : (Finset.univ.erase i).card = I.v.length - 1 := by
    rw [Finset.card_erase_of_mem (Finset.mem_univ i), Finset.card_univ, Fintype.card_fin]
  rw [hc] at h4
  rw [← h1]
  refine h3.trans (le_of_eq (h4.trans ?_))
  exact Finset.sum_congr rfl fun s _ => nsmul_eq_mul _ _

noncomputable def bB (B L K : ℕ) : ℝ := ∑ s ∈ range (L + 1), (L.choose s : ℝ) * gk B K s

noncomputable def bBT (B L K : ℕ) : ℝ :=
  1 / 8 + ∑ s ∈ range (L + 1), (L.choose s : ℝ) * (if s = 3 then 0 else gk B K s)

/-- 由 Σ_Hit gk ≤ b 得到系数下界。 -/
theorem lower_of {I : Input} {d B K : ℕ} (hH : NoUnit I B) (hK : 1 ≤ K)
    (hKd : K ≤ d + 1) (i : Fin I.v.length) (b : ℝ)
    (h : ∑ ε ∈ Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ)),
      gk B K (supp ε).card ≤ b) :
    -((modulus I d : ℝ) * b) ≤ Cg I (modulus I d) i (K : ℝ) := by
  have h1 := cg_eq I d i (K : ℤ)
  rw [Int.cast_natCast] at h1
  have h2 : ∑ ε ∈ Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ)),
        -gk B K (supp ε).card ≤
      ∑ ε ∈ Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ)), wt ε :=
    Finset.sum_le_sum fun ε hε => wt_lb ε (hit_facts hH hK hKd hε).2.2.2
  rw [Finset.sum_neg_distrib] at h2
  have h3 : -b ≤ ∑ ε ∈ Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ)), wt ε := by
    linarith
  have h4 := mul_le_mul_of_nonneg_left h3 (Nat.cast_nonneg (α := ℝ) (modulus I d))
  rw [h1]
  linarith

theorem coef_lower {I : Input} {d B K : ℕ} (hH : NoUnit I B) (hb : I.v.length ≤ B) (hK : 1 ≤ K)
    (hKd : K ≤ d + 1) (i : Fin I.v.length) :
    -((modulus I d : ℝ) * bB B (I.v.length - 1) K) ≤ Cg I (modulus I d) i (K : ℝ) :=
  lower_of hH hK hKd i _ (hit_count hH hb hK hKd i (gk B K) (gk_nonneg B K))

/-- B ≥ 6 时，同一 (i, K) 下三元支撑至多一个（Short 六人、Critical 七人的收紧）。 -/
theorem coef_lowerT {I : Input} {d B K : ℕ} (hH : NoUnit I B) (hb : I.v.length ≤ B) (hB : 6 ≤ B)
    (hK : 1 ≤ K) (hKd : K ≤ d + 1) (i : Fin I.v.length) :
    -((modulus I d : ℝ) * bBT B (I.v.length - 1) K) ≤ Cg I (modulus I d) i (K : ℝ) := by
  refine lower_of hH hK hKd i _ ?_
  have hsplit : ∀ ε ∈ Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ)),
      gk B K (supp ε).card =
        (if (supp ε).card = 3 then gk B K 3 else 0) +
          (if (supp ε).card = 3 then 0 else gk B K (supp ε).card) := by
    intro ε _
    by_cases h : (supp ε).card = 3
    · rw [if_pos h, if_pos h, h, add_zero]
    · rw [if_neg h, if_neg h, zero_add]
  rw [Finset.sum_congr rfl hsplit, Finset.sum_add_distrib]
  unfold bBT
  refine add_le_add ?_ (hit_count hH hb hK hKd i (fun s => if s = 3 then 0 else gk B K s) ?_)
  · rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
    have hc : ((Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ))).filter
        (fun ε => (supp ε).card = 3)).card ≤ 1 := by
      refine Finset.card_le_one.mpr ?_
      intro ε hε δ hδ
      obtain ⟨a1, a2⟩ := Finset.mem_filter.mp hε
      obtain ⟨b1, b2⟩ := Finset.mem_filter.mp hδ
      obtain ⟨_, e2, e3, _⟩ := hit_facts hH hK hKd a1
      obtain ⟨_, d2, d3, _⟩ := hit_facts hH hK hKd b1
      rw [dot_add] at e3 d3
      have hcol := shortCollision hH e2 d2 (by rw [l1_tern e2, l1_tern d2, a2, b2]; exact hB)
        (by linarith)
      refine hit_inj hH hb hK hKd a1 b1 ?_
      ext k
      rw [mem_supp, mem_supp, hcol k]
    have hc' : (((Hit I (modulus I d) (Finset.univ.erase i) (piv i (K : ℤ))).filter
        (fun ε => (supp ε).card = 3)).card : ℝ) ≤ 1 := by exact_mod_cast hc
    have hg : gk B K 3 ≤ 1 / 8 := by
      unfold gk
      split_ifs <;> norm_num
    have hg0 := gk_nonneg B K 3
    have := mul_le_mul hc' hg hg0 (by norm_num : (0 : ℝ) ≤ 1)
    linarith
  · intro s
    show (0 : ℝ) ≤ if s = 3 then 0 else gk B K s
    split_ifs
    · exact le_refl 0
    · exact gk_nonneg B K s

/-! ## 8 CoefLayer -/

theorem coefLayer (I : Input) (d B : ℕ) (hd : 2 ≤ d) (hH : NoUnit I B) (hb : I.v.length ≤ B) :
    CoefLayer I (modulus I d) d (bB B (I.v.length - 1) d) (bB B (I.v.length - 1) (d + 1))
      (bB B (I.v.length - 1) (d - 1)) := by
  unfold CoefLayer
  refine ⟨mass I d B hH hb Finset.univ, fun i => ⟨mass I d B hH hb (Finset.univ.erase i),
    cg_one I d B hH hb i, coef_lower hH hb (by omega) (by omega) i, ?_, ?_⟩⟩
  · have h := coef_lower (d := d) (K := d + 1) hH hb (by omega) (le_refl _) i
    rw [Nat.cast_add, Nat.cast_one] at h
    exact h
  · have h := coef_lower (d := d) (K := d - 1) hH hb (by omega) (by omega) i
    rw [Nat.cast_sub (by omega : 1 ≤ d), Nat.cast_one] at h
    exact h

/-- K = d+1 处用三元收紧的版本。 -/
theorem coefLayerT (I : Input) (d B : ℕ) (hd : 2 ≤ d) (hB : 6 ≤ B) (hH : NoUnit I B)
    (hb : I.v.length ≤ B) :
    CoefLayer I (modulus I d) d (bB B (I.v.length - 1) d) (bBT B (I.v.length - 1) (d + 1))
      (bB B (I.v.length - 1) (d - 1)) := by
  obtain ⟨h0, h1⟩ := coefLayer I d B hd hH hb
  unfold CoefLayer
  refine ⟨h0, fun i => ?_⟩
  obtain ⟨a, b, c, _, f⟩ := h1 i
  refine ⟨a, b, c, ?_, f⟩
  have h := coef_lowerT (d := d) (K := d + 1) hH hb hB (by omega) (le_refl _) i
  rw [Nat.cast_add, Nat.cast_one] at h
  exact h

#print axioms grid_sum
#print axioms coefLayer
#print axioms coefLayerT

end PT019Spec.R8Short
