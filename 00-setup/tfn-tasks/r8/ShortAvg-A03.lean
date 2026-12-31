/-
PT-019 · R8 · A02 Opus · ShortAvg.lean（目标 ② 的骨架 + 目标 ③）
把 Short.md 式 (1) 换成**有限格点平均**：时间只取 t_j = j/Q（j < Q），不用测度、不用积分。
  · avg_exists：若加权平均 Σ_j W_j·(1 − Σ_i T_i(j)/D) 的上界条件成立，则必有一个格点既安全又 W_j > 0；
  · grid_accept：在原题输入上实例化（行 = I.v 的下标，W = ∏(1 − cos θ)，T = T_d），
    结论直接是 ∃ a D, Accept I a D——即目标 ③“落到离散”，不需要“正测度 ⇒ 有理点”这一步。
剩余前提只有两个，均为具名 GAP：
  ForbLB（禁区下界，解析）与 CoefLayer（格点上的傅立叶系数层，H 的组合部分）。
2026-12-23 (+08) · 未编译，请 A03 编译。无 sorry、无 axiom。
-/
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import TFN_Spec_v02
import ShortTrig

namespace PT019Spec.R8Short

open Finset

/-- 有限平均 ⇒ 存在。J 是格点，R 是行。若每个不安全格点上 Σ_i T_i ≥ D，
    且 Σ_i Σ_j W_j T_i(j) ≤ V·Σ_j W_j、V < D、Σ_j W_j > 0，则有安全格点 j 且 W_j > 0。 -/
theorem avg_exists {ι κ : Type*} (J : Finset ι) (R : Finset κ) (W : ι → ℝ) (T : κ → ι → ℝ)
    (safe : ι → Prop) (D V : ℝ)
    (hW : ∀ j ∈ J, 0 ≤ W j)
    (hforb : ∀ j ∈ J, ¬ safe j → D ≤ ∑ i ∈ R, T i j)
    (hZ : 0 < ∑ j ∈ J, W j)
    (hsum : ∑ i ∈ R, ∑ j ∈ J, W j * T i j ≤ V * ∑ j ∈ J, W j)
    (hV : V < D) :
    ∃ j ∈ J, safe j ∧ 0 < W j := by
  by_contra hcon
  push_neg at hcon
  have hpt : ∀ j ∈ J, D * W j ≤ ∑ i ∈ R, W j * T i j := by
    intro j hj
    by_cases hs : safe j
    · have h0 : W j = 0 := le_antisymm (hcon j hj hs) (hW j hj)
      rw [h0]
      simp
    · have h1 := hforb j hj hs
      rw [← Finset.mul_sum]
      have := mul_le_mul_of_nonneg_left h1 (hW j hj)
      linarith
  have hs1 : D * ∑ j ∈ J, W j ≤ ∑ i ∈ R, ∑ j ∈ J, W j * T i j := by
    rw [Finset.mul_sum, Finset.sum_comm]
    exact Finset.sum_le_sum hpt
  have hs2 := (mul_lt_mul_right hZ).mpr hV
  linarith

/-! ## 在原题输入上的格点实例 -/

/-- 第 i 行在第 j 个格点的角度 θ = 2π·v_i·j/Q。 -/
noncomputable def θg (I : Input) (Q : ℕ) (i : Fin I.v.length) (j : ℕ) : ℝ :=
  2 * Real.pi * (((I.v.get i : ℤ) : ℝ) * (j : ℝ)) / (Q : ℝ)

/-- 共同权重 W(j) = ∏_i (1 − cos θ_i)。 -/
noncomputable def Wg (I : Input) (Q j : ℕ) : ℝ :=
  ∏ i : Fin I.v.length, (1 - Real.cos (θg I Q i j))

/-- 格点 j 在原题意义下安全；与 Accept 的内层逐字相同。 -/
def GridSafe (I : Input) (Q j : ℕ) : Prop :=
  ∀ x ∈ I.v, let r : ℤ := ((j : ℤ) * x) % (Q : ℤ); (Q : ℤ) ≤ (I.N : ℤ) * min r ((Q : ℤ) - r)

/-- GAP（解析，具名前提）：禁区下界。任一行在格点 j 处落入开禁区（N·min(r,Q−r) < Q），
    则 T_d 在该处 ≥ D。Short.md §3：D = D_n（n = 6 取 12），§4：D > n²/10。 -/
def ForbLB (I : Input) (Q d : ℕ) (D : ℝ) : Prop :=
  ∀ (x : ℤ) (j : ℕ),
    (I.N : ℤ) * min (((j : ℤ) * x) % (Q : ℤ)) ((Q : ℤ) - ((j : ℤ) * x) % (Q : ℤ)) < (Q : ℤ) →
      D ≤ Tf d (2 * Real.pi * ((x : ℝ) * (j : ℝ)) / (Q : ℝ))

theorem Wg_nonneg (I : Input) (Q j : ℕ) : 0 ≤ Wg I Q j :=
  W_nonneg _ _

theorem Wg_zero (I : Input) (Q : ℕ) : Wg I Q 0 = 0 := by
  have hpos : 0 < I.v.length := by have := I.hlen; have := I.hN; omega
  unfold Wg
  apply Finset.prod_eq_zero (i := ⟨0, hpos⟩) (Finset.mem_univ _)
  simp [θg]

/-- 目标 ③：格点平均条件 ⇒ 原题有安全时间（直接给 Accept，不经测度）。 -/
theorem grid_accept (I : Input) (Q d : ℕ) (D V : ℝ)
    (hforb : ForbLB I Q d D)
    (hZ : 0 < ∑ j ∈ range Q, Wg I Q j)
    (hsum : ∑ i : Fin I.v.length, ∑ j ∈ range Q, Wg I Q j * Tf d (θg I Q i j)
        ≤ V * ∑ j ∈ range Q, Wg I Q j)
    (hV : V < D) :
    ∃ a D' : ℕ, Accept I a D' := by
  obtain ⟨j, hj, hsafe, hWpos⟩ :=
    avg_exists (range Q) Finset.univ (Wg I Q) (fun i j => Tf d (θg I Q i j)) (GridSafe I Q) D V
      (fun j _ => Wg_nonneg I Q j)
      (by
        intro j _ hns
        show D ≤ ∑ k : Fin I.v.length, Tf d (θg I Q k j)
        simp only [GridSafe, not_forall, _root_.not_imp, not_le] at hns
        obtain ⟨x, hx, hlt⟩ := hns
        obtain ⟨i, rfl⟩ := List.mem_iff_get.mp hx
        have h1 : D ≤ Tf d (θg I Q i j) := by
          have := hforb (I.v.get i) j hlt
          exact this
        have h2 : Tf d (θg I Q i j) ≤ ∑ k : Fin I.v.length, Tf d (θg I Q k j) :=
          Finset.single_le_sum (fun k _ => Tf_nonneg d (θg I Q k j)) (Finset.mem_univ i)
        linarith)
      hZ hsum hV
  have hj0 : j ≠ 0 := by
    intro h
    rw [h, Wg_zero] at hWpos
    exact lt_irrefl 0 hWpos
  refine ⟨j, Q, ?_⟩
  unfold Accept
  exact ⟨Nat.pos_of_ne_zero hj0, Finset.mem_range.mp hj, hsafe⟩

/-! ## 系数层（GAP，具名前提）与由它推出的平均上界 -/

/-- 去掉第 i 行的权重 W_i(j)。 -/
noncomputable def Wgi (I : Input) (Q : ℕ) (i : Fin I.v.length) (j : ℕ) : ℝ :=
  ∏ k ∈ (Finset.univ : Finset (Fin I.v.length)).erase i, (1 - Real.cos (θg I Q k j))

/-- 第 i 行频率 k 的（未除以 Q 的）系数和 Σ_j W_i(j)·cos(k θ_i)。 -/
noncomputable def Cg (I : Input) (Q : ℕ) (i : Fin I.v.length) (k : ℝ) : ℝ :=
  ∑ j ∈ range Q, Wgi I Q i j * Real.cos (k * θg I Q i j)

/-- GAP（系数层）：格点足够细（Q 大于所有出现的频率）且 H 成立时，
    Σ W = Q，Σ W_i = Q，C_i(1) = 0，C_i(k) ≥ −Q·b(k)（k = d, d+1, d−1）。
    这正是 Short.md §3 的“展开 + 正交 + H 的组合计数”，本轮未证。 -/
def CoefLayer (I : Input) (Q d : ℕ) (bd bd1 bdm : ℝ) : Prop :=
  ∑ j ∈ range Q, Wg I Q j = Q ∧
  ∀ i : Fin I.v.length,
    ∑ j ∈ range Q, Wgi I Q i j = Q ∧ Cg I Q i 1 = 0 ∧
    -(Q * bd) ≤ Cg I Q i d ∧ -(Q * bd1) ≤ Cg I Q i (d + 1) ∧ -(Q * bdm) ≤ Cg I Q i (d - 1)

/-- 由系数层推出逐行上界：Σ_j W·T_d(θ_i) ≤ Q·U，U = 2 + 2b(d) + b(d+1) + b(d−1)。 -/
theorem row_bound (I : Input) (Q d : ℕ) (bd bd1 bdm : ℝ) (hC : CoefLayer I Q d bd bd1 bdm)
    (i : Fin I.v.length) :
    ∑ j ∈ range Q, Wg I Q j * Tf d (θg I Q i j) ≤ Q * (2 + 2 * bd + bd1 + bdm) := by
  obtain ⟨_, hrow⟩ := hC
  obtain ⟨hZi, hC1, hCd, hCd1, hCdm⟩ := hrow i
  have hpt : ∀ j ∈ range Q, Wg I Q j * Tf d (θg I Q i j) =
      2 * Wgi I Q i j + 2 * (Wgi I Q i j * Real.cos (1 * θg I Q i j))
        - 2 * (Wgi I Q i j * Real.cos ((d : ℝ) * θg I Q i j))
        - Wgi I Q i j * Real.cos (((d : ℝ) + 1) * θg I Q i j)
        - Wgi I Q i j * Real.cos (((d : ℝ) - 1) * θg I Q i j) := by
    intro j _
    have h := WT_point (Finset.univ : Finset (Fin I.v.length)) (fun k => θg I Q k j)
      (Finset.mem_univ i) d
    beta_reduce at h
    unfold Wg Wgi
    rw [h]
    rw [show ((d : ℝ) + 1) * θg I Q i j = (d : ℝ) * θg I Q i j + θg I Q i j by ring,
      show ((d : ℝ) - 1) * θg I Q i j = (d : ℝ) * θg I Q i j - θg I Q i j by ring, one_mul]
    ring
  rw [Finset.sum_congr rfl hpt]
  simp only [Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
  unfold Cg at hC1 hCd hCd1 hCdm
  rw [hZi]
  linarith

/-- 汇总：系数层 + 禁区下界 + 常数比较 ⇒ Accept。card·U < D 即 Short.md 的 (n−1)U_n < D_n。 -/
theorem short_accept (I : Input) (Q d : ℕ) (D bd bd1 bdm : ℝ) (hQ : 0 < Q)
    (hforb : ForbLB I Q d D) (hC : CoefLayer I Q d bd bd1 bdm)
    (hcmp : (I.v.length : ℝ) * (2 + 2 * bd + bd1 + bdm) < D) :
    ∃ a D' : ℕ, Accept I a D' := by
  have hZ : ∑ j ∈ range Q, Wg I Q j = Q := hC.1
  have hQr : (0 : ℝ) < Q := by exact_mod_cast hQ
  refine grid_accept I Q d D ((I.v.length : ℝ) * (2 + 2 * bd + bd1 + bdm)) hforb
    (by rw [hZ]; exact hQr) ?_ hcmp
  have := Finset.sum_le_sum (fun i (_ : i ∈ (Finset.univ : Finset (Fin I.v.length))) =>
    row_bound I Q d bd bd1 bdm hC i)
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at this
  rw [hZ]
  linarith

#print axioms avg_exists
#print axioms grid_accept
#print axioms row_bound
#print axioms short_accept

end PT019Spec.R8Short
