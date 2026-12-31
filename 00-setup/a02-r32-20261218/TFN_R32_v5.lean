/-
PT-019 TF-N · R32 · Lean 4 骨架 v5 · A02 Opus（以共用定义 v1 冻结版 23d79583… 为准）
v5 = v4（A03 以 Lean 4.16.0 编译 rc=0，SHA-256 47847a66…）原样，只在 end TFN 之前追加 R32 段：
· fixPart / movPart：按实际输入顺序取出被 d 整除的行（固定行）与其余行（移动行），保持原相对次序与重复；
· split_perm：固定行 ++ 移动行 是原列的置换；fixPart_sublist / movPart_sublist：两组各是原列的子列表；
· fix_map：固定行除 d 再乘 d 还原；parent_perm / parent_len：c23Parent（= c19Parent）建列是原列的置换、长度相等；
· sum_perm / mu_eq_of_perm：μ 与列的次序无关（列长、Σ位长均为置换不变量）；
· c23_mu_dec_actual / c19_mu_dec_actual：在实际输入顺序上推出 μ 严降，接上 c23_len / c19_len。
不直接假设下降式；无 sorry，无自订 axiom；import 仍为六个窄 import。状态：未编译（作者环境无 Lean），请 A03 代编。
以下为 v4 原注：
PT-019 TF-N · R31 · Lean 4 骨架 v4 · A02 Opus（以共用定义 v1 冻结版 23d79583… 为准）
v4 = A03 修正版 TFN_R30_v3wf.hesper-patched.lean（六个窄 import，rc=0）原样，只在 end TFN 之前追加：
· c23Parent / c23Child：C23 的具体建列（f 个固定行乘 d、w 个移动行、h ≤ 1 个附加行）；
· c23_len：由建列推出 子长 + 2 ≤ 父长（w ≥ 3，h ≤ 1）；c23_mu_dec：接 mu_lt_of_length_lt 得 μ 严降；
· c19Parent / c19Child / c19_len：C19 的实际建列长度等式；c19_mu_dec_of_build：由建列推出 μ 严降。
不直接假设下降式；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
以下为 v3 原注：
v3 相对 v2（Hesper 编译 rc=0，无 sorry/axiom）只在文件末尾新增两条已证引理：
· mu_lt_of_length_lt：列长严降推出 μ 严降；
· c19_mu_dec：C19（G2 携带一位移动者）子列长 = 父列长 − b + 1，b ≥ 2 ⇒ μ 严降。
μ 的良基性（InvImage.wf mu wellFounded_lt）放在末尾注释中，留作候选：它依赖 Lex 的 WellFoundedLT 实例名，
本版不放进主体，以免整文件编译失败。
以下为 v2 原注：
v2 相对 v1（v1 已由 Hesper 编译，rc=0，无 sorry/axiom）的改动：
· Inst.U 改为 List ℕ（正整数）：符号在一次性前处理 absList 中去掉，之后才去重，避免 (−2, 2) 按有号整数被当作两个值。
· mu 的前两位改为按出现次数计（列长、Σ位长，均在去重前计），以证明去重严格下降（RC2 D9 补）；新增已证引理 dedup_len_lt。
· TransformStep 只靠状态中的额度与 mu 严降来保证终止，不设单独的 bound 字段（RC2 D9 补）。
以下为 v1 原注：

状态：未编译。本文件是在已编译通过的 v0 骨架（Hesper 编译，无 sorry）上，按 RC1 改写而成：
· D1：Ω_N 的速度列长度 = N−1（`Input`）；内部实例 (N, U) 的长度 ≥ 1（`Inst`），两者分开。
· D3：Safe 与整数验收都以「门槛 N」和「速度列」作为两个独立参数（`SafeL`、`AcceptL`）。
· D9：良基尺度定义在完整计算状态 `State` 上，状态含阶段与剩余额度。
新增一条已证引理 `acceptL_mono`：门槛单调。
约定：不含 sorry，不含 axiom；尚未证明的命题写成 Prop 定义或定理前提。
-/
import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.Floor
import Mathlib.Order.WellFounded
import Mathlib.Data.List.Dedup
import Mathlib.Data.Nat.Size
import Mathlib.Data.Prod.Lex

namespace TFN

/-- 圆距 ‖y‖。 -/
noncomputable def cdist (y : ℝ) : ℝ := min (Int.fract y) (1 - Int.fract y)

/-- D3 Safe：门槛 N 与速度列分离。 -/
def SafeL (N : ℕ) (v : List ℤ) (t : ℝ) : Prop :=
  0 < t ∧ t < 1 ∧ ∀ x ∈ v, (1 : ℝ) / N ≤ cdist ((x : ℝ) * t)

/-- D3 整数验收：r = (a·x) mod D 取最小非负余数，要求 N·min(r, D − r) ≥ D。 -/
def AcceptL (N : ℕ) (v : List ℤ) (a D : ℤ) : Prop :=
  0 < a ∧ a < D ∧ ∀ x ∈ v, D ≤ (N : ℤ) * min ((a * x) % D) (D - (a * x) % D)

/-- D1 Ω_N：N ≥ 2；有序、可重复、可带负号的 N−1 个非零整数。 -/
structure Input where
  N : ℕ
  two_le : 2 ≤ N
  v : List ℤ
  len : v.length = N - 1
  nz : ∀ x ∈ v, x ≠ 0

/-- D1 内部实例 (N, U) = Ω_{N,m}：U 为正整数列，长度 m ≥ 1，门槛 N。不得把它直接当作 Ω_N 的成员。 -/
structure Inst where
  N : ℕ
  two_le : 2 ≤ N
  U : List ℕ
  len_pos : 1 ≤ U.length
  pos : ∀ x ∈ U, 0 < x

/-- 内部列作为整数列使用（供 SafeL、AcceptL）。 -/
def Inst.Z (J : Inst) : List ℤ := J.U.map fun n : ℕ => (n : ℤ)

/-- D2 一次性前处理：取绝对值。去重只在此之后、对 ℕ 列进行。 -/
def absList (v : List ℤ) : List ℕ := v.map Int.natAbs

/-- 待证（显式假设）：取绝对值不改变整数验收。 -/
def SignInv : Prop :=
  ∀ (N : ℕ) (v : List ℤ) (a D : ℤ),
    AcceptL N v a D ↔ AcceptL N ((absList v).map fun n : ℕ => (n : ℤ)) a D

def Safe (I : Input) (t : ℝ) : Prop := SafeL I.N I.v t
def Accept (I : Input) (a D : ℤ) : Prop := AcceptL I.N I.v a D

/-- D4 -/
def ExistsSafe (I : Input) : Prop := ∃ t : ℝ, Safe I t

/-- 待证引理（显式假设）：整数验收蕴含实数定义下的 Safe。 -/
def AcceptSound : Prop :=
  ∀ (N : ℕ) (v : List ℤ) (a D : ℤ), AcceptL N v a D → SafeL N v ((a : ℝ) / (D : ℝ))

/-- D2 的证书搬回（待证，显式假设）：U 的证书 (a, D) 给出 g·U 的证书 (a, g·D)。 -/
def ScaleLift : Prop :=
  ∀ (N : ℕ) (U : List ℤ) (g a D : ℤ), 0 < g → AcceptL N U a D →
    AcceptL N (U.map fun x => g * x) a (g * D)

/-- 已证：有重复时去重严格缩短列长（mu 第一位下降的依据）。 -/
theorem dedup_len_lt {l : List ℕ} (h : ¬ l.Nodup) : l.dedup.length < l.length := by
  have hs := List.dedup_sublist l
  rcases Nat.lt_or_eq_of_le hs.length_le with hlt | heq
  · exact hlt
  · exfalso
    apply h
    have e := hs.eq_of_length heq
    rw [← e]
    exact List.nodup_dedup l

/-- 已证：门槛单调。若 N' ≤ N，则门槛 N' 下的证书在门槛 N 下仍然通过（D2 去重后降阶所用）。 -/
theorem acceptL_mono {N N' : ℕ} {v : List ℤ} {a D : ℤ} (h : N' ≤ N)
    (hA : AcceptL N' v a D) : AcceptL N v a D := by
  obtain ⟨ha, haD, hx⟩ := hA
  refine ⟨ha, haD, fun x hxv => ?_⟩
  have hD : 0 < D := lt_trans ha haD
  have hr0 : 0 ≤ (a * x) % D := Int.emod_nonneg _ hD.ne'
  have hr1 : (a * x) % D < D := Int.emod_lt_of_pos _ hD
  have hm : 0 ≤ min ((a * x) % D) (D - (a * x) % D) := le_min hr0 (by linarith)
  have hN : (N' : ℤ) ≤ (N : ℤ) := by exact_mod_cast h
  calc D ≤ (N' : ℤ) * min ((a * x) % D) (D - (a * x) % D) := hx x hxv
    _ ≤ (N : ℤ) * min ((a * x) % D) (D - (a * x) % D) := mul_le_mul_of_nonneg_right hN hm

/-- D5/D6 抽象规则：输出合格证书或 MISS（none）。执行错误不在抽象层出现（D5、D6）。 -/
structure Rule where
  run : Input → Option (ℤ × ℤ)
  sound : ∀ (I : Input) (a D : ℤ), run I = some (a, D) → Accept I a D

/-- D7 FirstValid（空清单返回 MISS）。 -/
def firstValid : List Rule → Input → Option (ℤ × ℤ)
  | [], _ => none
  | F :: Fs, I =>
    match F.run I with
    | some c => some c
    | none => firstValid Fs I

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

/-- 组合：E 与 C 作为显式假设，推出每个输入都有整数证书。 -/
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

/-- D9 完整计算状态：当前实例、阶段编号、剩余额度。 -/
structure State where
  inst : Inst
  stage : ℕ
  credit : ℕ

/-- D9 尺度（RC2）：(列长 m, Σ 位长, 阶段, 额度)，前两位按出现次数计（去重前），按字典序比较。
    去重使 m 严降（dedup_len_lt）；除以 g ≥ 2 时 m 不变、Σ位长严降；Reduce 使 m 严降；
    Transform 在同一 m 下由阶段或额度下降；额度只能在更高位严降时重置。 -/
def mu (S : State) : ℕ ×ₗ ℕ ×ₗ ℕ ×ₗ ℕ :=
  toLex (S.inst.U.length,
    toLex ((S.inst.U.map Nat.size).sum, toLex (S.stage, S.credit)))

/-- D8 Reduce：子实例、接回映射、尺度严降与接回可靠性。接回可以失败，失败计作该规则 MISS。
    「从子题失败排除父题」不在本结构内，需要另给覆盖证明（D8）。 -/
structure ReduceStep where
  sub : State → Option State
  lift : State → ℤ × ℤ → Option (ℤ × ℤ)
  dec : ∀ S T, sub S = some T → mu T < mu S
  lift_sound : ∀ (S T : State) (a D a' D' : ℤ), sub S = some T →
    AcceptL T.inst.N T.inst.Z a D → lift S (a, D) = some (a', D') →
    AcceptL S.inst.N S.inst.Z a' D'

/-- D8 Transform：坐标映射与保持方向；同样要求尺度严降（额度包含在 mu 中）。 -/
structure TransformStep where
  tr : State → Option State
  back : State → ℤ × ℤ → ℤ × ℤ
  dec : ∀ S T, tr S = some T → mu T < mu S
  back_sound : ∀ (S T : State) (a D : ℤ), tr S = some T →
    AcceptL T.inst.N T.inst.Z a D →
    AcceptL S.inst.N S.inst.Z (back S (a, D)).1 (back S (a, D)).2

/-- 已证：列长（按出现次数）严降推出 μ 严降。 -/
theorem mu_lt_of_length_lt {S T : State} (h : T.inst.U.length < S.inst.U.length) :
    mu T < mu S := by
  unfold mu
  exact Prod.Lex.lt_iff.2 (Or.inl h)

/-- 已证：C19（G2）的尺度下降。父列长 m，b ≥ 2 个移动者中有 1 个随固定组进入子题，
    所以子列长 = m − b + 1，故 μ 严降。 -/
theorem c19_mu_dec {S T : State} {b : ℕ} (hb : 2 ≤ b)
    (hlen : T.inst.U.length + b = S.inst.U.length + 1) : mu T < mu S := by
  apply mu_lt_of_length_lt
  omega

theorem mu_wf : WellFounded (fun S T : State => mu S < mu T) :=
  InvImage.wf mu wellFounded_lt

/-- C23 父列的具体建列：f 个固定行（各乘 d）接 w 个移动行。 -/
def c23Parent (d : ℕ) (X W : List ℕ) : List ℕ := X.map (fun x => d * x) ++ W

/-- C23 子列的具体建列：f 个固定行（除过 d 的 X）接 h 个附加行（Hs，h ∈ {0, 1}）。 -/
def c23Child (X Hs : List ℕ) : List ℕ := X ++ Hs

/-- 已证：w ≥ 3、h ≤ 1 时，子长至少比父长少二。 -/
theorem c23_len (d : ℕ) (X W Hs : List ℕ) (hw : 3 ≤ W.length) (hh : Hs.length ≤ 1) :
    (c23Child X Hs).length + 2 ≤ (c23Parent d X W).length := by
  simp only [c23Child, c23Parent, List.length_append, List.length_map]
  omega

/-- 已证：C23 的 μ 严降，由具体建列推出。 -/
theorem c23_mu_dec {S T : State} (d : ℕ) (X W Hs : List ℕ)
    (hw : 3 ≤ W.length) (hh : Hs.length ≤ 1)
    (hS : S.inst.U = c23Parent d X W) (hT : T.inst.U = c23Child X Hs) : mu T < mu S := by
  apply mu_lt_of_length_lt
  have h2 := c23_len d X W Hs hw hh
  rw [hS, hT]
  omega

/-- C19 父列的具体建列：固定行（各乘 d）接移动组 W。 -/
def c19Parent (d : ℕ) (X W : List ℕ) : List ℕ := X.map (fun x => d * x) ++ W

/-- C19 子列的具体建列：固定行除 d 后附上一位未除的移动者 v（列表追加，保留重复）。 -/
def c19Child (X : List ℕ) (v : ℕ) : List ℕ := X ++ [v]

/-- 已证：C19 的实际建列长度等式：子长 + |W| = 父长 + 1。 -/
theorem c19_len (d : ℕ) (X W : List ℕ) (v : ℕ) :
    (c19Child X v).length + W.length = (c19Parent d X W).length + 1 := by
  simp only [c19Child, c19Parent, List.length_append, List.length_map, List.length_singleton]
  omega

/-- 已证：由 C19 的具体建列与 |W| ≥ 2 推出 μ 严降（接 c19_mu_dec）。 -/
theorem c19_mu_dec_of_build {S T : State} (d : ℕ) (X W : List ℕ) (v : ℕ)
    (hb : 2 ≤ W.length) (hS : S.inst.U = c19Parent d X W) (hT : T.inst.U = c19Child X v) :
    mu T < mu S := by
  apply c19_mu_dec hb
  rw [hS, hT]
  exact c19_len d X W v

/-! ### R32 · 实际输入顺序 ↔ 固定在前、移动在后（A00 R31 中段裁定 §2 指出的缺口） -/

/-- 按实际顺序取出被 d 整除的行（固定行），保持原相对次序与重复。 -/
def fixPart (d : ℕ) : List ℕ → List ℕ
  | [] => []
  | u :: us => if u % d = 0 then u :: fixPart d us else fixPart d us

/-- 按实际顺序取出不被 d 整除的行（移动行），保持原相对次序与重复。 -/
def movPart (d : ℕ) : List ℕ → List ℕ
  | [] => []
  | u :: us => if u % d = 0 then movPart d us else u :: movPart d us

theorem fixPart_cons_pos (d u : ℕ) (us : List ℕ) (h : u % d = 0) :
    fixPart d (u :: us) = u :: fixPart d us := by
  simp [fixPart, h]

theorem fixPart_cons_neg (d u : ℕ) (us : List ℕ) (h : ¬ u % d = 0) :
    fixPart d (u :: us) = fixPart d us := by
  simp [fixPart, h]

theorem movPart_cons_pos (d u : ℕ) (us : List ℕ) (h : u % d = 0) :
    movPart d (u :: us) = movPart d us := by
  simp [movPart, h]

theorem movPart_cons_neg (d u : ℕ) (us : List ℕ) (h : ¬ u % d = 0) :
    movPart d (u :: us) = u :: movPart d us := by
  simp [movPart, h]

/-- 已证：实际顺序 ↔ 固定在前、移动在后：两组拼接是原列的置换。 -/
theorem split_perm (d : ℕ) (U : List ℕ) : (fixPart d U ++ movPart d U).Perm U := by
  induction U with
  | nil => exact List.Perm.nil
  | cons u us ih =>
    by_cases h : u % d = 0
    · rw [fixPart_cons_pos d u us h, movPart_cons_pos d u us h, List.cons_append]
      exact List.Perm.cons u ih
    · rw [fixPart_cons_neg d u us h, movPart_cons_neg d u us h]
      exact List.perm_middle.trans (List.Perm.cons u ih)

/-- 已证：固定行在原列中保持相对次序（D10 记录的 fixed 索引递增）。 -/
theorem fixPart_sublist (d : ℕ) (U : List ℕ) : (fixPart d U).Sublist U := by
  induction U with
  | nil => exact List.Sublist.slnil
  | cons u us ih =>
    by_cases h : u % d = 0
    · rw [fixPart_cons_pos d u us h]
      exact List.Sublist.cons₂ u ih
    · rw [fixPart_cons_neg d u us h]
      exact List.Sublist.cons u ih

/-- 已证：移动行在原列中保持相对次序。 -/
theorem movPart_sublist (d : ℕ) (U : List ℕ) : (movPart d U).Sublist U := by
  induction U with
  | nil => exact List.Sublist.slnil
  | cons u us ih =>
    by_cases h : u % d = 0
    · rw [movPart_cons_pos d u us h]
      exact List.Sublist.cons u ih
    · rw [movPart_cons_neg d u us h]
      exact List.Sublist.cons₂ u ih

/-- 已证：固定行先除 d、再乘 d，还原为原固定行。 -/
theorem fix_map (d : ℕ) (U : List ℕ) :
    ((fixPart d U).map (fun u => u / d)).map (fun x => d * x) = fixPart d U := by
  induction U with
  | nil => simp [fixPart]
  | cons u us ih =>
    by_cases h : u % d = 0
    · rw [fixPart_cons_pos d u us h]
      simp only [List.map_cons, ih, Nat.mul_div_cancel' (Nat.dvd_of_mod_eq_zero h)]
    · rw [fixPart_cons_neg d u us h]
      exact ih

/-- 已证：由实际输入按 d 分组后的 c23Parent 建列是原列的置换。 -/
theorem parent_perm (d : ℕ) (U : List ℕ) :
    (c23Parent d ((fixPart d U).map (fun u => u / d)) (movPart d U)).Perm U := by
  unfold c23Parent
  rw [fix_map d U]
  exact split_perm d U

/-- 已证：建列与实际输入等长。 -/
theorem parent_len (d : ℕ) (U : List ℕ) :
    (c23Parent d ((fixPart d U).map (fun u => u / d)) (movPart d U)).length = U.length :=
  (parent_perm d U).length_eq

/-- C19 与 C23 的父列建列同式。 -/
theorem c19Parent_eq (d : ℕ) (X W : List ℕ) : c19Parent d X W = c23Parent d X W := rfl

/-- 已证：自然数列的和是置换不变量。 -/
theorem sum_perm {l₁ l₂ : List ℕ} (h : l₁.Perm l₂) : l₁.sum = l₂.sum := by
  induction h with
  | nil => rfl
  | cons x _ ih => simp only [List.sum_cons]; omega
  | swap x y l => simp only [List.sum_cons]; omega
  | trans _ _ ih₁ ih₂ => exact ih₁.trans ih₂

/-- 已证：μ 与列的次序无关（列长、Σ位长按出现次数计，均为置换不变量）。 -/
theorem mu_eq_of_perm {S T : State} (h : T.inst.U.Perm S.inst.U)
    (hs : T.stage = S.stage) (hc : T.credit = S.credit) : mu T = mu S := by
  unfold mu
  rw [h.length_eq, sum_perm (List.Perm.map Nat.size h), hs, hc]

/-- 已证：C23 在实际输入顺序上的 μ 严降。固定行 = 原列中被 d 整除的行（按原序），
    移动行 = 其余；只需移动行至少三条、附加行至多一条。不假设父列已排成「固定在前」。 -/
theorem c23_mu_dec_actual {S T : State} (d : ℕ) (Hs : List ℕ)
    (hw : 3 ≤ (movPart d S.inst.U).length) (hh : Hs.length ≤ 1)
    (hT : T.inst.U = c23Child ((fixPart d S.inst.U).map (fun u => u / d)) Hs) :
    mu T < mu S := by
  apply mu_lt_of_length_lt
  have h1 := c23_len d ((fixPart d S.inst.U).map (fun u => u / d)) (movPart d S.inst.U) Hs hw hh
  have h2 := parent_len d S.inst.U
  rw [hT]
  omega

/-- 已证：C19 在实际输入顺序上的 μ 严降（子列 = 固定行除 d 后附一位移动者 v）。 -/
theorem c19_mu_dec_actual {S T : State} (d : ℕ) (v : ℕ)
    (hb : 2 ≤ (movPart d S.inst.U).length)
    (hT : T.inst.U = c19Child ((fixPart d S.inst.U).map (fun u => u / d)) v) :
    mu T < mu S := by
  apply c19_mu_dec hb
  have h1 := c19_len d ((fixPart d S.inst.U).map (fun u => u / d)) (movPart d S.inst.U) v
  have h2 := parent_len d S.inst.U
  rw [c19Parent_eq] at h1
  rw [hT]
  omega

end TFN
