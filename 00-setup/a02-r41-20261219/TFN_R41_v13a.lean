/-
PT-019 TF-N · R40 · Lean 4 骨架 v12 · A02 Opus（共用定义 v1 冻结版 23d79583…）
v12 = v11（A03 以 Lean 4.16 编译 rc=0，SHA-256 37822ca3…；A00 R39 签）原样，只在 end TFN 之前追加 R40 段「单次接回」：
· tfn_mul_div_self、tfn_inv_le_half、cdist_int_add_inv、cdist_int_sub_inv、cdist_lt_near：接触值与近整数小引理；
· move_left / move_right：单行在其闭弧内左移 d（x·d ≤ {x s} − 1/N）或右移 d（x·d ≤ 1 − 1/N − {x s}）仍安全，等号保留；
· reinsert_left / reinsert_right（实数）：其余行在 s 安全（门槛 1/N），e = xᵢ s − m；若对每行 x 有
    x·(e + 1/N) ≤ xᵢ·({x s} − 1/N)   [即 uᵢL ≥ e + 1/N，左]   或   x·(1/N − e) ≤ xᵢ·(1 − 1/N − {x s})   [右]，
  则 t′ = s ∓ (e ± 1/N)/xᵢ 对全列安全，且第 i 行恰好接触：cdist(xᵢ t′) = 1/N；
· reinsert_left_int / reinsert_right_int（带号整数）：s = a/D，r = (a·x) mod D，ε = xᵢ a − m D；
    左：x·(N ε + D) ≤ xᵢ·(N r − D) ∀x   ⇒ AcceptL N (xᵢ :: v) (N m − 1) (N xᵢ)；
    右：x·(D − N ε) ≤ xᵢ·(N (D − r) − D) ∀x ⇒ AcceptL N (xᵢ :: v) (N m + 1) (N xᵢ)；
  contact_left_int / contact_right_int：第 i 行整数余量恰为 0（N·min = N xᵢ）；
· blocked_left / blocked_right、reinsert_fail：若左右各有一行阻挡（上式严格反向）且 |e| < 1/N，
  则沿「其余行全程安全」的线段所能到达的任一 t，第 i 行都不安全——即两侧条件对含 s 的分量是充要的。
六个窄 import 不变；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
以下为 v11 原注：
PT-019 TF-N · R39 · Lean 4 骨架 v11 · A02 Opus（共用定义 v1 冻结版 23d79583…）
v11 = v10a（A03 以 Lean 4.16 编译 rc=0，SHA-256 7bcc4ec5…；A00 R38 签）原样，只在 end TFN 之前追加 R39 段：
（一）删列到整核点：
· dep_ker_point：第 i 列在其余列的有理张成内（清分母形式 D·A(eᵢ) = A c，c_i = 0，D ≠ 0）⇒ 整核有第 i 坐标非零的点；
· kerBasis_row_of_dep：再接 v10a 的 kerBasis_row ⇒ 整核基 U 的第 i 行非零。
  「删第 i 列不降秩 ⇔ 第 i 列在其余列的有理张成内」是线性代数一步，以可检验证书 (D, c) 代替（Python 侧精确生成）。
（二）命题 P 的末变量选择（有限域，整数表述，可检验）：
· len_le_one_of_eq、filter_len_le_one、sum_map_le_length：列表计数小引理；
· last_var_choice：p ≥ 2，若干一次式 b + a·y，每个 a 附 Bézout 证书 u·a + v·p = 1，式数 ≤ p − 2
  ⇒ 存在 y ∈ [1, p−1] 使每式都不被 p 整除（借 v7 已编译的 vote_lift_list 计数）；
· chainOK / chain_choice：按固定变量次序逐个选值，每步的式可依赖已选前缀（主元式交给其最后一个非零系数变量），
  每步满足上述两条 ⇒ 整条链可选，且每个变量取值在 [1, p−1]。
不用素数库：模 p 可逆性以 Bézout 证书作前提（p 为素数且 a ≢ 0 时证书存在，Python 侧给出）。
六个窄 import 不变；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
以下为 v10a 原注（v10a 仅在 v10 第 860 行补 change z () = 0）：
PT-019 TF-N · R38 · Lean 4 骨架 v10 · A02 Opus（共用定义 v1 冻结版 23d79583…）
v10 = v9（A03 以 Lean 4.16 编译 rc=0，SHA-256 638e701c…；A00 R37 签）原样，只在 end TFN 之前追加 R38 段
「整核基的模 p 单射」（A₄ §1、S4 所用）：
· LinZ：ℤ 值向量之间的映射对整数倍与减法线性（逐坐标陈述；矩阵乘向量满足之）；
· IsKerBasis A U：U 的像在 A 的整核内、整核任一整点可由 U 的整系数表示（span）、U 单射（列独立，inj）；
· ker_div：p ≠ 0 时 A(p·w) = 0 ⇒ A w = 0（整核对除以 p 封闭）；
· kerBasis_dvd：U z 各坐标皆被 p 整除 ⇒ z 各坐标皆被 p 整除（p ≠ 0 任意整数，素数为特例）；
· kerBasis_modp_ne：z 某坐标模 p 非零 ⇒ U z 某坐标模 p 非零（U 模 p 列满秩）；
· kerBasis_modp_inj：U z ≡ U z′ (mod p) ⇒ z ≡ z′ (mod p)（模 p 单射）；
· kerBasis_row：若整核中有第 i 坐标非零的点，则 U 的第 i 行非零（全支撑来源）；
· span_needed：去掉 span 前提时结论可失败（A = x₀ − x₁，U z = (2z, 2z)，p = 2）。
不引入 Finset/Matrix；六个窄 import 不变；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
注：A03 报 v9 第 708 行一则写法警告，应为 `push_cast <;> ring` 中 ring 未执行；为保持已签正文逐字节不变，v10 不改该行。
以下为 v9 原注：
PT-019 TF-N · R37 · Lean 4 骨架 v9 · A02 Opus（共用定义 v1 冻结版 23d79583…）
v9 = v8（A03 以 Lean 4.16 编译 rc=0，SHA-256 b5838782…）原样，只在 end TFN 之前追加 R37 段：
· exists_max_of_ne_nil：非空列表上任意实值函数取到最大（自证，按列表结构归纳，不引 Finset）；
· arcLeft：单行闭弧左端 L_x(t) = (⌊x·t⌋ + 1/N)/x；
· arc_form：(k + 1/N)/x = (N·k + 1)/(N·x)；
· arc_row：x > 0、t 安全时，s ∈ [L_x(t), t] 对该行仍安全（两侧等号保留）；
· closed_arc_endpoint（R34 闭弧左端引理）：正速度非空列若有安全时间，则某 (N·k+1)/(N·x0) 安全，k ≥ 0；
· closed_arc_endpoint_int：同一结论的整数验收版，另给 k < x0（候选集有限）；
· endpoint_iff：存在安全时间 ⇔ 有限候选集 {(N·k+1)/(N·x0) : x0 ∈ v, 0 ≤ k < x0} 中有整数验收通过者。
六个窄 import 不变；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
以下为 v8 原注：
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

/-! ### R37 · 闭弧左端引理（Closed-Arc Endpoint Lemma） -/

/-- 已证：非空列表上任意实值函数取到最大值。 -/
theorem exists_max_of_ne_nil {α : Type} (f : α → ℝ) :
    ∀ (l : List α), l ≠ [] → ∃ a ∈ l, ∀ b ∈ l, f b ≤ f a
  | [], h => absurd rfl h
  | [a], _ => ⟨a, List.mem_cons.2 (Or.inl rfl), fun b hb => by
      rw [List.mem_singleton.1 hb]⟩
  | a :: b :: l, _ => by
      obtain ⟨c, hc, hmax⟩ := exists_max_of_ne_nil f (b :: l) (List.cons_ne_nil b l)
      by_cases hac : f c ≤ f a
      · refine ⟨a, List.mem_cons.2 (Or.inl rfl), ?_⟩
        intro d hd
        rcases List.mem_cons.1 hd with rfl | hd'
        · exact le_refl _
        · exact le_trans (hmax d hd') hac
      · refine ⟨c, List.mem_cons.2 (Or.inr hc), ?_⟩
        intro d hd
        rcases List.mem_cons.1 hd with rfl | hd'
        · exact le_of_lt (lt_of_not_le hac)
        · exact hmax d hd'

/-- 单行闭弧左端：L_x(t) = (⌊x·t⌋ + 1/N)/x。 -/
noncomputable def arcLeft (N : ℕ) (t : ℝ) (x : ℤ) : ℝ :=
  (((⌊(x : ℝ) * t⌋ : ℤ) : ℝ) + 1 / (N : ℝ)) / (x : ℝ)

/-- 已证：(k + 1/N)/x = (N·k + 1)/(N·x)。 -/
theorem arc_form (k N x : ℝ) (hN : N ≠ 0) (hx : x ≠ 0) :
    (k + 1 / N) / x = (N * k + 1) / (N * x) := by
  rw [div_eq_div_iff hx (mul_ne_zero hN hx)]
  have h1 : 1 / N * N = 1 := one_div_mul_cancel hN
  calc (k + 1 / N) * (N * x) = N * k * x + (1 / N * N) * x := by ring
    _ = (N * k + 1) * x := by rw [h1]; ring

/-- 已证（单行）：x > 0，t > 0 且该行在 t 安全；则 [L_x(t), t] 内每个 s 对该行安全。
    理由：x·s 落在 [⌊x·t⌋ + 1/N, x·t] ⊂ [⌊x·t⌋, ⌊x·t⌋ + 1)，小数部分不小于 1/N，
    且 1 − 小数部分 不小于 1 − frac(x·t) ≥ 1/N。 -/
theorem arc_row (N : ℕ) (hN : 0 < N) (x : ℤ) (hx : 0 < x) (t s : ℝ)
    (hd : (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * t))
    (hs1 : arcLeft N t x ≤ s) (hs2 : s ≤ t) :
    (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * s) := by
  have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hx
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  have hinv : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 hNR
  unfold cdist at hd ⊢
  have hf : Int.fract ((x : ℝ) * t) = (x : ℝ) * t - ((⌊(x : ℝ) * t⌋ : ℤ) : ℝ) := rfl
  rw [hf] at hd
  have hd2 : (1 : ℝ) / (N : ℝ) ≤ 1 - ((x : ℝ) * t - ((⌊(x : ℝ) * t⌋ : ℤ) : ℝ)) :=
    le_trans hd (min_le_right _ _)
  have hA : ((⌊(x : ℝ) * t⌋ : ℤ) : ℝ) + 1 / (N : ℝ) ≤ (x : ℝ) * s := by
    unfold arcLeft at hs1
    rw [div_le_iff₀ hxR, mul_comm s] at hs1
    exact hs1
  have hB : (x : ℝ) * s ≤ (x : ℝ) * t := mul_le_mul_of_nonneg_left hs2 hxR.le
  have hC : (x : ℝ) * t < ((⌊(x : ℝ) * t⌋ : ℤ) : ℝ) + 1 := Int.lt_floor_add_one _
  have hfl : ⌊(x : ℝ) * s⌋ = ⌊(x : ℝ) * t⌋ :=
    Int.floor_eq_iff.2 ⟨by linarith, by linarith⟩
  have hfs : Int.fract ((x : ℝ) * s) = (x : ℝ) * s - ((⌊(x : ℝ) * t⌋ : ℤ) : ℝ) := by
    show (x : ℝ) * s - ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) = _
    rw [hfl]
  rw [hfs]
  exact le_min (by linarith) (by linarith)

/-- 已证（R34 闭弧左端引理，Lean 版）：N ≥ 1，v 非空且各项为正。
    若 t 安全，则取 t* = max_x L_x(t)（某行 x0 取到），t* 安全且
    t* = (N·k + 1)/(N·x0)，k = ⌊x0·t⌋ ≥ 0。 -/
theorem closed_arc_endpoint (N : ℕ) (hN : 0 < N) (v : List ℤ) (hv : v ≠ [])
    (hpos : ∀ x ∈ v, 0 < x) (t : ℝ) (ht : SafeL N v t) :
    ∃ x0 ∈ v, ∃ k : ℤ, 0 ≤ k ∧
      SafeL N v (((N : ℝ) * (k : ℝ) + 1) / ((N : ℝ) * (x0 : ℝ))) := by
  obtain ⟨ht0, ht1, hrow⟩ := ht
  obtain ⟨x0, hx0, hmax⟩ := exists_max_of_ne_nil (arcLeft N t) v hv
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  have hle : ∀ x ∈ v, arcLeft N t x ≤ t := by
    intro x hx
    have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hpos x hx
    have hd := hrow x hx
    unfold cdist at hd
    have h1 : (1 : ℝ) / (N : ℝ) ≤ Int.fract ((x : ℝ) * t) := le_trans hd (min_le_left _ _)
    have hf : Int.fract ((x : ℝ) * t) = (x : ℝ) * t - ((⌊(x : ℝ) * t⌋ : ℤ) : ℝ) := rfl
    rw [hf] at h1
    unfold arcLeft
    rw [div_le_iff₀ hxR]
    linarith
  have hx0R : (0 : ℝ) < (x0 : ℝ) := by exact_mod_cast hpos x0 hx0
  have hk : 0 ≤ ⌊(x0 : ℝ) * t⌋ := Int.floor_nonneg.2 (mul_pos hx0R ht0).le
  have hpos' : 0 < arcLeft N t x0 := by
    unfold arcLeft
    apply div_pos _ hx0R
    have e1 : (0 : ℝ) ≤ ((⌊(x0 : ℝ) * t⌋ : ℤ) : ℝ) := by exact_mod_cast hk
    have e2 : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 hNR
    linarith
  have he : arcLeft N t x0
      = ((N : ℝ) * ((⌊(x0 : ℝ) * t⌋ : ℤ) : ℝ) + 1) / ((N : ℝ) * (x0 : ℝ)) := by
    unfold arcLeft
    exact arc_form _ _ _ (ne_of_gt hNR) (ne_of_gt hx0R)
  refine ⟨x0, hx0, ⌊(x0 : ℝ) * t⌋, hk, ?_⟩
  rw [← he]
  refine ⟨hpos', lt_of_le_of_lt (hle x0 hx0) ht1, ?_⟩
  intro x hx
  exact arc_row N hN x (hpos x hx) t _ (hrow x hx) (hmax x hx) (hle x0 hx0)

/-- 已证（整数验收版）：同上前提，则有 x0 ∈ v、0 ≤ k < x0，
    使 AcceptL N v (N·k + 1) (N·x0)。候选集因此有限：Σ_{x0 ∈ v} x0 个。 -/
theorem closed_arc_endpoint_int (N : ℕ) (hN : 0 < N) (v : List ℤ) (hv : v ≠ [])
    (hpos : ∀ x ∈ v, 0 < x) (t : ℝ) (ht : SafeL N v t) :
    ∃ x0 ∈ v, ∃ k : ℤ, 0 ≤ k ∧ k < x0 ∧
      AcceptL N v ((N : ℤ) * k + 1) ((N : ℤ) * x0) := by
  obtain ⟨x0, hx0, k, hk, hs⟩ := closed_arc_endpoint N hN v hv hpos t ht
  have hNz : (0 : ℤ) < (N : ℤ) := by exact_mod_cast hN
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  have hx0R : (0 : ℝ) < (x0 : ℝ) := by exact_mod_cast hpos x0 hx0
  have ha : 0 < (N : ℤ) * k + 1 := by linarith [mul_nonneg hNz.le hk]
  have hcast : ((((N : ℤ) * k + 1 : ℤ)) : ℝ) / ((((N : ℤ) * x0 : ℤ)) : ℝ)
      = ((N : ℝ) * (k : ℝ) + 1) / ((N : ℝ) * (x0 : ℝ)) := by
    push_cast <;> ring
  have haD : (N : ℤ) * k + 1 < (N : ℤ) * x0 := by
    have h1 := hs.2.1
    have hden : (0 : ℝ) < (N : ℝ) * (x0 : ℝ) := mul_pos hNR hx0R
    rw [div_lt_one hden] at h1
    have h2 : ((((N : ℤ) * k + 1 : ℤ)) : ℝ) < ((((N : ℤ) * x0 : ℤ)) : ℝ) := by
      push_cast
      linarith
    exact_mod_cast h2
  have hkx : k < x0 := by
    have h3 : (N : ℤ) * k < (N : ℤ) * x0 := by linarith
    exact lt_of_mul_lt_mul_left h3 hNz.le
  refine ⟨x0, hx0, k, hk, hkx, ?_⟩
  rw [acceptL_iff_safeL N hN v _ _ ha haD, hcast]
  exact hs

/-- 已证：正速度非空列上，存在安全时间 ⇔ 有限候选集中有整数验收通过者。
    反向由 acceptSound_holds（v6 定理）给出。 -/
theorem endpoint_iff (N : ℕ) (hN : 0 < N) (v : List ℤ) (hv : v ≠ [])
    (hpos : ∀ x ∈ v, 0 < x) :
    (∃ t : ℝ, SafeL N v t) ↔
      ∃ x0 ∈ v, ∃ k : ℤ, 0 ≤ k ∧ k < x0 ∧
        AcceptL N v ((N : ℤ) * k + 1) ((N : ℤ) * x0) := by
  constructor
  · rintro ⟨t, ht⟩
    exact closed_arc_endpoint_int N hN v hv hpos t ht
  · rintro ⟨x0, -, k, -, -, hA⟩
    exact ⟨_, acceptSound_holds N v _ _ hA⟩

/-! ### R38 · 整核基的模 p 单射（Kernel-basis mod-p injectivity） -/

/-- ℤ 值向量间映射的线性（逐坐标）：整数倍与减法。矩阵乘向量 `fun w i => ∑ j, M i j * w j` 满足之。 -/
structure LinZ {ι μ : Type} (f : (ι → ℤ) → (μ → ℤ)) : Prop where
  smul : ∀ (c : ℤ) (w : ι → ℤ) (i : μ), f (fun j => c * w j) i = c * f w i
  sub : ∀ (w w' : ι → ℤ) (i : μ), f (fun j => w j - w' j) i = f w i - f w' i

/-- U 是 A 的整核基（saturated kernel basis）：
    ker：U 的像在整核内；span：整核任一整点可由 U 的整系数表示；inj：列独立（U 单射）。 -/
structure IsKerBasis {ι κ μ : Type} (A : (ι → ℤ) → (μ → ℤ)) (U : (κ → ℤ) → (ι → ℤ)) : Prop where
  linA : LinZ A
  linU : LinZ U
  ker : ∀ (z : κ → ℤ) (i : μ), A (U z) i = 0
  span : ∀ w : ι → ℤ, (∀ i, A w i = 0) → ∃ z : κ → ℤ, ∀ i, U z i = w i
  inj : ∀ z : κ → ℤ, (∀ i, U z i = 0) → ∀ j, z j = 0

/-- 已证：整核对除以非零整数封闭：A(p·w) = 0 ⇒ A w = 0。 -/
theorem ker_div {ι μ : Type} (A : (ι → ℤ) → (μ → ℤ)) (hA : LinZ A) {p : ℤ} (hp : p ≠ 0)
    {w : ι → ℤ} (h : ∀ i, A (fun j => p * w j) i = 0) : ∀ i, A w i = 0 := by
  intro i
  have h1 : p * A w i = 0 := by
    rw [← hA.smul p w i]
    exact h i
  rcases mul_eq_zero.1 h1 with h0 | h0
  · exact absurd h0 hp
  · exact h0

/-- 已证（核心引理）：U 为 A 的整核基，p ≠ 0。若 U z 的每个坐标都被 p 整除，则 z 的每个坐标都被 p 整除。
    证明：w = U z / p 仍在整核（ker_div），由 span 得 w = U z′；U(z − p·z′) = 0，由 inj 得 z = p·z′。 -/
theorem kerBasis_dvd {ι κ μ : Type} {A : (ι → ℤ) → (μ → ℤ)} {U : (κ → ℤ) → (ι → ℤ)}
    (hB : IsKerBasis A U) {p : ℤ} (hp : p ≠ 0) (z : κ → ℤ) (hz : ∀ i, p ∣ U z i) :
    ∀ j, p ∣ z j := by
  have hz2 : ∀ i, ∃ c : ℤ, U z i = p * c := fun i => hz i
  obtain ⟨w, hw⟩ : ∃ w : ι → ℤ, ∀ i, U z i = p * w i :=
    ⟨fun i => Classical.choose (hz2 i), fun i => Classical.choose_spec (hz2 i)⟩
  have hAw : ∀ i, A w i = 0 := by
    apply ker_div A hB.linA hp
    intro i
    have e : (fun j => p * w j) = U z := by
      funext j
      exact (hw j).symm
    rw [e]
    exact hB.ker z i
  obtain ⟨z', hz'⟩ := hB.span w hAw
  have h0 : ∀ i, U (fun j => z j - p * z' j) i = 0 := by
    intro i
    have e1 : U (fun j => z j - p * z' j) i = U z i - U (fun j => p * z' j) i :=
      hB.linU.sub z (fun j => p * z' j) i
    rw [e1, hB.linU.smul p z' i, hz' i, hw i]
    exact sub_self _
  have hzero := hB.inj _ h0
  intro j
  have hj : z j - p * z' j = 0 := hzero j
  exact ⟨z' j, by linarith⟩

/-- 已证：U 模 p 列满秩——z 某坐标不被 p 整除 ⇒ U z 某坐标不被 p 整除。 -/
theorem kerBasis_modp_ne {ι κ μ : Type} {A : (ι → ℤ) → (μ → ℤ)} {U : (κ → ℤ) → (ι → ℤ)}
    (hB : IsKerBasis A U) {p : ℤ} (hp : p ≠ 0) (z : κ → ℤ) (j0 : κ) (hj : ¬ p ∣ z j0) :
    ∃ i, ¬ p ∣ U z i := by
  by_contra hcon
  apply hj
  apply kerBasis_dvd hB hp z _ j0
  intro i
  by_contra hi
  exact hcon ⟨i, hi⟩

/-- 已证：模 p 单射——U z ≡ U z′ (mod p) 逐坐标 ⇒ z ≡ z′ (mod p) 逐坐标。 -/
theorem kerBasis_modp_inj {ι κ μ : Type} {A : (ι → ℤ) → (μ → ℤ)} {U : (κ → ℤ) → (ι → ℤ)}
    (hB : IsKerBasis A U) {p : ℤ} (hp : p ≠ 0) (z z' : κ → ℤ)
    (h : ∀ i, p ∣ U z i - U z' i) : ∀ j, p ∣ z j - z' j := by
  have h2 : ∀ i, p ∣ U (fun j => z j - z' j) i := by
    intro i
    rw [hB.linU.sub z z' i]
    exact h i
  exact kerBasis_dvd hB hp _ h2

/-- 已证：若整核中有第 i 坐标非零的整点 w，则有 z 使 (U z)_i ≠ 0（U 第 i 行非零）。
    A 删第 i 列不降秩时，清分母即得这样的 w（该步为线性代数，未在此形式化）。 -/
theorem kerBasis_row {ι κ μ : Type} {A : (ι → ℤ) → (μ → ℤ)} {U : (κ → ℤ) → (ι → ℤ)}
    (hB : IsKerBasis A U) (w : ι → ℤ) (hw : ∀ k, A w k = 0) (i : ι) (hi : w i ≠ 0) :
    ∃ z : κ → ℤ, U z i ≠ 0 := by
  obtain ⟨z, hz⟩ := hB.span w hw
  exact ⟨z, by rw [hz i]; exact hi⟩

/-- 已证：span 前提不可省。A w = w₀ − w₁，U z = (2z, 2z)：ker、inj、线性皆成立，
    但 U(1) 两坐标都被 2 整除而 1 不被 2 整除（有理核基清分母未必是整核基）。 -/
theorem span_needed :
    ∃ (A : (Fin 2 → ℤ) → (Unit → ℤ)) (U : (Unit → ℤ) → (Fin 2 → ℤ)),
      LinZ A ∧ LinZ U ∧ (∀ z i, A (U z) i = 0) ∧ (∀ z, (∀ i, U z i = 0) → ∀ j, z j = 0) ∧
      ¬ (∀ z, (∀ i, (2 : ℤ) ∣ U z i) → ∀ j, (2 : ℤ) ∣ z j) := by
  refine ⟨fun w _ => w 0 - w 1, fun z _ => 2 * z (), ⟨?_, ?_⟩, ⟨?_, ?_⟩, ?_, ?_, ?_⟩
  · intro c w i
    show c * w 0 - c * w 1 = c * (w 0 - w 1)
    ring
  · intro w w' i
    show (w 0 - w' 0) - (w 1 - w' 1) = (w 0 - w 1) - (w' 0 - w' 1)
    ring
  · intro c z i
    show 2 * (c * z ()) = c * (2 * z ())
    ring
  · intro z z' i
    show 2 * (z () - z' ()) = 2 * z () - 2 * z' ()
    ring
  · intro z i
    show 2 * z () - 2 * z () = 0
    exact sub_self _
  · intro z h j
    have h0 : 2 * z () = 0 := h 0
    cases j
    change z () = 0
    omega
  · intro h
    have h1 := h (fun _ => 1) (fun _ => ⟨1, rfl⟩) ()
    change (2 : ℤ) ∣ 1 at h1
    omega

/-! ### R39（一）· 删列到整核点（接 kerBasis_row） -/

/-- 已证：若第 i 列在其余列的有理张成内——清分母写作 A c = D · A(eᵢ)，c_i = 0，D ≠ 0——
    则 w = c − D·eᵢ 是整核点，且 w_i = −D ≠ 0。 -/
theorem dep_ker_point {ι μ : Type} [DecidableEq ι] (A : (ι → ℤ) → (μ → ℤ)) (hA : LinZ A)
    (i : ι) (D : ℤ) (hD : D ≠ 0) (c : ι → ℤ) (hci : c i = 0)
    (h : ∀ k, A c k = D * A (fun j => if j = i then (1 : ℤ) else 0) k) :
    ∃ w : ι → ℤ, (∀ k, A w k = 0) ∧ w i ≠ 0 := by
  refine ⟨fun j => c j - D * (if j = i then (1 : ℤ) else 0), ?_, ?_⟩
  · intro k
    have e1 : A (fun j => c j - D * (if j = i then (1 : ℤ) else 0)) k
        = A c k - A (fun j => D * (if j = i then (1 : ℤ) else 0)) k :=
      hA.sub c (fun j => D * (if j = i then (1 : ℤ) else 0)) k
    have e2 : A (fun j => D * (if j = i then (1 : ℤ) else 0)) k
        = D * A (fun j => if j = i then (1 : ℤ) else 0) k :=
      hA.smul D (fun j => if j = i then (1 : ℤ) else 0) k
    rw [e1, e2, h k]
    exact sub_self _
  · show c i - D * (if i = i then (1 : ℤ) else 0) ≠ 0
    rw [if_pos rfl, hci]
    intro h0
    apply hD
    omega

/-- 已证：删列证书 ⇒ 整核基 U 的第 i 行非零（A4.md / A5.md §1「vᵢ 为非零线性式」的 Lean 接口）。 -/
theorem kerBasis_row_of_dep {ι κ μ : Type} [DecidableEq ι] {A : (ι → ℤ) → (μ → ℤ)}
    {U : (κ → ℤ) → (ι → ℤ)} (hB : IsKerBasis A U)
    (i : ι) (D : ℤ) (hD : D ≠ 0) (c : ι → ℤ) (hci : c i = 0)
    (h : ∀ k, A c k = D * A (fun j => if j = i then (1 : ℤ) else 0) k) :
    ∃ z : κ → ℤ, U z i ≠ 0 := by
  obtain ⟨w, hw, hwi⟩ := dep_ker_point A hB.linA i D hD c hci h
  exact kerBasis_row hB w hw i hwi

/-! ### R39（二）· 命题 P 的末变量选择（有限域，整数表述） -/

/-- 已证：无重复且任两元素相等的列表长度 ≤ 1。 -/
theorem len_le_one_of_eq {α : Type} :
    ∀ m : List α, m.Nodup → (∀ x ∈ m, ∀ y ∈ m, x = y) → m.length ≤ 1
  | [], _, _ => by simp
  | [_], _, _ => by simp
  | a :: b :: rest, hnd, h => by
      exfalso
      have hab : a = b := h a (List.mem_cons.2 (Or.inl rfl)) b
        (List.mem_cons.2 (Or.inr (List.mem_cons.2 (Or.inl rfl))))
      have hnot : a ∉ b :: rest := (List.nodup_cons.1 hnd).1
      apply hnot
      rw [hab]
      exact List.mem_cons.2 (Or.inl rfl)

/-- 已证：无重复列表上，若满足 P 的元素至多一个（任两相等），则过滤长度 ≤ 1。 -/
theorem filter_len_le_one {α : Type} (l : List α) (P : α → Bool) (hnd : l.Nodup)
    (huniq : ∀ x ∈ l, ∀ y ∈ l, P x = true → P y = true → x = y) :
    (l.filter P).length ≤ 1 := by
  apply len_le_one_of_eq _ (hnd.filter P)
  intro x hx y hy
  rw [List.mem_filter] at hx hy
  exact huniq x hx.1 y hy.1 hx.2 hy.2

/-- 已证：每项 ≤ 1 的映射和 ≤ 列长。 -/
theorem sum_map_le_length {β : Type} (g : β → ℕ) :
    ∀ l : List β, (∀ b ∈ l, g b ≤ 1) → (l.map g).sum ≤ l.length
  | [], _ => by simp
  | b :: l, h => by
      have h1 := h b (List.mem_cons.2 (Or.inl rfl))
      have h2 := sum_map_le_length g l (fun x hx => h x (List.mem_cons.2 (Or.inr hx)))
      simp only [List.map_cons, List.sum_cons, List.length_cons]
      omega

/-- 已证（P 的单步，末变量选择）：p ≥ 2；forms 中每式为 b + a·y（f = (a, b)），
    a 附 Bézout 证书 u·a + v·p = 1（即 a 模 p 可逆；p 素数且 a ≢ 0 时存在）；式数 ≤ p − 2。
    则存在 y ∈ [1, p−1]，使每式都不被 p 整除。每式至多禁一个 y，p − 1 个非零选项多于式数。 -/
theorem last_var_choice (p : ℕ) (hp : 2 ≤ p) (forms : List (ℤ × ℤ))
    (hinv : ∀ f ∈ forms, ∃ u v : ℤ, u * f.1 + v * (p : ℤ) = 1)
    (hlen : forms.length ≤ p - 2) :
    ∃ y : ℤ, 1 ≤ y ∧ y ≤ (p : ℤ) - 1 ∧ ∀ f ∈ forms, ¬ (p : ℤ) ∣ f.2 + f.1 * y := by
  let P : ℤ × ℤ → ℕ → Bool := fun f k => decide ((f.2 + f.1 * ((k : ℤ) + 1)) % (p : ℤ) = 0)
  have hone : ∀ f ∈ forms, ((List.range (p - 1)).filter (P f)).length ≤ 1 := by
    intro f hf
    apply filter_len_le_one _ _ (List.nodup_range _)
    intro x hx y hy hPx hPy
    have hx' : x < p - 1 := List.mem_range.1 hx
    have hy' : y < p - 1 := List.mem_range.1 hy
    have ex : (p : ℤ) ∣ f.2 + f.1 * ((x : ℤ) + 1) := Int.dvd_of_emod_eq_zero (of_decide_eq_true hPx)
    have ey : (p : ℤ) ∣ f.2 + f.1 * ((y : ℤ) + 1) := Int.dvd_of_emod_eq_zero (of_decide_eq_true hPy)
    have hd : (p : ℤ) ∣ f.1 * ((x : ℤ) - (y : ℤ)) := by
      have h3 := dvd_sub ex ey
      have e : f.2 + f.1 * ((x : ℤ) + 1) - (f.2 + f.1 * ((y : ℤ) + 1)) = f.1 * ((x : ℤ) - (y : ℤ)) := by
        ring
      rw [e] at h3
      exact h3
    obtain ⟨u, v, huv⟩ := hinv f hf
    have hd2 : (p : ℤ) ∣ (x : ℤ) - (y : ℤ) := by
      have e : (x : ℤ) - (y : ℤ) = u * (f.1 * ((x : ℤ) - (y : ℤ))) + (p : ℤ) * (v * ((x : ℤ) - (y : ℤ))) := by
        calc (x : ℤ) - (y : ℤ) = (u * f.1 + v * (p : ℤ)) * ((x : ℤ) - (y : ℤ)) := by rw [huv]; ring
          _ = u * (f.1 * ((x : ℤ) - (y : ℤ))) + (p : ℤ) * (v * ((x : ℤ) - (y : ℤ))) := by ring
      rw [e]
      exact dvd_add (Dvd.dvd.mul_left hd u) (dvd_mul_right (p : ℤ) _)
    obtain ⟨c, hc⟩ := hd2
    have hlo : -(p : ℤ) < (x : ℤ) - (y : ℤ) := by omega
    have hhi : (x : ℤ) - (y : ℤ) < (p : ℤ) := by omega
    have hp0 : (0 : ℤ) ≤ (p : ℤ) := by omega
    rcases lt_trichotomy c 0 with h0 | h0 | h0
    · exfalso
      have hm : (p : ℤ) * c ≤ (p : ℤ) * (-1) := mul_le_mul_of_nonneg_left (by omega) hp0
      linarith
    · subst h0
      omega
    · exfalso
      have hm : (p : ℤ) * 1 ≤ (p : ℤ) * c := mul_le_mul_of_nonneg_left (by omega) hp0
      linarith
  have hsum : ((forms.map P).map (fun Q => ((List.range (p - 1)).filter Q).length)).sum
      ≤ forms.length := by
    rw [List.map_map]
    exact sum_map_le_length _ forms (fun f hf => hone f hf)
  have hlt : ((forms.map P).map (fun Q => ((List.range (p - 1)).filter Q).length)).sum < p - 1 := by
    omega
  obtain ⟨k, hk, hall⟩ := vote_lift_list (p - 1) (forms.map P) hlt
  refine ⟨(k : ℤ) + 1, by omega, by omega, ?_⟩
  intro f hf hdvd
  have hPk : P f k = false := hall (P f) (List.mem_map.2 ⟨f, hf, rfl⟩)
  have hz : (f.2 + f.1 * ((k : ℤ) + 1)) % (p : ℤ) = 0 := Int.emod_eq_zero_of_dvd hdvd
  exact (of_decide_eq_false hPk) hz

/-- 逐变量选择链：steps 的第 j 项给出「已选前缀 pre ↦ 交给第 j 个变量的式 (a, b)」，
    chainOK 表示可依次选出各变量值（均在 [1, p−1]），使每步的式都不被 p 整除。 -/
def chainOK (p : ℕ) : List (List ℤ → List (ℤ × ℤ)) → List ℤ → Prop
  | [], _ => True
  | s :: ss, pre => ∃ y : ℤ, 1 ≤ y ∧ y ≤ (p : ℤ) - 1 ∧
      (∀ f ∈ s pre, ¬ (p : ℤ) ∣ f.2 + f.1 * y) ∧ chainOK p ss (pre ++ [y])

/-- 已证（P 的末变量规则，整链）：若每一步、对任一前缀，交给该步的式都有 Bézout 证书且式数 ≤ p − 2，
    则整条链可选。前缀依赖刻画「主元式的已知部分由先前变量决定」；
    行化简、主元式非恒零（由模 p 删列稳定）与把式分派给末变量属于外部前提。 -/
theorem chain_choice (p : ℕ) (hp : 2 ≤ p) :
    ∀ steps : List (List ℤ → List (ℤ × ℤ)),
      (∀ s ∈ steps, ∀ pre : List ℤ,
        (∀ f ∈ s pre, ∃ u v : ℤ, u * f.1 + v * (p : ℤ) = 1) ∧ (s pre).length ≤ p - 2) →
      ∀ pre : List ℤ, chainOK p steps pre
  | [], _, _ => by simp [chainOK]
  | s :: ss, h, pre => by
      obtain ⟨hinv, hlen⟩ := h s (List.mem_cons.2 (Or.inl rfl)) pre
      obtain ⟨y, hy1, hy2, hy⟩ := last_var_choice p hp (s pre) hinv hlen
      have hrest := chain_choice p hp ss (fun s' hs' => h s' (List.mem_cons.2 (Or.inr hs'))) (pre ++ [y])
      simp only [chainOK]
      exact ⟨y, hy1, hy2, hy, hrest⟩

/-! ### R40 · 单次接回（Single re-insertion）：带号不等式，保留左右接触等号 -/

/-- 已证：x ≠ 0 时 x·(E/x) = E。 -/
theorem tfn_mul_div_self (x E : ℝ) (hx : x ≠ 0) : x * (E / x) = E := by
  rw [← mul_div_assoc, mul_comm x E, mul_div_assoc, div_self hx, mul_one]

/-- 已证：N ≥ 2 时 1/N ≤ 1/2。 -/
theorem tfn_inv_le_half (N : ℕ) (hN : 2 ≤ N) : (1 : ℝ) / (N : ℝ) ≤ 1 / 2 := by
  have h2 : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
  exact one_div_le_one_div_of_le two_pos h2

/-- 已证：右接触值 cdist(m + 1/N) = 1/N（N ≥ 2）。 -/
theorem cdist_int_add_inv (N : ℕ) (hN : 2 ≤ N) (m : ℤ) :
    cdist ((m : ℝ) + 1 / (N : ℝ)) = 1 / (N : ℝ) := by
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hpos : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 hNR
  have hhalf := tfn_inv_le_half N hN
  unfold cdist
  rw [Int.fract_int_add, Int.fract_eq_self.2 ⟨hpos.le, by linarith⟩]
  exact min_eq_left (by linarith)

/-- 已证：左接触值 cdist(m − 1/N) = 1/N（N ≥ 2）。 -/
theorem cdist_int_sub_inv (N : ℕ) (hN : 2 ≤ N) (m : ℤ) :
    cdist ((m : ℝ) - 1 / (N : ℝ)) = 1 / (N : ℝ) := by
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast (show 0 < N by omega)
  have hpos : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 hNR
  have hhalf := tfn_inv_le_half N hN
  have e : (m : ℝ) - 1 / (N : ℝ) = ((m - 1 : ℤ) : ℝ) + (1 - 1 / (N : ℝ)) := by
    push_cast <;> ring
  unfold cdist
  rw [e, Int.fract_int_add, Int.fract_eq_self.2 ⟨by linarith, by linarith⟩]
  rw [min_eq_right (by linarith)]
  ring

/-- 已证：m − 1/N < y < m + 1/N（N ≥ 2）⇒ cdist y < 1/N。 -/
theorem cdist_lt_near (N : ℕ) (hN : 2 ≤ N) (m : ℤ) (y : ℝ)
    (h1 : (m : ℝ) - 1 / (N : ℝ) < y) (h2 : y < (m : ℝ) + 1 / (N : ℝ)) :
    cdist y < 1 / (N : ℝ) := by
  have hhalf := tfn_inv_le_half N hN
  unfold cdist
  rcases le_or_lt (m : ℝ) y with hmy | hmy
  · have hfl : ⌊y⌋ = m := Int.floor_eq_iff.2 ⟨hmy, by linarith⟩
    have hf : Int.fract y = y - (m : ℝ) := by
      show y - ((⌊y⌋ : ℤ) : ℝ) = _
      rw [hfl]
    rw [hf]
    exact lt_of_le_of_lt (min_le_left _ _) (by linarith)
  · have hfl : ⌊y⌋ = m - 1 :=
      Int.floor_eq_iff.2 ⟨by push_cast; linarith, by push_cast; linarith⟩
    have hf : Int.fract y = y - ((m : ℝ) - 1) := by
      show y - ((⌊y⌋ : ℤ) : ℝ) = _
      rw [hfl]
      push_cast <;> ring
    rw [hf]
    exact lt_of_le_of_lt (min_le_right _ _) (by linarith)

/-- 已证：单行左移。x > 0，该行在 s 安全，0 ≤ d，x·d ≤ {x s} − 1/N ⇒ 该行在 s − d 安全（等号保留）。 -/
theorem move_left (N : ℕ) (hN : 0 < N) (x : ℤ) (hx : 0 < x) (s d : ℝ)
    (hrow : (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * s)) (hd0 : 0 ≤ d)
    (hd : (x : ℝ) * d ≤ Int.fract ((x : ℝ) * s) - 1 / (N : ℝ)) :
    (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * (s - d)) := by
  have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hx
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  have hinv : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 hNR
  unfold cdist at hrow ⊢
  have hf : Int.fract ((x : ℝ) * s) = (x : ℝ) * s - ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) := rfl
  rw [hf] at hrow hd
  have hr2 : (1 : ℝ) / (N : ℝ) ≤ 1 - ((x : ℝ) * s - ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ)) :=
    le_trans hrow (min_le_right _ _)
  have hxd : (x : ℝ) * (s - d) = (x : ℝ) * s - (x : ℝ) * d := mul_sub _ _ _
  have hxd0 : 0 ≤ (x : ℝ) * d := mul_nonneg hxR.le hd0
  have hC : (x : ℝ) * s < ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) + 1 := Int.lt_floor_add_one _
  have hfl : ⌊(x : ℝ) * (s - d)⌋ = ⌊(x : ℝ) * s⌋ :=
    Int.floor_eq_iff.2 ⟨by rw [hxd]; linarith, by rw [hxd]; linarith⟩
  have hfs : Int.fract ((x : ℝ) * (s - d)) = (x : ℝ) * (s - d) - ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) := by
    show (x : ℝ) * (s - d) - ((⌊(x : ℝ) * (s - d)⌋ : ℤ) : ℝ) = _
    rw [hfl]
  rw [hfs, hxd]
  exact le_min (by linarith) (by linarith)

/-- 已证：单行右移。x > 0，该行在 s 安全，0 ≤ d，x·d ≤ 1 − 1/N − {x s} ⇒ 该行在 s + d 安全（等号保留）。 -/
theorem move_right (N : ℕ) (hN : 0 < N) (x : ℤ) (hx : 0 < x) (s d : ℝ)
    (hrow : (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * s)) (hd0 : 0 ≤ d)
    (hd : (x : ℝ) * d ≤ 1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s)) :
    (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * (s + d)) := by
  have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hx
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  have hinv : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 hNR
  unfold cdist at hrow ⊢
  have hf : Int.fract ((x : ℝ) * s) = (x : ℝ) * s - ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) := rfl
  rw [hf] at hrow hd
  have hr1 : (1 : ℝ) / (N : ℝ) ≤ (x : ℝ) * s - ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) :=
    le_trans hrow (min_le_left _ _)
  have hxd : (x : ℝ) * (s + d) = (x : ℝ) * s + (x : ℝ) * d := mul_add _ _ _
  have hxd0 : 0 ≤ (x : ℝ) * d := mul_nonneg hxR.le hd0
  have hfl0 : ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) ≤ (x : ℝ) * s := Int.floor_le _
  have hfl : ⌊(x : ℝ) * (s + d)⌋ = ⌊(x : ℝ) * s⌋ :=
    Int.floor_eq_iff.2 ⟨by rw [hxd]; linarith, by rw [hxd]; linarith⟩
  have hfs : Int.fract ((x : ℝ) * (s + d)) = (x : ℝ) * (s + d) - ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) := by
    show (x : ℝ) * (s + d) - ((⌊(x : ℝ) * (s + d)⌋ : ℤ) : ℝ) = _
    rw [hfl]
  rw [hfs, hxd]
  exact le_min (by linarith) (by linarith)

/-- 已证（单次接回·左，实数）：v 非空、各项为正，s 对 v 安全（门槛 1/N，N ≥ 2）；E = xᵢ s − m + 1/N ≥ 0。
    若 ∀ x ∈ v，x·E ≤ xᵢ·({x s} − 1/N)（即 uᵢ L ≥ e + 1/N），则 t′ = s − E/xᵢ 对 xᵢ :: v 安全，
    且第 i 行恰在左接触点：cdist(xᵢ t′) = 1/N。 -/
theorem reinsert_left (N : ℕ) (hN : 2 ≤ N) (v : List ℤ) (hv : v ≠ [])
    (hpos : ∀ x ∈ v, 0 < x) (s : ℝ) (hs : SafeL N v s) (xi m : ℤ) (hxi : 0 < xi)
    (hd0 : 0 ≤ (xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ))
    (hcond : ∀ x ∈ v, (x : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ))
      ≤ (xi : ℝ) * (Int.fract ((x : ℝ) * s) - 1 / (N : ℝ))) :
    SafeL N (xi :: v) (s - ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ)) ∧
      cdist ((xi : ℝ) * (s - ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))) = 1 / (N : ℝ) := by
  obtain ⟨hs0, hs1, hrow⟩ := hs
  have hN0 : 0 < N := by omega
  have hxiR : (0 : ℝ) < (xi : ℝ) := by exact_mod_cast hxi
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN0
  have hinv : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 hNR
  have hdd : 0 ≤ ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ) := div_nonneg hd0 hxiR.le
  have hmove : ∀ x ∈ v, (x : ℝ) * (((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))
      ≤ Int.fract ((x : ℝ) * s) - 1 / (N : ℝ) := by
    intro x hx
    have h1 := hcond x hx
    have e : (x : ℝ) * (((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))
        = ((x : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ))) / (xi : ℝ) := (mul_div_assoc _ _ _).symm
    rw [e, div_le_iff₀ hxiR]
    have hc : (Int.fract ((x : ℝ) * s) - 1 / (N : ℝ)) * (xi : ℝ)
        = (xi : ℝ) * (Int.fract ((x : ℝ) * s) - 1 / (N : ℝ)) := mul_comm _ _
    rw [hc]
    exact h1
  have hcontact : (xi : ℝ) * (s - ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))
      = (m : ℝ) - 1 / (N : ℝ) := by
    rw [mul_sub, tfn_mul_div_self _ _ (ne_of_gt hxiR)]
    ring
  obtain ⟨x0, hx0⟩ := List.exists_mem_of_ne_nil v hv
  have hpos' : 0 < s - ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ) := by
    have hx0R : (0 : ℝ) < (x0 : ℝ) := by exact_mod_cast hpos x0 hx0
    have hm := hmove x0 hx0
    have hf : Int.fract ((x0 : ℝ) * s) = (x0 : ℝ) * s - ((⌊(x0 : ℝ) * s⌋ : ℤ) : ℝ) := rfl
    have hfl0 : (0 : ℝ) ≤ ((⌊(x0 : ℝ) * s⌋ : ℤ) : ℝ) := by
      have h0 : 0 ≤ ⌊(x0 : ℝ) * s⌋ := Int.floor_nonneg.2 (mul_pos hx0R hs0).le
      exact_mod_cast h0
    rw [hf] at hm
    have hprod : (x0 : ℝ) * 0
        < (x0 : ℝ) * (s - ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ)) := by
      rw [mul_zero, mul_sub]
      linarith
    exact lt_of_mul_lt_mul_left hprod hx0R.le
  refine ⟨⟨hpos', by linarith, ?_⟩, by rw [hcontact]; exact cdist_int_sub_inv N hN m⟩
  intro x hx
  rcases List.mem_cons.1 hx with rfl | hx'
  · exact le_of_eq (by rw [hcontact, cdist_int_sub_inv N hN m])
  · exact move_left N hN0 x (hpos x hx') s _ (hrow x hx') hdd (hmove x hx')

/-- 已证（单次接回·右，实数）：E′ = m − xᵢ s + 1/N ≥ 0；若 ∀ x ∈ v，x·E′ ≤ xᵢ·(1 − 1/N − {x s})
    （即 uᵢ R ≥ 1/N − e），则 t′ = s + E′/xᵢ 对 xᵢ :: v 安全，且第 i 行恰在右接触点。 -/
theorem reinsert_right (N : ℕ) (hN : 2 ≤ N) (v : List ℤ) (hv : v ≠ [])
    (hpos : ∀ x ∈ v, 0 < x) (s : ℝ) (hs : SafeL N v s) (xi m : ℤ) (hxi : 0 < xi)
    (hd0 : 0 ≤ (m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ))
    (hcond : ∀ x ∈ v, (x : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ))
      ≤ (xi : ℝ) * (1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s))) :
    SafeL N (xi :: v) (s + ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ)) ∧
      cdist ((xi : ℝ) * (s + ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ))) = 1 / (N : ℝ) := by
  obtain ⟨hs0, hs1, hrow⟩ := hs
  have hN0 : 0 < N := by omega
  have hxiR : (0 : ℝ) < (xi : ℝ) := by exact_mod_cast hxi
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN0
  have hinv : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 hNR
  have hdd : 0 ≤ ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ) := div_nonneg hd0 hxiR.le
  have hmove : ∀ x ∈ v, (x : ℝ) * (((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ))
      ≤ 1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s) := by
    intro x hx
    have h1 := hcond x hx
    have e : (x : ℝ) * (((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ))
        = ((x : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ))) / (xi : ℝ) := (mul_div_assoc _ _ _).symm
    rw [e, div_le_iff₀ hxiR]
    have hc : (1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s)) * (xi : ℝ)
        = (xi : ℝ) * (1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s)) := mul_comm _ _
    rw [hc]
    exact h1
  have hcontact : (xi : ℝ) * (s + ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ))
      = (m : ℝ) + 1 / (N : ℝ) := by
    rw [mul_add, tfn_mul_div_self _ _ (ne_of_gt hxiR)]
    ring
  obtain ⟨x0, hx0⟩ := List.exists_mem_of_ne_nil v hv
  have hlt1 : s + ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ) < 1 := by
    have hx0R : (0 : ℝ) < (x0 : ℝ) := by exact_mod_cast hpos x0 hx0
    have hm := hmove x0 hx0
    have hf : Int.fract ((x0 : ℝ) * s) = (x0 : ℝ) * s - ((⌊(x0 : ℝ) * s⌋ : ℤ) : ℝ) := rfl
    rw [hf] at hm
    have hlt : (x0 : ℝ) * s < (x0 : ℝ) := mul_lt_of_lt_one_right hx0R hs1
    have hfz : ⌊(x0 : ℝ) * s⌋ < x0 := Int.floor_lt.2 hlt
    have hfz' : ⌊(x0 : ℝ) * s⌋ + 1 ≤ x0 := by omega
    have hfzR : ((⌊(x0 : ℝ) * s⌋ : ℤ) : ℝ) + 1 ≤ (x0 : ℝ) := by exact_mod_cast hfz'
    have hprod : (x0 : ℝ) * (s + ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ))
        < (x0 : ℝ) * 1 := by
      rw [mul_one, mul_add]
      linarith
    exact lt_of_mul_lt_mul_left hprod hx0R.le
  have hpos' : 0 < s + ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ) := by linarith
  refine ⟨⟨hpos', hlt1, ?_⟩, by rw [hcontact]; exact cdist_int_add_inv N hN m⟩
  intro x hx
  rcases List.mem_cons.1 hx with rfl | hx'
  · exact le_of_eq (by rw [hcontact, cdist_int_add_inv N hN m])
  · exact move_right N hN0 x (hpos x hx') s _ (hrow x hx') hdd (hmove x hx')

/-- 已证：整数左接触——((N m − 1)·xᵢ) mod (N xᵢ) = N xᵢ − xᵢ，第 i 行余量恰为 0。 -/
theorem contact_left_int (N : ℕ) (hN : 2 ≤ N) (m xi : ℤ) (hxi : 0 < xi) :
    (N : ℤ) * min ((((N : ℤ) * m - 1) * xi) % ((N : ℤ) * xi))
      ((N : ℤ) * xi - (((N : ℤ) * m - 1) * xi) % ((N : ℤ) * xi)) = (N : ℤ) * xi := by
  have h2 : (2 : ℤ) * xi ≤ (N : ℤ) * xi :=
    mul_le_mul_of_nonneg_right (by exact_mod_cast hN) hxi.le
  have e : ((N : ℤ) * m - 1) * xi = ((N : ℤ) * xi - xi) + (m - 1) * ((N : ℤ) * xi) := by ring
  have hmod : (((N : ℤ) * m - 1) * xi) % ((N : ℤ) * xi) = (N : ℤ) * xi - xi := by
    rw [e, Int.add_mul_emod_self, Int.emod_eq_of_lt (by linarith) (by linarith)]
  rw [hmod, min_eq_right (by linarith)]
  ring

/-- 已证：整数右接触——((N m + 1)·xᵢ) mod (N xᵢ) = xᵢ，第 i 行余量恰为 0。 -/
theorem contact_right_int (N : ℕ) (hN : 2 ≤ N) (m xi : ℤ) (hxi : 0 < xi) :
    (N : ℤ) * min ((((N : ℤ) * m + 1) * xi) % ((N : ℤ) * xi))
      ((N : ℤ) * xi - (((N : ℤ) * m + 1) * xi) % ((N : ℤ) * xi)) = (N : ℤ) * xi := by
  have h2 : (2 : ℤ) * xi ≤ (N : ℤ) * xi :=
    mul_le_mul_of_nonneg_right (by exact_mod_cast hN) hxi.le
  have e : ((N : ℤ) * m + 1) * xi = xi + m * ((N : ℤ) * xi) := by ring
  have hmod : (((N : ℤ) * m + 1) * xi) % ((N : ℤ) * xi) = xi := by
    rw [e, Int.add_mul_emod_self, Int.emod_eq_of_lt hxi.le (by linarith)]
  rw [hmod, min_eq_left (by linarith)]

/-- 已证：实数式与整数式的换算：N·D·(xᵢ·(a/D) − m + 1/N) = N·(xᵢ a − m D) + D（D, N ≠ 0）。 -/
theorem scale_E (N : ℕ) (hN : 0 < N) (a D xi m : ℤ) (hD : 0 < D) :
    (N : ℝ) * (D : ℝ) * ((xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ))
      = (N : ℝ) * ((xi : ℝ) * (a : ℝ) - (m : ℝ) * (D : ℝ)) + (D : ℝ) := by
  have hDne : (D : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hD)
  have hNne : (N : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hN)
  have e3 : (D : ℝ) * ((a : ℝ) / (D : ℝ)) = (a : ℝ) := tfn_mul_div_self _ _ hDne
  have e2 : (N : ℝ) * (1 / (N : ℝ)) = 1 := tfn_mul_div_self _ _ hNne
  calc (N : ℝ) * (D : ℝ) * ((xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ))
      = (N : ℝ) * (xi : ℝ) * ((D : ℝ) * ((a : ℝ) / (D : ℝ))) - (N : ℝ) * (D : ℝ) * (m : ℝ)
        + (D : ℝ) * ((N : ℝ) * (1 / (N : ℝ))) := by ring
    _ = (N : ℝ) * ((xi : ℝ) * (a : ℝ) - (m : ℝ) * (D : ℝ)) + (D : ℝ) := by rw [e3, e2]; ring

/-- 已证：N·D·(r/D − 1/N) = N r − D。 -/
theorem scale_F (N : ℕ) (hN : 0 < N) (r D : ℤ) (hD : 0 < D) :
    (N : ℝ) * (D : ℝ) * ((r : ℝ) / (D : ℝ) - 1 / (N : ℝ)) = (N : ℝ) * (r : ℝ) - (D : ℝ) := by
  have hDne : (D : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hD)
  have hNne : (N : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hN)
  have e3 : (D : ℝ) * ((r : ℝ) / (D : ℝ)) = (r : ℝ) := tfn_mul_div_self _ _ hDne
  have e2 : (N : ℝ) * (1 / (N : ℝ)) = 1 := tfn_mul_div_self _ _ hNne
  calc (N : ℝ) * (D : ℝ) * ((r : ℝ) / (D : ℝ) - 1 / (N : ℝ))
      = (N : ℝ) * ((D : ℝ) * ((r : ℝ) / (D : ℝ))) - (D : ℝ) * ((N : ℝ) * (1 / (N : ℝ))) := by ring
    _ = (N : ℝ) * (r : ℝ) - (D : ℝ) := by rw [e3, e2]; ring

/-- 已证（单次接回·左，带号整数）：AcceptL N v a D，ε = xᵢ a − m D，r_x = (a x) mod D。
    若 0 ≤ N ε + D 且 ∀ x ∈ v，x·(N ε + D) ≤ xᵢ·(N r_x − D)，则 AcceptL N (xᵢ :: v) (N m − 1) (N xᵢ)；
    第 i 行余量为 0 见 contact_left_int。 -/
theorem reinsert_left_int (N : ℕ) (hN : 2 ≤ N) (v : List ℤ) (hv : v ≠ [])
    (hpos : ∀ x ∈ v, 0 < x) (a D : ℤ) (ha : 0 < a) (haD : a < D) (hs : AcceptL N v a D)
    (xi m : ℤ) (hxi : 0 < xi)
    (hd0 : 0 ≤ (N : ℤ) * (xi * a - m * D) + D)
    (hcond : ∀ x ∈ v, x * ((N : ℤ) * (xi * a - m * D) + D) ≤ xi * ((N : ℤ) * ((a * x) % D) - D)) :
    AcceptL N (xi :: v) ((N : ℤ) * m - 1) ((N : ℤ) * xi) := by
  have hN0 : 0 < N := by omega
  have hD : 0 < D := lt_trans ha haD
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN0
  have hDR : (0 : ℝ) < (D : ℝ) := by exact_mod_cast hD
  have hND : (0 : ℝ) < (N : ℝ) * (D : ℝ) := mul_pos hNR hDR
  have hxiR : (0 : ℝ) < (xi : ℝ) := by exact_mod_cast hxi
  have hsR := (acceptL_iff_safeL N hN0 v a D ha haD).1 hs
  have hE := scale_E N hN0 a D xi m hD
  have hd0R : (0 : ℝ) ≤ (xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ) := by
    have h1 : (0 : ℝ) ≤ (N : ℝ) * ((xi : ℝ) * (a : ℝ) - (m : ℝ) * (D : ℝ)) + (D : ℝ) := by
      exact_mod_cast hd0
    apply le_of_mul_le_mul_left _ hND
    rw [mul_zero, hE]
    exact h1
  have hcondR : ∀ x ∈ v, (x : ℝ) * ((xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ))
      ≤ (xi : ℝ) * (Int.fract ((x : ℝ) * ((a : ℝ) / (D : ℝ))) - 1 / (N : ℝ)) := by
    intro x hx
    have h1 : (x : ℝ) * ((N : ℝ) * ((xi : ℝ) * (a : ℝ) - (m : ℝ) * (D : ℝ)) + (D : ℝ))
        ≤ (xi : ℝ) * ((N : ℝ) * (((a * x) % D : ℤ) : ℝ) - (D : ℝ)) := by
      exact_mod_cast hcond x hx
    rw [fract_mul_div x a D hD]
    have hF := scale_F N hN0 ((a * x) % D) D hD
    apply le_of_mul_le_mul_left _ hND
    calc (N : ℝ) * (D : ℝ) * ((x : ℝ) * ((xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ)))
        = (x : ℝ) * ((N : ℝ) * (D : ℝ) * ((xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ))) := by
          ring
      _ = (x : ℝ) * ((N : ℝ) * ((xi : ℝ) * (a : ℝ) - (m : ℝ) * (D : ℝ)) + (D : ℝ)) := by rw [hE]
      _ ≤ (xi : ℝ) * ((N : ℝ) * (((a * x) % D : ℤ) : ℝ) - (D : ℝ)) := h1
      _ = (xi : ℝ) * ((N : ℝ) * (D : ℝ) * ((((a * x) % D : ℤ) : ℝ) / (D : ℝ) - 1 / (N : ℝ))) := by
          rw [hF]
      _ = (N : ℝ) * (D : ℝ) * ((xi : ℝ) * ((((a * x) % D : ℤ) : ℝ) / (D : ℝ) - 1 / (N : ℝ))) := by
          ring
  obtain ⟨hsafe, -⟩ := reinsert_left N hN v hv hpos ((a : ℝ) / (D : ℝ)) hsR xi m hxi hd0R hcondR
  -- t′ = (N m − 1)/(N xᵢ)
  have hNxi : (0 : ℝ) < (N : ℝ) * (xi : ℝ) := mul_pos hNR hxiR
  have ht : ((a : ℝ) / (D : ℝ) - ((xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))
      * ((N : ℝ) * (xi : ℝ)) = (N : ℝ) * (m : ℝ) - 1 := by
    have e1 : (xi : ℝ) * (((xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))
        = (xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ) :=
      tfn_mul_div_self _ _ (ne_of_gt hxiR)
    have e2 : (N : ℝ) * (1 / (N : ℝ)) = 1 := tfn_mul_div_self _ _ (ne_of_gt hNR)
    calc ((a : ℝ) / (D : ℝ) - ((xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))
          * ((N : ℝ) * (xi : ℝ))
        = (N : ℝ) * ((xi : ℝ) * ((a : ℝ) / (D : ℝ)))
          - (N : ℝ) * ((xi : ℝ) * (((xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))) := by
          ring
      _ = (N : ℝ) * (m : ℝ) - (N : ℝ) * (1 / (N : ℝ)) := by rw [e1]; ring
      _ = (N : ℝ) * (m : ℝ) - 1 := by rw [e2]
  have htq : (a : ℝ) / (D : ℝ) - ((xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ)
      = ((((N : ℤ) * m - 1 : ℤ)) : ℝ) / ((((N : ℤ) * xi : ℤ)) : ℝ) := by
    rw [eq_div_iff (by push_cast; exact ne_of_gt hNxi)]
    push_cast
    exact ht
  rw [htq] at hsafe
  have hlo : (0 : ℝ) < (N : ℝ) * (m : ℝ) - 1 := by
    have h0 := hsafe.1
    rw [← htq] at h0
    rw [← ht]
    exact mul_pos h0 hNxi
  have hhi : (N : ℝ) * (m : ℝ) - 1 < (N : ℝ) * (xi : ℝ) := by
    have h0 := hsafe.2.1
    rw [← htq] at h0
    rw [← ht]
    calc _ < 1 * ((N : ℝ) * (xi : ℝ)) := mul_lt_mul_of_pos_right h0 hNxi
      _ = (N : ℝ) * (xi : ℝ) := one_mul _
  have ha' : 0 < (N : ℤ) * m - 1 := by
    have h : ((0 : ℤ) : ℝ) < (((N : ℤ) * m - 1 : ℤ) : ℝ) := by push_cast; linarith
    exact_mod_cast h
  have haD' : (N : ℤ) * m - 1 < (N : ℤ) * xi := by
    have h : (((N : ℤ) * m - 1 : ℤ) : ℝ) < (((N : ℤ) * xi : ℤ) : ℝ) := by push_cast; linarith
    exact_mod_cast h
  exact (acceptL_iff_safeL N hN0 (xi :: v) _ _ ha' haD').2 hsafe

/-- 已证（单次接回·右，带号整数）：ε = xᵢ a − m D；若 0 ≤ D − N ε 且
    ∀ x ∈ v，x·(D − N ε) ≤ xᵢ·(N (D − r_x) − D)，则 AcceptL N (xᵢ :: v) (N m + 1) (N xᵢ)；
    第 i 行余量为 0 见 contact_right_int。 -/
theorem reinsert_right_int (N : ℕ) (hN : 2 ≤ N) (v : List ℤ) (hv : v ≠ [])
    (hpos : ∀ x ∈ v, 0 < x) (a D : ℤ) (ha : 0 < a) (haD : a < D) (hs : AcceptL N v a D)
    (xi m : ℤ) (hxi : 0 < xi)
    (hd0 : 0 ≤ D - (N : ℤ) * (xi * a - m * D))
    (hcond : ∀ x ∈ v, x * (D - (N : ℤ) * (xi * a - m * D))
      ≤ xi * ((N : ℤ) * (D - (a * x) % D) - D)) :
    AcceptL N (xi :: v) ((N : ℤ) * m + 1) ((N : ℤ) * xi) := by
  have hN0 : 0 < N := by omega
  have hD : 0 < D := lt_trans ha haD
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN0
  have hDR : (0 : ℝ) < (D : ℝ) := by exact_mod_cast hD
  have hND : (0 : ℝ) < (N : ℝ) * (D : ℝ) := mul_pos hNR hDR
  have hxiR : (0 : ℝ) < (xi : ℝ) := by exact_mod_cast hxi
  have hDne : (D : ℝ) ≠ 0 := ne_of_gt hDR
  have hsR := (acceptL_iff_safeL N hN0 v a D ha haD).1 hs
  have hE := scale_E N hN0 a D xi m hD
  have hE' : (N : ℝ) * (D : ℝ) * ((m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ))
      = (D : ℝ) - (N : ℝ) * ((xi : ℝ) * (a : ℝ) - (m : ℝ) * (D : ℝ)) := by
    have e2 : (N : ℝ) * (1 / (N : ℝ)) = 1 := tfn_mul_div_self _ _ (ne_of_gt hNR)
    have hsplit : (N : ℝ) * (D : ℝ) * ((m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ))
        = 2 * ((D : ℝ) * ((N : ℝ) * (1 / (N : ℝ))))
          - (N : ℝ) * (D : ℝ) * ((xi : ℝ) * ((a : ℝ) / (D : ℝ)) - (m : ℝ) + 1 / (N : ℝ)) := by
      ring
    rw [hsplit, hE, e2]
    ring
  have hd0R : (0 : ℝ) ≤ (m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ) := by
    have h1 : (0 : ℝ) ≤ (D : ℝ) - (N : ℝ) * ((xi : ℝ) * (a : ℝ) - (m : ℝ) * (D : ℝ)) := by
      exact_mod_cast hd0
    apply le_of_mul_le_mul_left _ hND
    rw [mul_zero, hE']
    exact h1
  have hcondR : ∀ x ∈ v, (x : ℝ) * ((m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ))
      ≤ (xi : ℝ) * (1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * ((a : ℝ) / (D : ℝ)))) := by
    intro x hx
    have h1 : (x : ℝ) * ((D : ℝ) - (N : ℝ) * ((xi : ℝ) * (a : ℝ) - (m : ℝ) * (D : ℝ)))
        ≤ (xi : ℝ) * ((N : ℝ) * ((D : ℝ) - (((a * x) % D : ℤ) : ℝ)) - (D : ℝ)) := by
      exact_mod_cast hcond x hx
    rw [fract_mul_div x a D hD]
    have hG : (N : ℝ) * (D : ℝ) * (1 - 1 / (N : ℝ) - (((a * x) % D : ℤ) : ℝ) / (D : ℝ))
        = (N : ℝ) * ((D : ℝ) - (((a * x) % D : ℤ) : ℝ)) - (D : ℝ) := by
      have e3 : (D : ℝ) * ((((a * x) % D : ℤ) : ℝ) / (D : ℝ)) = (((a * x) % D : ℤ) : ℝ) :=
        tfn_mul_div_self _ _ hDne
      have e2 : (N : ℝ) * (1 / (N : ℝ)) = 1 := tfn_mul_div_self _ _ (ne_of_gt hNR)
      calc (N : ℝ) * (D : ℝ) * (1 - 1 / (N : ℝ) - (((a * x) % D : ℤ) : ℝ) / (D : ℝ))
          = (N : ℝ) * (D : ℝ) - (D : ℝ) * ((N : ℝ) * (1 / (N : ℝ)))
            - (N : ℝ) * ((D : ℝ) * ((((a * x) % D : ℤ) : ℝ) / (D : ℝ))) := by ring
        _ = (N : ℝ) * ((D : ℝ) - (((a * x) % D : ℤ) : ℝ)) - (D : ℝ) := by rw [e3, e2]; ring
    apply le_of_mul_le_mul_left _ hND
    calc (N : ℝ) * (D : ℝ) * ((x : ℝ) * ((m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ)))
        = (x : ℝ) * ((N : ℝ) * (D : ℝ) * ((m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ))) := by
          ring
      _ = (x : ℝ) * ((D : ℝ) - (N : ℝ) * ((xi : ℝ) * (a : ℝ) - (m : ℝ) * (D : ℝ))) := by rw [hE']
      _ ≤ (xi : ℝ) * ((N : ℝ) * ((D : ℝ) - (((a * x) % D : ℤ) : ℝ)) - (D : ℝ)) := h1
      _ = (xi : ℝ) * ((N : ℝ) * (D : ℝ) * (1 - 1 / (N : ℝ) - (((a * x) % D : ℤ) : ℝ) / (D : ℝ))) := by
          rw [hG]
      _ = (N : ℝ) * (D : ℝ) * ((xi : ℝ) * (1 - 1 / (N : ℝ) - (((a * x) % D : ℤ) : ℝ) / (D : ℝ))) := by
          ring
  obtain ⟨hsafe, -⟩ := reinsert_right N hN v hv hpos ((a : ℝ) / (D : ℝ)) hsR xi m hxi hd0R hcondR
  have hNxi : (0 : ℝ) < (N : ℝ) * (xi : ℝ) := mul_pos hNR hxiR
  have ht : ((a : ℝ) / (D : ℝ) + ((m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ)) / (xi : ℝ))
      * ((N : ℝ) * (xi : ℝ)) = (N : ℝ) * (m : ℝ) + 1 := by
    have e1 : (xi : ℝ) * (((m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ)) / (xi : ℝ))
        = (m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ) :=
      tfn_mul_div_self _ _ (ne_of_gt hxiR)
    have e2 : (N : ℝ) * (1 / (N : ℝ)) = 1 := tfn_mul_div_self _ _ (ne_of_gt hNR)
    calc ((a : ℝ) / (D : ℝ) + ((m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ)) / (xi : ℝ))
          * ((N : ℝ) * (xi : ℝ))
        = (N : ℝ) * ((xi : ℝ) * ((a : ℝ) / (D : ℝ)))
          + (N : ℝ) * ((xi : ℝ) * (((m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ)) / (xi : ℝ))) := by
          ring
      _ = (N : ℝ) * (m : ℝ) + (N : ℝ) * (1 / (N : ℝ)) := by rw [e1]; ring
      _ = (N : ℝ) * (m : ℝ) + 1 := by rw [e2]
  have htq : (a : ℝ) / (D : ℝ) + ((m : ℝ) - (xi : ℝ) * ((a : ℝ) / (D : ℝ)) + 1 / (N : ℝ)) / (xi : ℝ)
      = ((((N : ℤ) * m + 1 : ℤ)) : ℝ) / ((((N : ℤ) * xi : ℤ)) : ℝ) := by
    rw [eq_div_iff (by push_cast; exact ne_of_gt hNxi)]
    push_cast
    exact ht
  rw [htq] at hsafe
  have hlo : (0 : ℝ) < (N : ℝ) * (m : ℝ) + 1 := by
    have h0 := hsafe.1
    rw [← htq] at h0
    rw [← ht]
    exact mul_pos h0 hNxi
  have hhi : (N : ℝ) * (m : ℝ) + 1 < (N : ℝ) * (xi : ℝ) := by
    have h0 := hsafe.2.1
    rw [← htq] at h0
    rw [← ht]
    calc _ < 1 * ((N : ℝ) * (xi : ℝ)) := mul_lt_mul_of_pos_right h0 hNxi
      _ = (N : ℝ) * (xi : ℝ) := one_mul _
  have ha' : 0 < (N : ℤ) * m + 1 := by
    have h : ((0 : ℤ) : ℝ) < (((N : ℤ) * m + 1 : ℤ) : ℝ) := by push_cast; linarith
    exact_mod_cast h
  have haD' : (N : ℤ) * m + 1 < (N : ℤ) * xi := by
    have h : (((N : ℤ) * m + 1 : ℤ) : ℝ) < (((N : ℤ) * xi : ℤ) : ℝ) := by push_cast; linarith
    exact_mod_cast h
  exact (acceptL_iff_safeL N hN0 (xi :: v) _ _ ha' haD').2 hsafe

/-- 已证：若单行在整段 [t, s] 上安全，则 x·(s − t) ≤ {x s} − 1/N（左侧可移距离的上界）。 -/
theorem blocked_left (N : ℕ) (hN : 0 < N) (x : ℤ) (hx : 0 < x) (s t : ℝ) (hts : t ≤ s)
    (hsafe : ∀ τ : ℝ, t ≤ τ → τ ≤ s → (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * τ)) :
    (x : ℝ) * (s - t) ≤ Int.fract ((x : ℝ) * s) - 1 / (N : ℝ) := by
  have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hx
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  have hinv : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 hNR
  by_contra hcon
  have hlt : Int.fract ((x : ℝ) * s) - 1 / (N : ℝ) < (x : ℝ) * (s - t) := lt_of_not_le hcon
  have hf : Int.fract ((x : ℝ) * s) = (x : ℝ) * s - ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) := rfl
  rw [hf] at hlt
  have hxst : (x : ℝ) * (s - t) = (x : ℝ) * s - (x : ℝ) * t := mul_sub _ _ _
  rw [hxst] at hlt
  rcases le_total ((x : ℝ) * t) ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) with hle | hle
  · have hxτ : (x : ℝ) * (((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) / (x : ℝ)) = ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) :=
      tfn_mul_div_self _ _ (ne_of_gt hxR)
    have h1 : t ≤ ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) / (x : ℝ) := by
      apply le_of_mul_le_mul_left _ hxR
      rw [hxτ]
      exact hle
    have h2 : ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) / (x : ℝ) ≤ s := by
      apply le_of_mul_le_mul_left _ hxR
      rw [hxτ]
      exact Int.floor_le _
    have h3 := hsafe _ h1 h2
    rw [hxτ] at h3
    have hz : Int.fract (((⌊(x : ℝ) * s⌋ : ℤ)) : ℝ) = 0 :=
      Int.fract_eq_iff.2 ⟨le_refl 0, zero_lt_one, ⌊(x : ℝ) * s⌋, by ring⟩
    unfold cdist at h3
    rw [hz] at h3
    have h4 := le_trans h3 (min_le_left _ _)
    linarith
  · have h3 := hsafe t le_rfl hts
    have hts' : (x : ℝ) * t ≤ (x : ℝ) * s := mul_le_mul_of_nonneg_left hts hxR.le
    have hC : (x : ℝ) * s < ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) + 1 := Int.lt_floor_add_one _
    have hfl : ⌊(x : ℝ) * t⌋ = ⌊(x : ℝ) * s⌋ := Int.floor_eq_iff.2 ⟨hle, by linarith⟩
    have hft : Int.fract ((x : ℝ) * t) = (x : ℝ) * t - ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) := by
      show (x : ℝ) * t - ((⌊(x : ℝ) * t⌋ : ℤ) : ℝ) = _
      rw [hfl]
    unfold cdist at h3
    rw [hft] at h3
    have h4 := le_trans h3 (min_le_left _ _)
    linarith

/-- 已证：若单行在整段 [s, t] 上安全，则 x·(t − s) ≤ 1 − 1/N − {x s}（右侧可移距离的上界）。 -/
theorem blocked_right (N : ℕ) (hN : 0 < N) (x : ℤ) (hx : 0 < x) (s t : ℝ) (hst : s ≤ t)
    (hsafe : ∀ τ : ℝ, s ≤ τ → τ ≤ t → (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * τ)) :
    (x : ℝ) * (t - s) ≤ 1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s) := by
  have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hx
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  have hinv : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 hNR
  by_contra hcon
  have hlt : 1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s) < (x : ℝ) * (t - s) := lt_of_not_le hcon
  have hf : Int.fract ((x : ℝ) * s) = (x : ℝ) * s - ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) := rfl
  rw [hf] at hlt
  have hxts : (x : ℝ) * (t - s) = (x : ℝ) * t - (x : ℝ) * s := mul_sub _ _ _
  rw [hxts] at hlt
  have hfl0 : ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) ≤ (x : ℝ) * s := Int.floor_le _
  have hC : (x : ℝ) * s < ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) + 1 := Int.lt_floor_add_one _
  rcases le_or_lt ((((⌊(x : ℝ) * s⌋ + 1 : ℤ)) : ℝ)) ((x : ℝ) * t) with hle | hle
  · have hxτ : (x : ℝ) * ((((⌊(x : ℝ) * s⌋ + 1 : ℤ)) : ℝ) / (x : ℝ))
        = (((⌊(x : ℝ) * s⌋ + 1 : ℤ)) : ℝ) := tfn_mul_div_self _ _ (ne_of_gt hxR)
    have h1 : s ≤ (((⌊(x : ℝ) * s⌋ + 1 : ℤ)) : ℝ) / (x : ℝ) := by
      apply le_of_mul_le_mul_left _ hxR
      rw [hxτ]
      push_cast
      linarith
    have h2 : (((⌊(x : ℝ) * s⌋ + 1 : ℤ)) : ℝ) / (x : ℝ) ≤ t := by
      apply le_of_mul_le_mul_left _ hxR
      rw [hxτ]
      exact hle
    have h3 := hsafe _ h1 h2
    rw [hxτ] at h3
    have hz : Int.fract ((((⌊(x : ℝ) * s⌋ + 1 : ℤ)) : ℝ)) = 0 :=
      Int.fract_eq_iff.2 ⟨le_refl 0, zero_lt_one, ⌊(x : ℝ) * s⌋ + 1, by ring⟩
    unfold cdist at h3
    rw [hz] at h3
    have h4 := le_trans h3 (min_le_left _ _)
    linarith
  · have h3 := hsafe t hst le_rfl
    have hst' : (x : ℝ) * s ≤ (x : ℝ) * t := mul_le_mul_of_nonneg_left hst hxR.le
    have hle' : (x : ℝ) * t < ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) + 1 := by
      have e : (((⌊(x : ℝ) * s⌋ + 1 : ℤ)) : ℝ) = ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) + 1 := by push_cast <;> ring
      rw [e] at hle
      exact hle
    have hfl : ⌊(x : ℝ) * t⌋ = ⌊(x : ℝ) * s⌋ := Int.floor_eq_iff.2 ⟨by linarith, hle'⟩
    have hft : Int.fract ((x : ℝ) * t) = (x : ℝ) * t - ((⌊(x : ℝ) * s⌋ : ℤ) : ℝ) := by
      show (x : ℝ) * t - ((⌊(x : ℝ) * t⌋ : ℤ) : ℝ) = _
      rw [hfl]
    unfold cdist at h3
    rw [hft] at h3
    have h4 := le_trans h3 (min_le_right _ _)
    linarith

/-- 已证（接回失败的充要侧）：m − 1/N < xᵢ s < m + 1/N（第 i 行在 s 不安全）；
    v 中有一行 xⱼ 左阻挡：xᵢ·({xⱼ s} − 1/N) < xⱼ·(xᵢ s − m + 1/N)；
    有一行 xₖ 右阻挡：xᵢ·(1 − 1/N − {xₖ s}) < xₖ·(m − xᵢ s + 1/N)。
    则对任一 t，只要 v 的全部行在 s 与 t 之间整段安全，第 i 行在 t 就不安全。 -/
theorem reinsert_fail (N : ℕ) (hN : 2 ≤ N) (v : List ℤ) (hpos : ∀ x ∈ v, 0 < x)
    (s : ℝ) (xi m : ℤ) (hxi : 0 < xi)
    (he1 : (m : ℝ) - 1 / (N : ℝ) < (xi : ℝ) * s) (he2 : (xi : ℝ) * s < (m : ℝ) + 1 / (N : ℝ))
    (xj : ℤ) (hj : xj ∈ v)
    (hbl : (xi : ℝ) * (Int.fract ((xj : ℝ) * s) - 1 / (N : ℝ))
      < (xj : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)))
    (xk : ℤ) (hk : xk ∈ v)
    (hbr : (xi : ℝ) * (1 - 1 / (N : ℝ) - Int.fract ((xk : ℝ) * s))
      < (xk : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)))
    (t : ℝ)
    (hseg : ∀ τ : ℝ, min s t ≤ τ → τ ≤ max s t → ∀ x ∈ v, (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * τ)) :
    cdist ((xi : ℝ) * t) < 1 / (N : ℝ) := by
  have hN0 : 0 < N := by omega
  have hxiR : (0 : ℝ) < (xi : ℝ) := by exact_mod_cast hxi
  rcases le_total t s with hts | hst
  · have hxjR : (0 : ℝ) < (xj : ℝ) := by exact_mod_cast hpos xj hj
    have hb := blocked_left N hN0 xj (hpos xj hj) s t hts
      (fun τ h1 h2 => hseg τ (by rw [min_eq_right hts]; exact h1) (by rw [max_eq_left hts]; exact h2) xj hj)
    have h3 : (xj : ℝ) * ((xi : ℝ) * (s - t)) < (xj : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) := by
      have e : (xj : ℝ) * ((xi : ℝ) * (s - t)) = (xi : ℝ) * ((xj : ℝ) * (s - t)) := by ring
      rw [e]
      calc (xi : ℝ) * ((xj : ℝ) * (s - t))
          ≤ (xi : ℝ) * (Int.fract ((xj : ℝ) * s) - 1 / (N : ℝ)) := mul_le_mul_of_nonneg_left hb hxiR.le
        _ < (xj : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) := hbl
    have h4 := lt_of_mul_lt_mul_left h3 hxjR.le
    have h5 : (xi : ℝ) * t ≤ (xi : ℝ) * s := mul_le_mul_of_nonneg_left hts hxiR.le
    have e2 : (xi : ℝ) * (s - t) = (xi : ℝ) * s - (xi : ℝ) * t := mul_sub _ _ _
    rw [e2] at h4
    exact cdist_lt_near N hN m _ (by linarith) (by linarith)
  · have hxkR : (0 : ℝ) < (xk : ℝ) := by exact_mod_cast hpos xk hk
    have hb := blocked_right N hN0 xk (hpos xk hk) s t hst
      (fun τ h1 h2 => hseg τ (by rw [min_eq_left hst]; exact h1) (by rw [max_eq_right hst]; exact h2) xk hk)
    have h3 : (xk : ℝ) * ((xi : ℝ) * (t - s)) < (xk : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) := by
      have e : (xk : ℝ) * ((xi : ℝ) * (t - s)) = (xi : ℝ) * ((xk : ℝ) * (t - s)) := by ring
      rw [e]
      calc (xi : ℝ) * ((xk : ℝ) * (t - s))
          ≤ (xi : ℝ) * (1 - 1 / (N : ℝ) - Int.fract ((xk : ℝ) * s)) := mul_le_mul_of_nonneg_left hb hxiR.le
        _ < (xk : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) := hbr
    have h4 := lt_of_mul_lt_mul_left h3 hxkR.le
    have h5 : (xi : ℝ) * s ≤ (xi : ℝ) * t := mul_le_mul_of_nonneg_left hst hxiR.le
    have e2 : (xi : ℝ) * (t - s) = (xi : ℝ) * t - (xi : ℝ) * s := mul_sub _ _ _
    rw [e2] at h4
    exact cdist_lt_near N hN m _ (by linarith) (by linarith)

end TFN

/-
=====================================================================================
PT-019 TF-N · R41 · TFN_R41_v13.lean（独立合并副本，A02 Opus）
· 上方：TFN_R40_v12.lean 逐字节原样（a766bfe5…，A03 编译 rc=0，A00 R40 签），至其 end TFN 为止。
· 其后：A00 draft/Bridge40.lean 逐字节原样（r40_safe_mono、R40Along、r40_blocker、r40_iff）。
  A02 逐行审读，未发现需改处；作者环境无 Lean，未编译。
· 再后：A02 R41 段（cdist_neg、cdist_natAbs、safeL_cover、mem_absZ、absZ_mem、signInv_holds、
  bridge_inplace、bridge_move、bridge_blocked、bridge_move_left_int、bridge_move_right_int、bridge_inplace_int、
  common_turn_identity、common_turn_cong、common_turn_dvd、emod_down、emod_up、neonA_int、fold_shift）。
不加 import；无 sorry，无自订 axiom。状态：未编译，请 A03 代编；签署版 v12 不被覆盖。
=====================================================================================
-/
/- A00 draft only, NOT compiled. Append after "end TFN" of byte-identical v12.
   No new imports. Use a fresh combined file, never overwrite the signed one. -/
namespace TFN

theorem r40_safe_mono {M N : ℕ} (hm : 0 < M) (hmn : M ≤ N)
    {v : List ℤ} {s : ℝ} (h : SafeL M v s) : SafeL N v s := by
  have h₁ : (0 : ℝ) < (M : ℝ) := by exact_mod_cast hm
  have h₂ : (M : ℝ) ≤ (N : ℝ) := by exact_mod_cast hmn
  exact ⟨h.1, h.2.1, fun x hx =>
    le_trans (one_div_le_one_div_of_le h₁ h₂) (h.2.2 x hx)⟩

def R40Along (N : ℕ) (v : List ℤ) (s t : ℝ) : Prop :=
  ∀ τ : ℝ, min s t ≤ τ → τ ≤ max s t →
    ∀ x ∈ v, (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * τ)

-- A generic helper to extract a single strict blocker, avoiding tactic imports.
theorem r40_blocker (v : List ℤ) (f g : ℤ → ℝ)
    (no : ¬ (∀ x ∈ v, f x ≤ g x)) : ∃ x ∈ v, g x < f x := by
  by_contra h
  apply no
  intro x hx
  by_contra hb
  exact h ⟨x, hx, lt_of_not_le hb⟩

theorem r40_iff (N : ℕ) (hN : 2 ≤ N) (v : List ℤ) (hv : v ≠ [])
    (hpos : ∀ x ∈ v, 0 < x) (s : ℝ) (hs : SafeL N v s)
    (w m : ℤ) (hw : 0 < w)
    (h1 : (m : ℝ) - 1 / (N : ℝ) < (w : ℝ) * s)
    (h2 : (w : ℝ) * s < (m : ℝ) + 1 / (N : ℝ)) :
    (∃ t : ℝ, SafeL N (w :: v) t ∧ R40Along N v s t) ↔
    ((∀ x ∈ v, (x : ℝ) * ((w : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) ≤
       (w : ℝ) * (Int.fract ((x : ℝ) * s) - 1 / (N : ℝ))) ∨
     (∀ x ∈ v, (x : ℝ) * ((m : ℝ) - (w : ℝ) * s + 1 / (N : ℝ)) ≤
       (w : ℝ) * (1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s)))) := by
  have hN0 : 0 < N := by omega
  have hwr : (0 : ℝ) < (w : ℝ) := by exact_mod_cast hw
  constructor
  · rintro ⟨t, ht, seg⟩
    by_contra no
    obtain ⟨j, hj, hbl⟩ := r40_blocker v
      (fun x => (x : ℝ) * ((w : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)))
      (fun x => (w : ℝ) * (Int.fract ((x : ℝ) * s) - 1 / (N : ℝ)))
      (fun h => no (Or.inl h))
    obtain ⟨k, hk, hbr⟩ := r40_blocker v
      (fun x => (x : ℝ) * ((m : ℝ) - (w : ℝ) * s + 1 / (N : ℝ)))
      (fun x => (w : ℝ) * (1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s)))
      (fun h => no (Or.inr h))
    have bad := reinsert_fail N hN v hpos s w m hw h1 h2 j hj hbl k hk hbr t seg
    exact (not_lt_of_ge (ht.2.2 w (by simp))) bad
  · intro h
    rcases h with hl | hr
    · let E := (w : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)
      have hn : 0 ≤ E := by dsimp [E]; linarith
      have hd : 0 ≤ E / (w : ℝ) := div_nonneg hn hwr.le
      have hts : s - E / (w : ℝ) ≤ s := by linarith
      refine ⟨s - E / (w : ℝ), (reinsert_left N hN v hv hpos s hs w m hw hn hl).1, ?_⟩
      intro τ hlo hhi x hx
      rw [min_eq_right hts] at hlo
      rw [max_eq_left hts] at hhi
      have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hpos x hx
      have hle : (x : ℝ) * (s - τ) ≤ Int.fract ((x : ℝ) * s) - 1 / (N : ℝ) := by
        apply le_of_mul_le_mul_left _ hwr
        calc
          _ = (x : ℝ) * ((s - τ) * (w : ℝ)) := by ring
          _ ≤ (x : ℝ) * E := mul_le_mul_of_nonneg_left
            ((le_div_iff₀ hwr).mp (show s - τ ≤ E / (w : ℝ) by linarith)) hxR.le
          _ ≤ _ := hl x hx
      have ok := move_left N hN0 x (hpos x hx) s (s - τ) (hs.2.2 x hx) (sub_nonneg.mpr hhi) hle
      rw [show s - (s - τ) = τ by ring] at ok
      exact ok
    · let E := (m : ℝ) - (w : ℝ) * s + 1 / (N : ℝ)
      have hn : 0 ≤ E := by dsimp [E]; linarith
      have hd : 0 ≤ E / (w : ℝ) := div_nonneg hn hwr.le
      have hst : s ≤ s + E / (w : ℝ) := by linarith
      refine ⟨s + E / (w : ℝ), (reinsert_right N hN v hv hpos s hs w m hw hn hr).1, ?_⟩
      intro τ hlo hhi x hx
      rw [min_eq_left hst] at hlo
      rw [max_eq_right hst] at hhi
      have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hpos x hx
      have hle : (x : ℝ) * (τ - s) ≤ 1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s) := by
        apply le_of_mul_le_mul_left _ hwr
        calc
          _ = (x : ℝ) * ((τ - s) * (w : ℝ)) := by ring
          _ ≤ (x : ℝ) * E := mul_le_mul_of_nonneg_left
            ((le_div_iff₀ hwr).mp (show τ - s ≤ E / (w : ℝ) by linarith)) hxR.le
          _ ≤ _ := hr x hx
      have ok := move_right N hN0 x (hpos x hx) s (τ - s) (hs.2.2 x hx) (sub_nonneg.mpr hlo) hle
      rw [show s + (τ - s) = τ by ring] at ok
      exact ok

end TFN

/-! ### R41（A02）· 桥接全链：强子时间 → 放宽 → 原地通过 / 移动 → 有号原序原列；SignInv；两个整数恒等式 -/
namespace TFN

/-- 已证：cdist 对取负不变。 -/
theorem cdist_neg (z : ℝ) : cdist (-z) = cdist z := by
  unfold cdist
  have hf : Int.fract z = z - ((⌊z⌋ : ℤ) : ℝ) := rfl
  by_cases h : Int.fract z = 0
  · have hz : z = ((⌊z⌋ : ℤ) : ℝ) := by
      rw [hf] at h
      exact sub_eq_zero.mp h
    have h' : Int.fract (-z) = 0 := by
      rw [Int.fract_eq_iff]
      refine ⟨le_refl 0, zero_lt_one, -⌊z⌋, ?_⟩
      rw [Int.cast_neg, sub_zero, ← hz]
    rw [h, h']
  · have hpos : 0 < Int.fract z := lt_of_le_of_ne (Int.fract_nonneg z) (Ne.symm h)
    have hlt : Int.fract z < 1 := Int.fract_lt_one z
    have h' : Int.fract (-z) = 1 - Int.fract z := by
      rw [Int.fract_eq_iff]
      refine ⟨by linarith, by linarith, -⌊z⌋ - 1, ?_⟩
      rw [hf]
      push_cast
      ring
    rw [h', min_comm]
    congr 1
    ring

/-- 已证：cdist(|y|·t) = cdist(y·t)（整数 y 可负）。 -/
theorem cdist_natAbs (y : ℤ) (t : ℝ) :
    cdist ((((y.natAbs : ℕ) : ℤ) : ℝ) * t) = cdist ((y : ℝ) * t) := by
  rcases Int.natAbs_eq y with h | h
  · rw [← h]
  · have hy : (y : ℝ) = -((((y.natAbs : ℕ) : ℤ)) : ℝ) := by exact_mod_cast h
    rw [hy, neg_mul, cdist_neg]

/-- 已证（覆盖搬运）：原列 V（有号、任意次序、可重复）的每一项取绝对值后都在 L 中，则 L 安全 ⇒ V 安全。 -/
theorem safeL_cover (N : ℕ) (V L : List ℤ)
    (hcover : ∀ y ∈ V, (((y.natAbs : ℕ) : ℤ)) ∈ L) (t : ℝ) (h : SafeL N L t) : SafeL N V t := by
  refine ⟨h.1, h.2.1, fun y hy => ?_⟩
  rw [← cdist_natAbs y t]
  exact h.2.2 _ (hcover y hy)

theorem mem_absZ {v : List ℤ} {y : ℤ} (hy : y ∈ (absList v).map (fun n : ℕ => (n : ℤ))) :
    ∃ x ∈ v, (((x.natAbs : ℕ) : ℤ)) = y := by
  unfold absList at hy
  rw [List.map_map] at hy
  obtain ⟨x, hx, hxy⟩ := List.mem_map.1 hy
  exact ⟨x, hx, hxy⟩

theorem absZ_mem {v : List ℤ} {x : ℤ} (hx : x ∈ v) :
    (((x.natAbs : ℕ) : ℤ)) ∈ (absList v).map (fun n : ℕ => (n : ℤ)) := by
  unfold absList
  exact List.mem_map.2 ⟨x.natAbs, List.mem_map.2 ⟨x, hx, rfl⟩, rfl⟩

/-- 已证：v1 以来作为显式假设的 SignInv（取绝对值不改变整数验收）现为定理。 -/
theorem signInv_holds : SignInv := by
  intro N v a D
  by_cases hb : 0 < a ∧ a < D
  · obtain ⟨ha, haD⟩ := hb
    have hD : 0 < D := lt_trans ha haD
    rcases Nat.eq_zero_or_pos N with h0 | hN
    · subst h0
      constructor
      · rintro ⟨-, -, hx⟩
        refine ⟨ha, haD, fun y hy => ?_⟩
        obtain ⟨x, hxv, -⟩ := mem_absZ hy
        have h1 := hx x hxv
        simp at h1
        exfalso
        omega
      · rintro ⟨-, -, hx⟩
        refine ⟨ha, haD, fun x hxv => ?_⟩
        have h1 := hx _ (absZ_mem hxv)
        simp at h1
        exfalso
        omega
    · rw [acceptL_iff_safeL N hN v a D ha haD, acceptL_iff_safeL N hN _ a D ha haD]
      constructor
      · intro h
        refine ⟨h.1, h.2.1, fun y hy => ?_⟩
        obtain ⟨x, hxv, rfl⟩ := mem_absZ hy
        rw [cdist_natAbs x _]
        exact h.2.2 x hxv
      · intro h
        exact safeL_cover N v _ (fun y hy => absZ_mem hy) _ h
  · constructor
    · rintro ⟨ha, haD, -⟩
      exact absurd ⟨ha, haD⟩ hb
    · rintro ⟨ha, haD, -⟩
      exact absurd ⟨ha, haD⟩ hb

/-- 已证（分支一·原地通过）：强子时间 s（门槛 1/(N−1)）先放宽到 1/N（r40_safe_mono）；
    若被删行 w 在 s 已安全，则 s 对原列 V 安全。 -/
theorem bridge_inplace (N : ℕ) (hN : 2 ≤ N) (V v : List ℤ) (w : ℤ)
    (hcover : ∀ y ∈ V, (((y.natAbs : ℕ) : ℤ)) ∈ w :: v)
    (s : ℝ) (hs : SafeL (N - 1) v s)
    (hw_ok : (1 : ℝ) / (N : ℝ) ≤ cdist ((w : ℝ) * s)) : SafeL N V s := by
  have hrel : SafeL N v s := r40_safe_mono (by omega) (Nat.sub_le N 1) hs
  apply safeL_cover N V (w :: v) hcover s
  refine ⟨hrel.1, hrel.2.1, fun x hx => ?_⟩
  rcases List.mem_cons.1 hx with rfl | hx'
  · exact hw_ok
  · exact hrel.2.2 x hx'

/-- 已证（分支二·移动成功）：w 在 s 严格不安全（m − 1/N < w s < m + 1/N），左式或右式成立
    ⇒ 沿含 s 的父分量存在 t，对原列 V 安全。 -/
theorem bridge_move (N : ℕ) (hN : 2 ≤ N) (V v : List ℤ) (hv : v ≠ []) (hpos : ∀ x ∈ v, 0 < x)
    (w : ℤ) (hw : 0 < w) (hcover : ∀ y ∈ V, (((y.natAbs : ℕ) : ℤ)) ∈ w :: v)
    (s : ℝ) (hs : SafeL (N - 1) v s) (m : ℤ)
    (h1 : (m : ℝ) - 1 / (N : ℝ) < (w : ℝ) * s) (h2 : (w : ℝ) * s < (m : ℝ) + 1 / (N : ℝ))
    (hcond : (∀ x ∈ v, (x : ℝ) * ((w : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) ≤
       (w : ℝ) * (Int.fract ((x : ℝ) * s) - 1 / (N : ℝ))) ∨
     (∀ x ∈ v, (x : ℝ) * ((m : ℝ) - (w : ℝ) * s + 1 / (N : ℝ)) ≤
       (w : ℝ) * (1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s)))) :
    ∃ t : ℝ, SafeL N V t ∧ R40Along N v s t := by
  have hrel : SafeL N v s := r40_safe_mono (by omega) (Nat.sub_le N 1) hs
  obtain ⟨t, ht, hseg⟩ := (r40_iff N hN v hv hpos s hrel w m hw h1 h2).2 hcond
  exact ⟨t, safeL_cover N V (w :: v) hcover t ht, hseg⟩

/-- 已证（分支三·双阻挡）：w 在 s 严格不安全，左右两式都不成立，且 V 中有某项绝对值为 w
    ⇒ 沿含 s 的父分量的任一 t 都不使原列 V 安全。 -/
theorem bridge_blocked (N : ℕ) (hN : 2 ≤ N) (V v : List ℤ) (hv : v ≠ []) (hpos : ∀ x ∈ v, 0 < x)
    (w : ℤ) (hw : 0 < w) (hwV : ∃ y ∈ V, (((y.natAbs : ℕ) : ℤ)) = w)
    (s : ℝ) (hs : SafeL (N - 1) v s) (m : ℤ)
    (h1 : (m : ℝ) - 1 / (N : ℝ) < (w : ℝ) * s) (h2 : (w : ℝ) * s < (m : ℝ) + 1 / (N : ℝ))
    (hno : ¬ ((∀ x ∈ v, (x : ℝ) * ((w : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) ≤
       (w : ℝ) * (Int.fract ((x : ℝ) * s) - 1 / (N : ℝ))) ∨
     (∀ x ∈ v, (x : ℝ) * ((m : ℝ) - (w : ℝ) * s + 1 / (N : ℝ)) ≤
       (w : ℝ) * (1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s))))) :
    ∀ t : ℝ, R40Along N v s t → ¬ SafeL N V t := by
  have hrel : SafeL N v s := r40_safe_mono (by omega) (Nat.sub_le N 1) hs
  intro t hseg hV
  obtain ⟨y, hy, hyw⟩ := hwV
  have hrow := hV.2.2 y hy
  rw [← cdist_natAbs y t, hyw] at hrow
  apply hno
  apply (r40_iff N hN v hv hpos s hrel w m hw h1 h2).1
  refine ⟨t, ⟨hV.1, hV.2.1, fun x hx => ?_⟩, hseg⟩
  rcases List.mem_cons.1 hx with rfl | hx'
  · exact hrow
  · exact hseg t (min_le_right s t) (le_max_right s t) x hx'

/-- 已证（分支二的整数版·左）：强子整数证书 AcceptL (N−1) v a D 经 acceptL_mono 放宽，
    带号整数左式成立 ⇒ 原列 V 的整数证书 AcceptL N V (N m − 1) (N w)。 -/
theorem bridge_move_left_int (N : ℕ) (hN : 2 ≤ N) (V v : List ℤ) (hv : v ≠ [])
    (hpos : ∀ x ∈ v, 0 < x) (w : ℤ) (hw : 0 < w)
    (hcover : ∀ y ∈ V, (((y.natAbs : ℕ) : ℤ)) ∈ w :: v)
    (a D : ℤ) (ha : 0 < a) (haD : a < D) (hs : AcceptL (N - 1) v a D) (m : ℤ)
    (hd0 : 0 ≤ (N : ℤ) * (w * a - m * D) + D)
    (hcond : ∀ x ∈ v, x * ((N : ℤ) * (w * a - m * D) + D) ≤ w * ((N : ℤ) * ((a * x) % D) - D)) :
    AcceptL N V ((N : ℤ) * m - 1) ((N : ℤ) * w) := by
  have hN0 : 0 < N := by omega
  have hrel : AcceptL N v a D := acceptL_mono (Nat.sub_le N 1) hs
  have h := reinsert_left_int N hN v hv hpos a D ha haD hrel w m hw hd0 hcond
  have ha' := h.1
  have haD' := h.2.1
  rw [acceptL_iff_safeL N hN0 (w :: v) _ _ ha' haD'] at h
  rw [acceptL_iff_safeL N hN0 V _ _ ha' haD']
  exact safeL_cover N V (w :: v) hcover _ h

/-- 已证（分支二的整数版·右）。 -/
theorem bridge_move_right_int (N : ℕ) (hN : 2 ≤ N) (V v : List ℤ) (hv : v ≠ [])
    (hpos : ∀ x ∈ v, 0 < x) (w : ℤ) (hw : 0 < w)
    (hcover : ∀ y ∈ V, (((y.natAbs : ℕ) : ℤ)) ∈ w :: v)
    (a D : ℤ) (ha : 0 < a) (haD : a < D) (hs : AcceptL (N - 1) v a D) (m : ℤ)
    (hd0 : 0 ≤ D - (N : ℤ) * (w * a - m * D))
    (hcond : ∀ x ∈ v, x * (D - (N : ℤ) * (w * a - m * D))
      ≤ w * ((N : ℤ) * (D - (a * x) % D) - D)) :
    AcceptL N V ((N : ℤ) * m + 1) ((N : ℤ) * w) := by
  have hN0 : 0 < N := by omega
  have hrel : AcceptL N v a D := acceptL_mono (Nat.sub_le N 1) hs
  have h := reinsert_right_int N hN v hv hpos a D ha haD hrel w m hw hd0 hcond
  have ha' := h.1
  have haD' := h.2.1
  rw [acceptL_iff_safeL N hN0 (w :: v) _ _ ha' haD'] at h
  rw [acceptL_iff_safeL N hN0 V _ _ ha' haD']
  exact safeL_cover N V (w :: v) hcover _ h

/-- 已证（分支一的整数版）：强子整数证书放宽后，若 w 行整数验收已通过，则原列 V 验收通过。 -/
theorem bridge_inplace_int (N : ℕ) (hN : 2 ≤ N) (V v : List ℤ) (w : ℤ)
    (hcover : ∀ y ∈ V, (((y.natAbs : ℕ) : ℤ)) ∈ w :: v)
    (a D : ℤ) (hs : AcceptL (N - 1) v a D)
    (hw_ok : D ≤ (N : ℤ) * min ((a * w) % D) (D - (a * w) % D)) : AcceptL N V a D := by
  have hN0 : 0 < N := by omega
  have hrel : AcceptL N v a D := acceptL_mono (Nat.sub_le N 1) hs
  have hwl : AcceptL N (w :: v) a D := by
    refine ⟨hrel.1, hrel.2.1, fun x hx => ?_⟩
    rcases List.mem_cons.1 hx with rfl | hx'
    · exact hw_ok
    · exact hrel.2.2 x hx'
  rw [acceptL_iff_safeL N hN0 (w :: v) a D hrel.1 hrel.2.1] at hwl
  rw [acceptL_iff_safeL N hN0 V a D hrel.1 hrel.2.1]
  exact safeL_cover N V (w :: v) hcover _ hwl

/-- 已证（共同圈号恒等式）：A = u m − w f，B = w(g+1) − v m，C = u(g+1) − v f ⇒ vA + uB = wC。 -/
theorem common_turn_identity (u v w m f g : ℤ) :
    v * (u * m - w * f) + u * (w * (g + 1) - v * m) = w * (u * (g + 1) - v * f) := by
  ring

/-- 已证：u m ≡ A、v m ≡ −B (mod w)。 -/
theorem common_turn_cong (u v w m f g : ℤ) :
    w ∣ (u * m - w * f) - u * m ∧ w ∣ (w * (g + 1) - v * m) + v * m := by
  constructor
  · exact ⟨-f, by ring⟩
  · exact ⟨g + 1, by ring⟩

/-- 已证：d ∣ u、d ∣ v ⇒ d ∣ C，且 w·d ∣ vA + uB。 -/
theorem common_turn_dvd (u v w m f g d : ℤ) (hu : d ∣ u) (hv : d ∣ v) :
    d ∣ u * (g + 1) - v * f ∧ w * d ∣ v * (u * m - w * f) + u * (w * (g + 1) - v * m) := by
  have hC : d ∣ u * (g + 1) - v * f := dvd_sub (Dvd.dvd.mul_right hu _) (Dvd.dvd.mul_right hv _)
  refine ⟨hC, ?_⟩
  rw [common_turn_identity]
  exact mul_dvd_mul_left w hC

/-- 已证：0 ≤ x < P ⇒ x % P = x；P ≤ x < 2P ⇒ x % P = x − P；−P ≤ x < 0 ⇒ x % P = x + P。 -/
theorem emod_down (x P : ℤ) (h0 : P ≤ x) (h1 : x < 2 * P) : x % P = x - P := by
  have h := Int.add_mul_emod_self (a := x - P) (b := 1) (c := P)
  have e : x - P + 1 * P = x := by ring
  rw [e] at h
  rw [h]
  exact Int.emod_eq_of_lt (by linarith) (by linarith)

theorem emod_up (x P : ℤ) (h0 : -P ≤ x) (h1 : x < 0) : x % P = x + P := by
  have h := Int.add_mul_emod_self (a := x + P) (b := -1) (c := P)
  have e : x + P + -1 * P = x := by ring
  rw [e] at h
  rw [h]
  exact Int.emod_eq_of_lt (by linarith) (by linarith)

set_option maxHeartbeats 4000000 in
/-- 已证（Neon-P2 恒等式 (A) 的整数余数版）：P = 2H，r₁、r₂ 为 uᵢ·a 模 2D 的余数（H = D），
    F(r) = min(r, P − r)。则 2·max(min(F r₁, F r₂), min(H − F r₁, H − F r₂)) + F(r₂ − r₁) + F(r₂ + r₁) = P。
    其中 F(r₂ ∓ r₁) 取模 P 后的余数；H − F(r) 为奇速加半圈（k = 1）后的折距。 -/
theorem neonA_int (H r1 r2 : ℤ) (hH : 0 < H) (h1 : 0 ≤ r1) (h1' : r1 < 2 * H)
    (h2 : 0 ≤ r2) (h2' : r2 < 2 * H) :
    2 * max (min (min r1 (2 * H - r1)) (min r2 (2 * H - r2)))
        (min (H - min r1 (2 * H - r1)) (H - min r2 (2 * H - r2)))
      + min ((r2 - r1) % (2 * H)) (2 * H - (r2 - r1) % (2 * H))
      + min ((r2 + r1) % (2 * H)) (2 * H - (r2 + r1) % (2 * H)) = 2 * H := by
  rcases le_or_lt r1 r2 with h12 | h12
  · rw [(Int.emod_eq_of_lt (by linarith) (by linarith) : (r2 - r1) % (2 * H) = r2 - r1)]
    rcases lt_or_le (r2 + r1) (2 * H) with hs | hs
    · rw [(Int.emod_eq_of_lt (by linarith) hs : (r2 + r1) % (2 * H) = r2 + r1)]
      simp only [min_def, max_def]
      split_ifs <;> omega
    · rw [emod_down (r2 + r1) (2 * H) hs (by linarith)]
      simp only [min_def, max_def]
      split_ifs <;> omega
  · rw [emod_up (r2 - r1) (2 * H) (by linarith) (by linarith)]
    rcases lt_or_le (r2 + r1) (2 * H) with hs | hs
    · rw [(Int.emod_eq_of_lt (by linarith) hs : (r2 + r1) % (2 * H) = r2 + r1)]
      simp only [min_def, max_def]
      split_ifs <;> omega
    · rw [emod_down (r2 + r1) (2 * H) hs (by linarith)]
      simp only [min_def, max_def]
      split_ifs <;> omega

/-- 已证（奇速加半圈）：0 ≤ r < 2H ⇒ F((r + H) mod 2H) = H − F(r)。 -/
theorem fold_shift (H r : ℤ) (hH : 0 < H) (h0 : 0 ≤ r) (h1 : r < 2 * H) :
    min ((r + H) % (2 * H)) (2 * H - (r + H) % (2 * H)) = H - min r (2 * H - r) := by
  rcases lt_or_le (r + H) (2 * H) with hs | hs
  · rw [(Int.emod_eq_of_lt (by linarith) hs : (r + H) % (2 * H) = r + H)]
    simp only [min_def]
    split_ifs <;> omega
  · rw [emod_down (r + H) (2 * H) hs (by linarith)]
    simp only [min_def]
    split_ifs <;> omega

end TFN
