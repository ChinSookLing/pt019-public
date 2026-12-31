/-
PT-019 TF-N · R36 · Lean 4 骨架 v8 · A02 Opus（共用定义 v1 冻结版 23d79583…）
v8 = v7（A03 以 Lean 4.16 编译 rc=0，SHA-256 d2379340…）原样，只在 end TFN 之前追加 R36 段：
· scaleLift：正规化搬回（D2 的 ScaleLift）——若 a/D 对列 v 合格，则 a/(g·D) 对列 g·v 合格（g > 0）。
  经 v6 的 acceptL_iff_safeL 转到实数，再用 (g·x)·(a/(g·D)) = x·(a/D)。
· scaleLift_iff：上式反向亦成立（同一等式），即搬回不改合格性。
六个窄 import 不变；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
以下为 v7 原注：
PT-019 TF-N · R35 · Lean 4 骨架 v7 · A02 Opus（共用定义 v1 冻结版 23d79583…）
v7 = v6（A03 以 Lean 4.16 编译 rc=0，SHA-256 9f874617…）仅两处改动：
· accept_row_iff 中 div_le_div_iff → div_le_div_iff₀（消除弃用警告，陈述与证明不变）；
· 末尾追加 R35 次要段「有限并集引理」：anyBad、filter_len_le_of_imp、filter_anyBad_le、vote_lift_list。
  该段只用 List/Bool/ℕ，不引入 Finset；若因库名不合编译失败，可整段删去，不影响其余定理。
六个窄 import 不变；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
以下为 v6 原注：
PT-019 TF-N · R34 · Lean 4 骨架 v6 · A02 Opus（共用定义 v1 冻结版 23d79583…）
v6 = v5（A03 编译版，SHA-256 220b6fdb…）原样，只在 end TFN 之前追加 R34 段：
· fract_mul_div：x·(a/D) 的小数部分 = ((a·x) mod D)/D（x ∈ ℤ 可负，Int.emod 最小非负余数）；
· accept_row_iff：单行整数验收 ⇔ 实数圆距 ≥ 1/N（N ≥ 1、0 < a < D；两边等号都保留）；
· acceptL_iff_safeL：列表层 AcceptL ⇔ SafeL（对接 v1 起的类型）；
· acceptSound_holds：v1 以来作为显式假设的 AcceptSound 现为定理（N = 0 时由 D > 0 推出列空）；
· inst_accept_iff：内部实例（ℕ 速度经 Inst.Z 转 ℤ）上的同一等价。
六个窄 import 不变；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
以下为 v5 原注：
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

/-! ### R34 · 单行整数验收 ⇔ 实数圆距（D3 两种写法等价） -/

/-- 已证：0 < D 时，x·(a/D) 的小数部分等于 ((a·x) mod D)/D。x 为任意整数（含负）。 -/
theorem fract_mul_div (x a D : ℤ) (hD : 0 < D) :
    Int.fract ((x : ℝ) * ((a : ℝ) / (D : ℝ))) = (((a * x) % D : ℤ) : ℝ) / (D : ℝ) := by
  have hDR : (0 : ℝ) < (D : ℝ) := by exact_mod_cast hD
  have hDne : (D : ℝ) ≠ 0 := ne_of_gt hDR
  have hr0 : 0 ≤ (a * x) % D := Int.emod_nonneg _ hD.ne'
  have hr1 : (a * x) % D < D := Int.emod_lt_of_pos _ hD
  have hR : (D : ℝ) * (((a * x) / D : ℤ) : ℝ) + (((a * x) % D : ℤ) : ℝ) = (a : ℝ) * (x : ℝ) := by
    have h := Int.ediv_add_emod (a * x) D
    have h2 : (((D * ((a * x) / D) + (a * x) % D : ℤ)) : ℝ) = ((a * x : ℤ) : ℝ) := by rw [h]
    push_cast at h2
    linarith
  rw [Int.fract_eq_iff]
  refine ⟨div_nonneg (by exact_mod_cast hr0) hDR.le, (div_lt_one hDR).2 (by exact_mod_cast hr1),
    (a * x) / D, ?_⟩
  rw [show (x : ℝ) * ((a : ℝ) / (D : ℝ)) - (((a * x) % D : ℤ) : ℝ) / (D : ℝ)
      = ((a : ℝ) * (x : ℝ) - (((a * x) % D : ℤ) : ℝ)) / (D : ℝ) by ring]
  rw [div_eq_iff hDne]
  linarith

/-- 已证（R34 首选引理）：单行整数验收 ⇔ 实数圆距不小于 1/N。
    x 为任意整数（负速度直接适用），0 < a < D，N ≥ 1；两边都是「≥」，等号保留。 -/
theorem accept_row_iff (N : ℕ) (hN : 0 < N) (x a D : ℤ) (ha : 0 < a) (haD : a < D) :
    D ≤ (N : ℤ) * min ((a * x) % D) (D - (a * x) % D) ↔
      (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * ((a : ℝ) / (D : ℝ))) := by
  have hD : 0 < D := lt_trans ha haD
  have hDR : (0 : ℝ) < (D : ℝ) := by exact_mod_cast hD
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  have e : cdist ((x : ℝ) * ((a : ℝ) / (D : ℝ)))
      = ((min ((a * x) % D) (D - (a * x) % D) : ℤ) : ℝ) / (D : ℝ) := by
    unfold cdist
    rw [fract_mul_div x a D hD, Int.cast_min, Int.cast_sub, ← min_div_div_right hDR.le,
      sub_div, div_self (ne_of_gt hDR)]
  rw [e, div_le_div_iff₀ hNR hDR]
  constructor
  · intro h
    have h2 : ((D : ℤ) : ℝ) ≤ (((N : ℤ) * min ((a * x) % D) (D - (a * x) % D) : ℤ) : ℝ) := by
      exact_mod_cast h
    push_cast at h2 ⊢
    linarith
  · intro h
    have h2 : ((D : ℤ) : ℝ) ≤ (((N : ℤ) * min ((a * x) % D) (D - (a * x) % D) : ℤ) : ℝ) := by
      push_cast at h ⊢
      linarith
    exact_mod_cast h2

/-- 已证：列表层整数验收 ⇔ 实数 Safe（0 < a < D）。逐行套用 accept_row_iff。 -/
theorem acceptL_iff_safeL (N : ℕ) (hN : 0 < N) (v : List ℤ) (a D : ℤ) (ha : 0 < a) (haD : a < D) :
    AcceptL N v a D ↔ SafeL N v ((a : ℝ) / (D : ℝ)) := by
  have hD : 0 < D := lt_trans ha haD
  have hDR : (0 : ℝ) < (D : ℝ) := by exact_mod_cast hD
  constructor
  · rintro ⟨-, -, h⟩
    refine ⟨div_pos (by exact_mod_cast ha) hDR, (div_lt_one hDR).2 (by exact_mod_cast haD), ?_⟩
    intro x hx
    exact (accept_row_iff N hN x a D ha haD).1 (h x hx)
  · rintro ⟨-, -, h⟩
    exact ⟨ha, haD, fun x hx => (accept_row_iff N hN x a D ha haD).2 (h x hx)⟩

/-- 已证：v1 以来作为显式假设的 AcceptSound 现为定理。 -/
theorem acceptSound_holds : AcceptSound := by
  intro N v a D hA
  rcases Nat.eq_zero_or_pos N with h0 | hN
  · subst h0
    obtain ⟨ha, haD, hx⟩ := hA
    have hD : 0 < D := lt_trans ha haD
    have hDR : (0 : ℝ) < (D : ℝ) := by exact_mod_cast hD
    refine ⟨div_pos (by exact_mod_cast ha) hDR, (div_lt_one hDR).2 (by exact_mod_cast haD), ?_⟩
    intro x hxv
    exfalso
    have h1 := hx x hxv
    simp at h1
    omega
  · exact (acceptL_iff_safeL N hN v a D hA.1 hA.2.1).1 hA

/-- 已证：内部实例（ℕ 速度经 Inst.Z 转 ℤ）上的同一等价；门槛 J.N ≥ 2。 -/
theorem inst_accept_iff (J : Inst) (a D : ℤ) (ha : 0 < a) (haD : a < D) :
    AcceptL J.N J.Z a D ↔ SafeL J.N J.Z ((a : ℝ) / (D : ℝ)) :=
  acceptL_iff_safeL J.N (lt_of_lt_of_le (by norm_num) J.two_le) J.Z a D ha haD

/-! ### R35 · 有限并集引理（vote_lift 的计数核心，次要） -/

/-- 「列中有某个否决谓词为真」。 -/
def anyBad (Ps : List (ℕ → Bool)) (k : ℕ) : Bool := Ps.any (fun P => P k)

theorem anyBad_cons (P : ℕ → Bool) (Ps : List (ℕ → Bool)) (k : ℕ) :
    anyBad (P :: Ps) k = (P k || anyBad Ps k) := rfl

/-- 已证：若 p 为真推出 q 或 r 为真，则在任意列上 p 的过滤长度 ≤ q、r 的过滤长度之和。 -/
theorem filter_len_le_of_imp (l : List ℕ) (p q r : ℕ → Bool)
    (h : ∀ k, p k = true → q k = true ∨ r k = true) :
    (l.filter p).length ≤ (l.filter q).length + (l.filter r).length := by
  induction l with
  | nil => simp
  | cons a l ih =>
    rw [List.filter_cons, List.filter_cons, List.filter_cons]
    by_cases hp : p a = true
    · rcases h a hp with hq | hr
      · by_cases hr : r a = true <;> simp [hp, hq, hr] <;> omega
      · by_cases hq : q a = true <;> simp [hp, hq, hr] <;> omega
    · by_cases hq : q a = true <;> by_cases hr : r a = true <;> simp [hp, hq, hr] <;> omega

/-- 已证：并集上界——「某谓词为真」的格数 ≤ 各谓词格数之和。 -/
theorem filter_anyBad_le (l : List ℕ) (Ps : List (ℕ → Bool)) :
    (l.filter (anyBad Ps)).length ≤ (Ps.map (fun P => (l.filter P).length)).sum := by
  induction Ps with
  | nil => simp [anyBad]
  | cons P Ps ih =>
    have h1 := filter_len_le_of_imp l (anyBad (P :: Ps)) P (anyBad Ps)
      (fun k hk => by rw [anyBad_cons, Bool.or_eq_true] at hk; exact hk)
    simp only [List.map_cons, List.sum_cons]
    omega

/-- 已证（vote_lift 的有限并集部分）：d 个候选格中，若各否决谓词的坏格数之和 < d，则有一格不被任何谓词否决。
    各行的票界（每个谓词的坏格数上界）另属各支的加强引理，不在此处。 -/
theorem vote_lift_list (d : ℕ) (Ps : List (ℕ → Bool))
    (h : (Ps.map (fun P => ((List.range d).filter P).length)).sum < d) :
    ∃ k, k < d ∧ ∀ P ∈ Ps, P k = false := by
  by_contra hc
  have hall : ∀ k ∈ List.range d, anyBad Ps k = true := by
    intro k hk
    have hk' : k < d := List.mem_range.1 hk
    by_contra hb
    apply hc
    refine ⟨k, hk', fun P hP => ?_⟩
    have hb' : anyBad Ps k = false := by simpa using hb
    unfold anyBad at hb'
    rw [List.any_eq_false] at hb'
    simpa using hb' P hP
  have hf : (List.range d).filter (anyBad Ps) = List.range d := List.filter_eq_self.2 hall
  have h2 := filter_anyBad_le (List.range d) Ps
  rw [hf, List.length_range] at h2
  omega

/-! ### R36 · 正规化搬回 ScaleLift（D2） -/

/-- 已证：(g·x)·(a/(g·D)) = x·(a/D)（g ≠ 0）。 -/
theorem scale_phase (x a D g : ℤ) (hg : (g : ℝ) ≠ 0) :
    (((g * x : ℤ)) : ℝ) * ((a : ℝ) / (((g * D : ℤ)) : ℝ)) = (x : ℝ) * ((a : ℝ) / (D : ℝ)) := by
  push_cast
  rw [show (g : ℝ) * (x : ℝ) * ((a : ℝ) / ((g : ℝ) * (D : ℝ)))
      = (x : ℝ) * ((g : ℝ) * (a : ℝ) / ((g : ℝ) * (D : ℝ))) by ring]
  rw [mul_div_mul_left (a : ℝ) (D : ℝ) hg]

/-- 已证（ScaleLift）：0 < g、N ≥ 1 时，AcceptL N v a D ⇔ AcceptL N (g·v) a (g·D)。
    正规化列上的证书 a/D 乘回公因数 g 后，对原列（逐行乘 g）仍合格；反之亦然。 -/
theorem scaleLift_iff (N : ℕ) (hN : 0 < N) (v : List ℤ) (a D g : ℤ) (hg : 0 < g)
    (ha : 0 < a) (haD : a < D) :
    AcceptL N v a D ↔ AcceptL N (v.map (fun x => g * x)) a (g * D) := by
  have hD : 0 < D := lt_trans ha haD
  have h1g : (1 : ℤ) ≤ g := by omega
  have hgD : a < g * D := lt_of_lt_of_le haD (le_mul_of_one_le_left hD.le h1g)
  have hgR : (g : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hg)
  rw [acceptL_iff_safeL N hN v a D ha haD, acceptL_iff_safeL N hN _ a (g * D) ha hgD]
  have hDR : (0 : ℝ) < (D : ℝ) := by exact_mod_cast hD
  have hgDR : (0 : ℝ) < ((g * D : ℤ) : ℝ) := by exact_mod_cast (mul_pos hg hD)
  constructor
  · rintro ⟨-, -, h⟩
    refine ⟨div_pos (by exact_mod_cast ha) hgDR, (div_lt_one hgDR).2 (by exact_mod_cast hgD), ?_⟩
    intro y hy
    obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hy
    show (1 : ℝ) / (N : ℝ) ≤ cdist ((((g * x : ℤ)) : ℝ) * ((a : ℝ) / (((g * D : ℤ)) : ℝ)))
    rw [scale_phase x a D g hgR]
    exact h x hx
  · rintro ⟨-, -, h⟩
    refine ⟨div_pos (by exact_mod_cast ha) hDR, (div_lt_one hDR).2 (by exact_mod_cast haD), ?_⟩
    intro x hx
    have := h (g * x) (List.mem_map.2 ⟨x, hx, rfl⟩)
    rw [scale_phase x a D g hgR] at this
    exact this

/-- 已证（ScaleLift，单向用法）：正规化列合格 ⇒ 原列合格。 -/
theorem scaleLift (N : ℕ) (hN : 0 < N) (v : List ℤ) (a D g : ℤ) (hg : 0 < g)
    (h : AcceptL N v a D) : AcceptL N (v.map (fun x => g * x)) a (g * D) :=
  (scaleLift_iff N hN v a D g hg h.1 h.2.1).1 h

end TFN
