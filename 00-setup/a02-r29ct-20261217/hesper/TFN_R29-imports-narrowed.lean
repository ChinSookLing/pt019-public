/-
PT-019 TF-N · R29 共用定义 D1–D9 的 Lean 4 骨架（A02 Opus）

状态：未编译。作者环境没有 Lean，交 A03 Hesper 编译；报错请回传。
依赖：Mathlib（Int.emod、Int.fract、Prod.Lex、List.dedup、Nat.size）。
约定：本文件不含 sorry，也不含 axiom。尚未证明的命题一律写成显式假设（Prop 定义，或定理的前提）。
与首页 v0 的差异：D1 的长度条件写作 `v.length ≤ N - 1`。这是 PT019-R29-A02 §1 的修订建议，便于 D2 去重和
Reduce 降阶后仍保持原门槛 N；若 A00 定稿取等号，把 `≤` 改回 `=` 即可，其余各处不受影响。
-/
import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.Floor
import Mathlib.Order.WellFounded
import Mathlib.Data.List.Dedup
import Mathlib.Data.Nat.Size
import Mathlib.Data.Prod.Lex

namespace TFN

/-- D1 输入：N ≥ 2（含参考者）；至多 N−1 个非零整数相对速度，可以重复，可正可负。 -/
structure Input where
  N : ℕ
  two_le : 2 ≤ N
  v : List ℤ
  len_le : v.length ≤ N - 1
  nz : ∀ x ∈ v, x ≠ 0

/-- 圆距 ‖y‖：y 到最近整数的距离。 -/
noncomputable def cdist (y : ℝ) : ℝ := min (Int.fract y) (1 - Int.fract y)

/-- D3 Safe_N(V, t)：t ∈ (0, 1)，每位跑者 ‖v_i t‖ ≥ 1/N（取等通过）。 -/
def Safe (I : Input) (t : ℝ) : Prop :=
  0 < t ∧ t < 1 ∧ ∀ x ∈ I.v, (1 : ℝ) / I.N ≤ cdist ((x : ℝ) * t)

/-- D4 ExistsSafe_N(V)。 -/
def ExistsSafe (I : Input) : Prop := ∃ t : ℝ, Safe I t

/-- D3 整数验收：t = a/D，0 < a < D；r = (a·x) mod D 取欧几里得余数 ∈ [0, D)；要求 N·min(r, D − r) ≥ D。 -/
def Accept (I : Input) (a D : ℤ) : Prop :=
  0 < a ∧ a < D ∧ ∀ x ∈ I.v, D ≤ (I.N : ℤ) * min ((a * x) % D) (D - (a * x) % D)

/-- 待证引理（显式假设）：整数验收蕴含实数定义下的 Safe。 -/
def AcceptSound : Prop :=
  ∀ (I : Input) (a D : ℤ), Accept I a D → Safe I ((a : ℝ) / (D : ℝ))

/-- D5/D6 规则：输出证书 (a, D)，或 MISS（none）。sound 字段就是 D5 的 Soundness。 -/
structure Rule where
  run : Input → Option (ℤ × ℤ)
  sound : ∀ (I : Input) (a D : ℤ), run I = some (a, D) → Accept I a D

/-- D7 FirstValid：依次取第一个非 MISS 的输出；全部 MISS 时为 MISS。 -/
def firstValid : List Rule → Input → Option (ℤ × ℤ)
  | [], _ => none
  | F :: Fs, I =>
    match F.run I with
    | some c => some c
    | none => firstValid Fs I

/-- FirstValid 继承各规则的 Soundness（对规则表归纳）。 -/
theorem firstValid_sound :
    ∀ (Fs : List Rule) (I : Input) (a D : ℤ), firstValid Fs I = some (a, D) → Accept I a D
  | [], I, a, D, h => by simp [firstValid] at h
  | F :: Fs, I, a, D, h => by
    cases hF : F.run I with
    | none =>
      simp only [firstValid, hF] at h
      exact firstValid_sound Fs I a D h
    | some c =>
      simp only [firstValid, hF] at h
      cases h
      exact F.sound I a D hF

/-- 组合定理：E（存在性）与 C（构造性）作为显式假设，推出每个输入都有整数证书。 -/
theorem tf_of_E_C (Fs : List Rule)
    (hE : ∀ I : Input, ExistsSafe I)
    (hC : ∀ I : Input, ExistsSafe I → firstValid Fs I ≠ none) :
    ∀ I : Input, ∃ a D : ℤ, Accept I a D := by
  intro I
  have h := hC I (hE I)
  cases hc : firstValid Fs I with
  | none => exact absurd hc h
  | some c => exact ⟨c.1, c.2, firstValid_sound Fs I c.1 c.2 (by simpa using hc)⟩

/-- D8 操作类型。 -/
inductive OpKind
  | direct
  | reduce
  | transform

/-- D9 良基尺度：μ(I) = (去重后速度个数, Σ 位长)，按字典序比较。 -/
def mu (I : Input) : ℕ ×ₗ ℕ :=
  toLex (I.v.dedup.length, (I.v.map fun x => (Int.natAbs x).size).sum)

/-- D8 Reduce：子问题、接回映射、尺度严格下降、接回正确。接回可以失败（none），失败计作该规则 MISS。 -/
structure ReduceStep where
  sub : Input → Option Input
  lift : Input → ℤ × ℤ → Option (ℤ × ℤ)
  dec : ∀ I J, sub I = some J → mu J < mu I
  lift_sound : ∀ (I J : Input) (a D a' D' : ℤ),
    sub I = some J → Accept J a D → lift I (a, D) = some (a', D') → Accept I a' D'

/-- D8 Transform：保持可解，回映射给出原问题证书；连续应用次数有显式上界 `bound`（D9 的另一选项）。 -/
structure TransformStep where
  tr : Input → Option Input
  back : Input → ℤ × ℤ → ℤ × ℤ
  back_sound : ∀ (I J : Input) (a D : ℤ),
    tr I = some J → Accept J a D → Accept I (back I (a, D)).1 (back I (a, D)).2
  bound : ℕ

end TFN
