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

/-
=====================================================================================
PT-019 TF-N · R42 · TFN_R42_v14.lean（独立合并副本，A02 Opus）
· 上方：TFN_R41_v13a.lean 逐字节原样（8a7e52b1…，A03 编译 rc=0，A00 R41 签）。
· 其后：A02 R42 段——R41-E §1 J 的两段夹界（j_upper、j_meet、j_pos、j_sandwich、j_strong）
  与 §4 第三行 X 的折距界（cdist_le_abs_sub、x_core、x_fold、x_bound_lt、x_excludes）；
  旁线 GLM 强核半径（radius_row、radius_along）。
  阻挡上界一律严格（N·A < w + u），强安全下界一律取等保留（≥ 1/(N−1)）。
不加 import；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
=====================================================================================
-/

/-! ### R42（A02）· R41-E §1 J 的两段夹界与 §4 第三行 X 的折距界（保留符号与取等） -/
namespace TFN

/-- 已证：对任意整数 k，cdist y ≤ |y − k|。 -/
theorem cdist_le_abs_sub (y : ℝ) (k : ℤ) : cdist y ≤ |y - (k : ℝ)| := by
  unfold cdist
  have hf : Int.fract y = y - ((⌊y⌋ : ℤ) : ℝ) := rfl
  rcases le_or_lt k ⌊y⌋ with hk | hk
  · have h1 : ((k : ℤ) : ℝ) ≤ ((⌊y⌋ : ℤ) : ℝ) := by exact_mod_cast hk
    have h2 : Int.fract y ≤ |y - (k : ℝ)| := by
      rw [hf]
      exact le_trans (by linarith) (le_abs_self _)
    exact le_trans (min_le_left _ _) h2
  · have hk' : ⌊y⌋ + 1 ≤ k := by omega
    have h1 : ((⌊y⌋ : ℤ) : ℝ) + 1 ≤ ((k : ℤ) : ℝ) := by exact_mod_cast hk'
    have h2 : 1 - Int.fract y ≤ |y - (k : ℝ)| := by
      rw [hf]
      exact le_trans (by linarith) (neg_le_abs _)
    exact le_trans (min_le_right _ _) h2

/-- 已证（阻挡上界，抽象形）：w > 0，w·α = A + u·e，N·A < w + u ⇒ α < 1/N + (u/w)·(1/N + e)。
    J 中 α = u s − f、e = w s − m、A = u m − w f；β 侧以 e ↦ −e、u ↦ v、A ↦ B 代入。 -/
theorem j_upper (N : ℕ) (hN : 0 < N) (u w : ℝ) (hw : 0 < w) (A α e : ℝ)
    (hdef : w * α = A + u * e) (hA : (N : ℝ) * A < w + u) :
    α < 1 / (N : ℝ) + (u / w) * (1 / (N : ℝ) + e) := by
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  have hNinv : (N : ℝ) * (1 / (N : ℝ)) = 1 := tfn_mul_div_self _ _ (ne_of_gt hNR)
  have hwu : w * ((u / w) * (1 / (N : ℝ) + e)) = u * (1 / (N : ℝ) + e) := by
    rw [← mul_assoc, tfn_mul_div_self w u (ne_of_gt hw)]
  have hwR : w * (1 / (N : ℝ) + (u / w) * (1 / (N : ℝ) + e))
      = w * (1 / (N : ℝ)) + u * (1 / (N : ℝ)) + u * e := by
    rw [mul_add, hwu]
    ring
  have hA2 : A < w * (1 / (N : ℝ)) + u * (1 / (N : ℝ)) := by
    apply lt_of_mul_lt_mul_left _ hNR.le
    have hk : (N : ℝ) * (w * (1 / (N : ℝ)) + u * (1 / (N : ℝ))) = w + u := by
      calc (N : ℝ) * (w * (1 / (N : ℝ)) + u * (1 / (N : ℝ)))
          = (w + u) * ((N : ℝ) * (1 / (N : ℝ))) := by ring
        _ = w + u := by rw [hNinv, mul_one]
    rw [hk]
    exact hA
  apply lt_of_mul_lt_mul_left _ hw.le
  rw [hwR, hdef]
  linarith

/-- 已证（X 的核心夹界，抽象形）：N ≥ 2，0 ≤ u, v ≤ w，|e| < 1/N，
    α < 1/N + (u/w)(1/N + e)，β < 1/N + (v/w)(1/N − e)，α, β ≥ 1/(N−1)
    ⇒ |α − β − e| < 1/N + 1/N − 1/(N−1)（下界取等保留，上界严格）。 -/
theorem x_core (N : ℕ) (hN : 2 ≤ N) (u v w : ℝ) (hw : 0 < w) (hu0 : 0 ≤ u) (hv0 : 0 ≤ v)
    (huw : u ≤ w) (hvw : v ≤ w) (α β e : ℝ)
    (he1 : -(1 / (N : ℝ)) < e) (he2 : e < 1 / (N : ℝ))
    (hαu : α < 1 / (N : ℝ) + (u / w) * (1 / (N : ℝ) + e))
    (hβu : β < 1 / (N : ℝ) + (v / w) * (1 / (N : ℝ) - e))
    (hαl : 1 / ((N : ℝ) - 1) ≤ α) (hβl : 1 / ((N : ℝ) - 1) ≤ β) :
    |α - β - e| < 1 / (N : ℝ) + 1 / (N : ℝ) - 1 / ((N : ℝ) - 1) := by
  have hpos1 : 0 ≤ 1 / (N : ℝ) + e := by linarith
  have hpos2 : 0 ≤ 1 / (N : ℝ) - e := by linarith
  have hr1 : u / w ≤ 1 := (div_le_one hw).2 huw
  have hr2 : v / w ≤ 1 := (div_le_one hw).2 hvw
  have hT1 : (u / w) * (1 / (N : ℝ) + e) ≤ 1 / (N : ℝ) + e := mul_le_of_le_one_left hpos1 hr1
  have hT2 : (v / w) * (1 / (N : ℝ) - e) ≤ 1 / (N : ℝ) - e := mul_le_of_le_one_left hpos2 hr2
  rw [abs_lt]
  constructor
  · linarith
  · linarith

/-- 已证（X 的折距界，整数参数）：u, v ≤ w，|w s − m| < 1/N，
    0 ≤ … 且 N(u m − w f) < w + u、N(w p − v m) < w + v（阻挡严格），
    u s − f ≥ 1/(N−1)、p − v s ≥ 1/(N−1)（强安全，取等保留）
    ⇒ cdist((u + v − w)·s) < 1/N + 1/N − 1/(N−1)。 -/
theorem x_fold (N : ℕ) (hN : 2 ≤ N) (u v w m f p : ℤ) (hw : 0 < w) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (huw : u ≤ w) (hvw : v ≤ w) (s : ℝ)
    (he1 : (m : ℝ) - 1 / (N : ℝ) < (w : ℝ) * s) (he2 : (w : ℝ) * s < (m : ℝ) + 1 / (N : ℝ))
    (hA : (N : ℤ) * (u * m - w * f) < w + u) (hB : (N : ℤ) * (w * p - v * m) < w + v)
    (hαl : 1 / ((N : ℝ) - 1) ≤ (u : ℝ) * s - (f : ℝ))
    (hβl : 1 / ((N : ℝ) - 1) ≤ (p : ℝ) - (v : ℝ) * s) :
    cdist ((((u + v - w : ℤ)) : ℝ) * s) < 1 / (N : ℝ) + 1 / (N : ℝ) - 1 / ((N : ℝ) - 1) := by
  have hN0 : 0 < N := by omega
  have hwR : (0 : ℝ) < (w : ℝ) := by exact_mod_cast hw
  have hAR : (N : ℝ) * ((u : ℝ) * (m : ℝ) - (w : ℝ) * (f : ℝ)) < (w : ℝ) + (u : ℝ) := by
    exact_mod_cast hA
  have hBR : (N : ℝ) * ((w : ℝ) * (p : ℝ) - (v : ℝ) * (m : ℝ)) < (w : ℝ) + (v : ℝ) := by
    exact_mod_cast hB
  have hdα : (w : ℝ) * ((u : ℝ) * s - (f : ℝ))
      = ((u : ℝ) * (m : ℝ) - (w : ℝ) * (f : ℝ)) + (u : ℝ) * ((w : ℝ) * s - (m : ℝ)) := by ring
  have hdβ : (w : ℝ) * ((p : ℝ) - (v : ℝ) * s)
      = ((w : ℝ) * (p : ℝ) - (v : ℝ) * (m : ℝ)) + (v : ℝ) * (-((w : ℝ) * s - (m : ℝ))) := by ring
  have hαu := j_upper N hN0 (u : ℝ) (w : ℝ) hwR _ _ _ hdα hAR
  have hβu0 := j_upper N hN0 (v : ℝ) (w : ℝ) hwR _ _ _ hdβ hBR
  have hneg : 1 / (N : ℝ) + -((w : ℝ) * s - (m : ℝ)) = 1 / (N : ℝ) - ((w : ℝ) * s - (m : ℝ)) := by ring
  rw [hneg] at hβu0
  have hu0 : (0 : ℝ) ≤ (u : ℝ) := by exact_mod_cast hu
  have hv0 : (0 : ℝ) ≤ (v : ℝ) := by exact_mod_cast hv
  have huw' : (u : ℝ) ≤ (w : ℝ) := by exact_mod_cast huw
  have hvw' : (v : ℝ) ≤ (w : ℝ) := by exact_mod_cast hvw
  have hcore := x_core N hN (u : ℝ) (v : ℝ) (w : ℝ) hwR hu0 hv0 huw' hvw'
    ((u : ℝ) * s - (f : ℝ)) ((p : ℝ) - (v : ℝ) * s) ((w : ℝ) * s - (m : ℝ))
    (by linarith) (by linarith) hαu hβu0 hαl hβl
  have hid : (((u + v - w : ℤ)) : ℝ) * s - (((f + p - m : ℤ)) : ℝ)
      = ((u : ℝ) * s - (f : ℝ)) - ((p : ℝ) - (v : ℝ) * s) - ((w : ℝ) * s - (m : ℝ)) := by
    push_cast
    ring
  have hle := cdist_le_abs_sub ((((u + v - w : ℤ)) : ℝ) * s) (f + p - m)
  rw [hid] at hle
  exact lt_of_le_of_lt hle hcore

/-- 已证：N ≥ 2 时 1/N + 1/N − 1/(N−1) < 1/N。 -/
theorem x_bound_lt (N : ℕ) (hN : 2 ≤ N) :
    1 / (N : ℝ) + 1 / (N : ℝ) - 1 / ((N : ℝ) - 1) < 1 / (N : ℝ) := by
  have h2 : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
  have hq : (0 : ℝ) < (N : ℝ) - 1 := by linarith
  have hlt : 1 / (N : ℝ) < 1 / ((N : ℝ) - 1) := one_div_lt_one_div_of_lt hq (by linarith)
  linarith

/-- 已证（第三行否决）：在 x_fold 的前提下，若原列 V 中有一项 y，|y| = |u + v − w|，
    则 s 对 V 不安全（门槛 1/N）。 -/
theorem x_excludes (N : ℕ) (hN : 2 ≤ N) (u v w m f p : ℤ) (hw : 0 < w) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (huw : u ≤ w) (hvw : v ≤ w) (s : ℝ)
    (he1 : (m : ℝ) - 1 / (N : ℝ) < (w : ℝ) * s) (he2 : (w : ℝ) * s < (m : ℝ) + 1 / (N : ℝ))
    (hA : (N : ℤ) * (u * m - w * f) < w + u) (hB : (N : ℤ) * (w * p - v * m) < w + v)
    (hαl : 1 / ((N : ℝ) - 1) ≤ (u : ℝ) * s - (f : ℝ))
    (hβl : 1 / ((N : ℝ) - 1) ≤ (p : ℝ) - (v : ℝ) * s)
    (V : List ℤ) (y : ℤ) (hy : y ∈ V) (hyx : y.natAbs = (u + v - w).natAbs) :
    ¬ SafeL N V s := by
  intro hV
  have h1 := hV.2.2 y hy
  have h2 := x_fold N hN u v w m f p hw hu hv huw hvw s he1 he2 hA hB hαl hβl
  have h3 := x_bound_lt N hN
  have e1 : cdist ((y : ℝ) * s) = cdist ((((u + v - w : ℤ)) : ℝ) * s) := by
    rw [← cdist_natAbs y s, ← cdist_natAbs (u + v - w) s, hyx]
  rw [e1] at h1
  linarith

/-- 已证（J 的会合式）：u, v ≥ 0，同一 s 上 u s − f ≥ 1/(N−1)、p − v s ≥ 1/(N−1)
    ⇒ (N − 1)(u p − v f) ≥ u + v；配 common_turn_identity 即 (N−1)(vA + uB) ≥ w(u + v)。 -/
theorem j_meet (N : ℕ) (hN : 2 ≤ N) (u v f p : ℤ) (hu : 0 ≤ u) (hv : 0 ≤ v) (s : ℝ)
    (hαl : 1 / ((N : ℝ) - 1) ≤ (u : ℝ) * s - (f : ℝ))
    (hβl : 1 / ((N : ℝ) - 1) ≤ (p : ℝ) - (v : ℝ) * s) :
    u + v ≤ ((N : ℤ) - 1) * (u * p - v * f) := by
  have h2 : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
  have hq : (0 : ℝ) < (N : ℝ) - 1 := by linarith
  have hu0 : (0 : ℝ) ≤ (u : ℝ) := by exact_mod_cast hu
  have hv0 : (0 : ℝ) ≤ (v : ℝ) := by exact_mod_cast hv
  have h1 : (u : ℝ) * (1 / ((N : ℝ) - 1)) ≤ (u : ℝ) * ((p : ℝ) - (v : ℝ) * s) :=
    mul_le_mul_of_nonneg_left hβl hu0
  have h1' : (v : ℝ) * (1 / ((N : ℝ) - 1)) ≤ (v : ℝ) * ((u : ℝ) * s - (f : ℝ)) :=
    mul_le_mul_of_nonneg_left hαl hv0
  have hid : (u : ℝ) * ((p : ℝ) - (v : ℝ) * s) + (v : ℝ) * ((u : ℝ) * s - (f : ℝ))
      = (u : ℝ) * (p : ℝ) - (v : ℝ) * (f : ℝ) := by ring
  have hsum : (u : ℝ) * (1 / ((N : ℝ) - 1)) + (v : ℝ) * (1 / ((N : ℝ) - 1))
      ≤ (u : ℝ) * (p : ℝ) - (v : ℝ) * (f : ℝ) := by linarith
  have hqinv : ((N : ℝ) - 1) * (1 / ((N : ℝ) - 1)) = 1 := tfn_mul_div_self _ _ (ne_of_gt hq)
  have hmul := mul_le_mul_of_nonneg_left hsum hq.le
  have hl : ((N : ℝ) - 1) * ((u : ℝ) * (1 / ((N : ℝ) - 1)) + (v : ℝ) * (1 / ((N : ℝ) - 1)))
      = (u : ℝ) + (v : ℝ) := by
    calc ((N : ℝ) - 1) * ((u : ℝ) * (1 / ((N : ℝ) - 1)) + (v : ℝ) * (1 / ((N : ℝ) - 1)))
        = ((u : ℝ) + (v : ℝ)) * (((N : ℝ) - 1) * (1 / ((N : ℝ) - 1))) := by ring
      _ = (u : ℝ) + (v : ℝ) := by rw [hqinv, mul_one]
  rw [hl] at hmul
  have hR : (((u + v : ℤ)) : ℝ) ≤ ((((N : ℤ) - 1) * (u * p - v * f) : ℤ) : ℝ) := by
    push_cast
    linarith
  exact_mod_cast hR

/-- 已证（J 的必要性：A, B 为正）：u ≤ w、v ≤ w，|e| < 1/N，α, β ≥ 1/(N−1)
    ⇒ 0 < u m − w f 且 0 < w p − v m。 -/
theorem j_pos (N : ℕ) (hN : 2 ≤ N) (u v w m f p : ℤ) (hw : 0 < w) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (huw : u ≤ w) (hvw : v ≤ w) (s : ℝ)
    (he1 : (m : ℝ) - 1 / (N : ℝ) < (w : ℝ) * s) (he2 : (w : ℝ) * s < (m : ℝ) + 1 / (N : ℝ))
    (hαl : 1 / ((N : ℝ) - 1) ≤ (u : ℝ) * s - (f : ℝ))
    (hβl : 1 / ((N : ℝ) - 1) ≤ (p : ℝ) - (v : ℝ) * s) :
    0 < u * m - w * f ∧ 0 < w * p - v * m := by
  have h2 : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
  have hNR : (0 : ℝ) < (N : ℝ) := by linarith
  have hq : (0 : ℝ) < (N : ℝ) - 1 := by linarith
  have hlt : 1 / (N : ℝ) < 1 / ((N : ℝ) - 1) := one_div_lt_one_div_of_lt hq (by linarith)
  have hinv : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 hNR
  have hwR : (0 : ℝ) < (w : ℝ) := by exact_mod_cast hw
  have hu0 : (0 : ℝ) ≤ (u : ℝ) := by exact_mod_cast hu
  have hv0 : (0 : ℝ) ≤ (v : ℝ) := by exact_mod_cast hv
  have huw' : (u : ℝ) ≤ (w : ℝ) := by exact_mod_cast huw
  have hvw' : (v : ℝ) ≤ (w : ℝ) := by exact_mod_cast hvw
  have hwq : (w : ℝ) * (1 / (N : ℝ)) < (w : ℝ) * (1 / ((N : ℝ) - 1)) := mul_lt_mul_of_pos_left hlt hwR
  constructor
  · -- w·α = A + u·e，u·e ≤ u/N ≤ w/N < w/(N−1) ≤ w·α
    have hdα : (w : ℝ) * ((u : ℝ) * s - (f : ℝ))
        = ((u : ℝ) * (m : ℝ) - (w : ℝ) * (f : ℝ)) + (u : ℝ) * ((w : ℝ) * s - (m : ℝ)) := by ring
    have hwα : (w : ℝ) * (1 / ((N : ℝ) - 1)) ≤ (w : ℝ) * ((u : ℝ) * s - (f : ℝ)) :=
      mul_le_mul_of_nonneg_left hαl hwR.le
    have hue : (u : ℝ) * ((w : ℝ) * s - (m : ℝ)) ≤ (u : ℝ) * (1 / (N : ℝ)) :=
      mul_le_mul_of_nonneg_left (by linarith) hu0
    have huN : (u : ℝ) * (1 / (N : ℝ)) ≤ (w : ℝ) * (1 / (N : ℝ)) :=
      mul_le_mul_of_nonneg_right huw' hinv.le
    have hR : (0 : ℝ) < (((u * m - w * f : ℤ)) : ℝ) := by
      push_cast
      linarith
    exact_mod_cast hR
  · -- w·β = B − v·e，−v·e ≤ v/N ≤ w/N < w/(N−1) ≤ w·β
    have hdβ : (w : ℝ) * ((p : ℝ) - (v : ℝ) * s)
        = ((w : ℝ) * (p : ℝ) - (v : ℝ) * (m : ℝ)) - (v : ℝ) * ((w : ℝ) * s - (m : ℝ)) := by ring
    have hwβ : (w : ℝ) * (1 / ((N : ℝ) - 1)) ≤ (w : ℝ) * ((p : ℝ) - (v : ℝ) * s) :=
      mul_le_mul_of_nonneg_left hβl hwR.le
    have hve : (v : ℝ) * (-(1 / (N : ℝ))) ≤ (v : ℝ) * ((w : ℝ) * s - (m : ℝ)) :=
      mul_le_mul_of_nonneg_left (by linarith) hv0
    have hvN : (v : ℝ) * (1 / (N : ℝ)) ≤ (w : ℝ) * (1 / (N : ℝ)) :=
      mul_le_mul_of_nonneg_right hvw' hinv.le
    have hneg : (v : ℝ) * (-(1 / (N : ℝ))) = -((v : ℝ) * (1 / (N : ℝ))) := by ring
    rw [hneg] at hve
    have hR : (0 : ℝ) < (((w * p - v * m : ℤ)) : ℝ) := by
      push_cast
      linarith
    exact_mod_cast hR

/-- 已证（J 的反向两段夹界，充分性核心）：N ≥ 4，u, v ≤ w，|e| < 1/N，阻挡严格（N A < w + u，N B < w + v），
    α, β ≥ 1/(N−1) ⇒ 1/(N−1) ≤ α < 1 − 1/(N−1) 且 1/(N−1) ≤ β < 1 − 1/(N−1)。
    由此两行在 s 上都强安全、⌊u s⌋ = f、⌊v s⌋ = p − 1（见 j_strong）。 -/
theorem j_sandwich (N : ℕ) (hN : 4 ≤ N) (u v w m f p : ℤ) (hw : 0 < w) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (huw : u ≤ w) (hvw : v ≤ w) (s : ℝ)
    (he1 : (m : ℝ) - 1 / (N : ℝ) < (w : ℝ) * s) (he2 : (w : ℝ) * s < (m : ℝ) + 1 / (N : ℝ))
    (hA : (N : ℤ) * (u * m - w * f) < w + u) (hB : (N : ℤ) * (w * p - v * m) < w + v)
    (hαl : 1 / ((N : ℝ) - 1) ≤ (u : ℝ) * s - (f : ℝ))
    (hβl : 1 / ((N : ℝ) - 1) ≤ (p : ℝ) - (v : ℝ) * s) :
    (u : ℝ) * s - (f : ℝ) < 1 - 1 / ((N : ℝ) - 1) ∧ (p : ℝ) - (v : ℝ) * s < 1 - 1 / ((N : ℝ) - 1) := by
  have hN0 : 0 < N := by omega
  have h4 : (4 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
  have hNR : (0 : ℝ) < (N : ℝ) := by linarith
  have hwR : (0 : ℝ) < (w : ℝ) := by exact_mod_cast hw
  have hAR : (N : ℝ) * ((u : ℝ) * (m : ℝ) - (w : ℝ) * (f : ℝ)) < (w : ℝ) + (u : ℝ) := by
    exact_mod_cast hA
  have hBR : (N : ℝ) * ((w : ℝ) * (p : ℝ) - (v : ℝ) * (m : ℝ)) < (w : ℝ) + (v : ℝ) := by
    exact_mod_cast hB
  have hdα : (w : ℝ) * ((u : ℝ) * s - (f : ℝ))
      = ((u : ℝ) * (m : ℝ) - (w : ℝ) * (f : ℝ)) + (u : ℝ) * ((w : ℝ) * s - (m : ℝ)) := by ring
  have hdβ : (w : ℝ) * ((p : ℝ) - (v : ℝ) * s)
      = ((w : ℝ) * (p : ℝ) - (v : ℝ) * (m : ℝ)) + (v : ℝ) * (-((w : ℝ) * s - (m : ℝ))) := by ring
  have hαu := j_upper N hN0 (u : ℝ) (w : ℝ) hwR _ _ _ hdα hAR
  have hβu := j_upper N hN0 (v : ℝ) (w : ℝ) hwR _ _ _ hdβ hBR
  have hpos1 : 0 ≤ 1 / (N : ℝ) + ((w : ℝ) * s - (m : ℝ)) := by linarith
  have hpos2 : 0 ≤ 1 / (N : ℝ) + -((w : ℝ) * s - (m : ℝ)) := by linarith
  have huw' : (u : ℝ) ≤ (w : ℝ) := by exact_mod_cast huw
  have hvw' : (v : ℝ) ≤ (w : ℝ) := by exact_mod_cast hvw
  have hT1 := mul_le_of_le_one_left hpos1 ((div_le_one hwR).2 huw')
  have hT2 := mul_le_of_le_one_left hpos2 ((div_le_one hwR).2 hvw')
  have hq4 : 4 * (1 / (N : ℝ)) ≤ 1 := by
    have h := one_div_le_one_div_of_le (by linarith : (0 : ℝ) < 4) h4
    linarith
  constructor
  · linarith
  · linarith

/-- 已证（J 的强安全与圈号）：j_sandwich 的结论下，⌊u s⌋ = f、⌊v s⌋ = p − 1，
    且两行在 s 都达强门槛 1/(N−1)。 -/
theorem j_strong (N : ℕ) (hN : 2 ≤ N) (u v f p : ℤ) (s : ℝ)
    (hαl : 1 / ((N : ℝ) - 1) ≤ (u : ℝ) * s - (f : ℝ))
    (hβl : 1 / ((N : ℝ) - 1) ≤ (p : ℝ) - (v : ℝ) * s)
    (hαu : (u : ℝ) * s - (f : ℝ) < 1 - 1 / ((N : ℝ) - 1))
    (hβu : (p : ℝ) - (v : ℝ) * s < 1 - 1 / ((N : ℝ) - 1)) :
    ⌊(u : ℝ) * s⌋ = f ∧ ⌊(v : ℝ) * s⌋ = p - 1 ∧
      1 / ((N : ℝ) - 1) ≤ cdist ((u : ℝ) * s) ∧ 1 / ((N : ℝ) - 1) ≤ cdist ((v : ℝ) * s) := by
  have h2 : (2 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
  have hq : (0 : ℝ) < (N : ℝ) - 1 := by linarith
  have hqi : (0 : ℝ) < 1 / ((N : ℝ) - 1) := one_div_pos.2 hq
  have hfu : ⌊(u : ℝ) * s⌋ = f := Int.floor_eq_iff.2 ⟨by linarith, by linarith⟩
  have hfv : ⌊(v : ℝ) * s⌋ = p - 1 :=
    Int.floor_eq_iff.2 ⟨by push_cast; linarith, by push_cast; linarith⟩
  refine ⟨hfu, hfv, ?_, ?_⟩
  · unfold cdist
    have hf : Int.fract ((u : ℝ) * s) = (u : ℝ) * s - (f : ℝ) := by
      show (u : ℝ) * s - ((⌊(u : ℝ) * s⌋ : ℤ) : ℝ) = _
      rw [hfu]
    rw [hf]
    exact le_min hαl (by linarith)
  · unfold cdist
    have hf : Int.fract ((v : ℝ) * s) = 1 - ((p : ℝ) - (v : ℝ) * s) := by
      show (v : ℝ) * s - ((⌊(v : ℝ) * s⌋ : ℤ) : ℝ) = _
      rw [hfv]
      push_cast <;> ring
    rw [hf]
    exact le_min (by linarith) (by linarith)

/-- 已证（旁线 · GLM 强核半径，单行）：x > 0，cdist(x s) ≥ T，x ≤ X，0 ≤ δ，X·δ ≤ T − 1/N，|τ − s| ≤ δ
    ⇒ cdist(x τ) ≥ 1/N（经 v12 的 move_left / move_right，等号保留）。 -/
theorem radius_row (N : ℕ) (hN : 0 < N) (x : ℤ) (hx : 0 < x) (s τ T δ X : ℝ)
    (hrow : T ≤ cdist ((x : ℝ) * s)) (hxX : (x : ℝ) ≤ X) (hδ0 : 0 ≤ δ)
    (hδ : X * δ ≤ T - 1 / (N : ℝ)) (hτ : |τ - s| ≤ δ) :
    (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * τ) := by
  have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hx
  have hX0 : (0 : ℝ) ≤ X := le_trans hxR.le hxX
  have hXδ : 0 ≤ X * δ := mul_nonneg hX0 hδ0
  have hT : (1 : ℝ) / (N : ℝ) ≤ T := by linarith
  have hrow' : (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * s) := le_trans hT hrow
  have hc : cdist ((x : ℝ) * s) = min (Int.fract ((x : ℝ) * s)) (1 - Int.fract ((x : ℝ) * s)) := rfl
  rw [hc] at hrow
  have hfr : T ≤ Int.fract ((x : ℝ) * s) := le_trans hrow (min_le_left _ _)
  have hfr' : T ≤ 1 - Int.fract ((x : ℝ) * s) := le_trans hrow (min_le_right _ _)
  obtain ⟨hτ1, hτ2⟩ := abs_le.1 hτ
  rcases le_total τ s with hts | hst
  · have hd0 : 0 ≤ s - τ := by linarith
    have hxd : (x : ℝ) * (s - τ) ≤ X * δ := mul_le_mul hxX (by linarith) hd0 hX0
    have h := move_left N hN x hx s (s - τ) hrow' hd0 (by linarith)
    rw [show s - (s - τ) = τ by ring] at h
    exact h
  · have hd0 : 0 ≤ τ - s := by linarith
    have hxd : (x : ℝ) * (τ - s) ≤ X * δ := mul_le_mul hxX (by linarith) hd0 hX0
    have h := move_right N hN x hx s (τ - s) hrow' hd0 (by linarith)
    rw [show s + (τ - s) = τ by ring] at h
    exact h

/-- 已证（旁线 · 强核半径，列表）：强子时间 s 上每行 cdist ≥ T，各行 ≤ X，X·δ ≤ T − 1/N，
    则 |t − s| ≤ δ 的任一 t 都满足 R40Along N v s t，即放宽分量包含 [s − δ, s + δ]，|J| ≥ 2δ。 -/
theorem radius_along (N : ℕ) (hN : 0 < N) (v : List ℤ) (hpos : ∀ x ∈ v, 0 < x) (s T δ X : ℝ)
    (hstrong : ∀ x ∈ v, T ≤ cdist ((x : ℝ) * s)) (hX : ∀ x ∈ v, (x : ℝ) ≤ X) (hδ0 : 0 ≤ δ)
    (hδ : X * δ ≤ T - 1 / (N : ℝ)) (t : ℝ) (ht : |t - s| ≤ δ) : R40Along N v s t := by
  intro τ h1 h2 x hx
  obtain ⟨ht1, ht2⟩ := abs_le.1 ht
  have hτ : |τ - s| ≤ δ := by
    rcases le_total s t with hst | hts
    · rw [min_eq_left hst] at h1
      rw [max_eq_right hst] at h2
      exact abs_le.2 ⟨by linarith, by linarith⟩
    · rw [min_eq_right hts] at h1
      rw [max_eq_left hts] at h2
      exact abs_le.2 ⟨by linarith, by linarith⟩
  exact radius_row N hN x (hpos x hx) s τ T δ X (hstrong x hx) (hX x hx) hδ0 hδ hτ

end TFN

/-
=====================================================================================
PT-019 TF-N · R43 · TFN_R43_v15.lean（独立合并副本，A02 Opus）
· 上方：TFN_R42_v14.lean 逐字节原样（15729d4a…，A03 编译 rc=0，A00 R42 签）。
· 其后：A02 R43 段——
  同一行双挡：neon_P_iff（(P) 的整数等价形）、same_row_length（严格长度界 (N−2)i < 2u）、
  neon_P_gcd（i/g 为奇数时 N·g < 2u − (N−2)i）；
  图层：ClosedSet、closed_three（非空封闭失败集至少三个位置，抽象条件定理）、
  syncStep / syncIter、syncStep_sub、closed_sub_syncStep、closed_sub_syncIter、syncStep_fix_closed、
  filter_len_lt_of_ne、syncIter_stable（同步删除至多 |F| 轮达固定点，固定点封闭且含一切封闭集）。
不加 import；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
=====================================================================================
-/

/-! ### R43（A02）· 同一行双挡的严格长度界（Neon (P)）与封闭失败集的图层 -/
namespace TFN

/-- 已证（Neon (P) 的整数形）：同一行 u 的放宽弧 [(f+1/N)/u, (f+1−1/N)/u] 两端都严格落在
    被删行 i 的开禁弧 ((m−1/N)/i, (m+1/N)/i) 内，乘开即
      u(N m − 1) < i(N f + 1) 且 i(N f + N − 1) < u(N m + 1)，
    它当且仅当 |N·(i(2f+1) − 2u m)| < 2u − (N−2)i。 -/
theorem neon_P_iff (N i u m f : ℤ) :
    (u * (N * m - 1) < i * (N * f + 1) ∧ i * (N * f + N - 1) < u * (N * m + 1)) ↔
      |N * (i * (2 * f + 1) - 2 * u * m)| < 2 * u - (N - 2) * i := by
  have e1 : 2 * (i * (N * f + 1) - u * (N * m - 1))
      = (2 * u - (N - 2) * i) + N * (i * (2 * f + 1) - 2 * u * m) := by ring
  have e2 : 2 * (u * (N * m + 1) - i * (N * f + N - 1))
      = (2 * u - (N - 2) * i) - N * (i * (2 * f + 1) - 2 * u * m) := by ring
  rw [abs_lt]
  constructor
  · rintro ⟨h1, h2⟩
    constructor
    · linarith
    · linarith
  · rintro ⟨h1, h2⟩
    constructor
    · linarith
    · linarith

/-- 已证（同一行双挡的严格长度界）：上式两端包含 ⇒ (N − 2)·i < 2u。
    等价地，(N−2)·i ≥ 2u 时同一行不能同时封住两端（Neon 门槛 i ≥ … 的整数形）。 -/
theorem same_row_length (N i u m f : ℤ)
    (h1 : u * (N * m - 1) < i * (N * f + 1)) (h2 : i * (N * f + N - 1) < u * (N * m + 1)) :
    (N - 2) * i < 2 * u := by
  have h := (neon_P_iff N i u m f).1 ⟨h1, h2⟩
  have h0 := abs_nonneg (N * (i * (2 * f + 1) - 2 * u * m))
  linarith

/-- 已证（(P) 的 gcd 加强）：i = g·i′、u = g·u′，g > 0，i′ = 2k + 1 为奇数，N > 0，
    同一行双挡成立 ⇒ N·g < 2u − (N−2)i。理由：i(2f+1) − 2u m = g·(奇数) ≠ 0。 -/
theorem neon_P_gcd (N g k u' m f : ℤ) (hN : 0 < N) (hg : 0 < g)
    (h1 : (g * u') * (N * m - 1) < (g * (2 * k + 1)) * (N * f + 1))
    (h2 : (g * (2 * k + 1)) * (N * f + N - 1) < (g * u') * (N * m + 1)) :
    N * g < 2 * (g * u') - (N - 2) * (g * (2 * k + 1)) := by
  have hP := (neon_P_iff N (g * (2 * k + 1)) (g * u') m f).1 ⟨h1, h2⟩
  have hD : (g * (2 * k + 1)) * (2 * f + 1) - 2 * (g * u') * m
      = g * (2 * (2 * k * f + k + f - u' * m) + 1) := by ring
  rw [hD] at hP
  generalize hK : 2 * k * f + k + f - u' * m = K at hP
  have hodd : 1 ≤ |2 * K + 1| := by
    rcases le_or_lt 0 K with hk | hk
    · rw [abs_of_nonneg (by omega)]
      omega
    · rw [abs_of_neg (by omega)]
      omega
  have habs : |N * (g * (2 * K + 1))| = N * (g * |2 * K + 1|) := by
    rw [abs_mul, abs_mul, abs_of_pos hN, abs_of_pos hg]
  rw [habs] at hP
  have hNg : N * (g * 1) ≤ N * (g * |2 * K + 1|) :=
    mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_left hodd hg.le) hN.le
  rw [mul_one] at hNg
  linarith

/-! #### 图层（抽象）：位置 ι、出边表 H、速度 sp；封闭失败集、同步删除固定点 -/

/-- 封闭：F 中每点的全部出边都留在 F。 -/
def ClosedSet {ι : Type} (H : ι → List ι) (F : List ι) : Prop :=
  ∀ i ∈ F, ∀ j ∈ H i, j ∈ F

/-- 已证（非空封闭失败集至少三个位置，抽象条件定理）。前提逐项分开：
    hF 非空；hpos 速度为正；hH 出边非空（强点存在且失败时 H 非空）；hself 无自环；hcl 封闭；
    hdouble 同一行双挡的长度界：若 i 的全部出边都指向同一点 u，则 (N−2)·sp i < 2·sp u
    （由 same_row_length 给出；「H(i) = {u} ⇒ 每个放宽分量两端都由 u 决定 ⇒ 包含式」这一步
    依实数分量定义，未在此形式化，列为外部前提）。N ≥ 4 ⇒ F 中有三个两两相异的位置。 -/
theorem closed_three {ι : Type} (N : ℤ) (hN : 4 ≤ N) (F : List ι) (hF : F ≠ [])
    (H : ι → List ι) (sp : ι → ℤ) (hpos : ∀ i ∈ F, 0 < sp i)
    (hH : ∀ i ∈ F, H i ≠ []) (hself : ∀ i ∈ F, i ∉ H i) (hcl : ClosedSet H F)
    (hdouble : ∀ i ∈ F, ∀ u, (∀ j ∈ H i, j = u) → (N - 2) * sp i < 2 * sp u) :
    ∃ a ∈ F, ∃ b ∈ F, ∃ c ∈ F, a ≠ b ∧ a ≠ c ∧ b ≠ c := by
  obtain ⟨i, hi, hmax⟩ := exists_max_of_ne_nil (fun x => ((sp x : ℤ) : ℝ)) F hF
  by_contra hno
  obtain ⟨j, hj⟩ := List.exists_mem_of_ne_nil (H i) (hH i hi)
  have hjF : j ∈ F := hcl i hi j hj
  have hji : j ≠ i := by
    intro e
    rw [e] at hj
    exact hself i hi hj
  have hall : ∀ k ∈ H i, k = j := by
    intro k hk
    by_contra hkj
    have hkF : k ∈ F := hcl i hi k hk
    have hki : k ≠ i := by
      intro e
      rw [e] at hk
      exact hself i hi hk
    exact hno ⟨i, hi, j, hjF, k, hkF, fun e => hji e.symm, fun e => hki e.symm, fun e => hkj e.symm⟩
  have hd := hdouble i hi j hall
  have hle : sp j ≤ sp i := by
    have h : ((sp j : ℤ) : ℝ) ≤ ((sp i : ℤ) : ℝ) := hmax j hjF
    exact_mod_cast h
  have hp := hpos i hi
  have h2 : 2 * sp i ≤ (N - 2) * sp i := mul_le_mul_of_nonneg_right (by omega) hp.le
  linarith

/-- 同步删除一步：保留出边全在 F 内的点（CYCLE-NOTE §3 的 Fₖ₊₁）。 -/
def syncStep {ι : Type} [DecidableEq ι] (H : ι → List ι) (F : List ι) : List ι :=
  F.filter (fun i => decide (∀ j ∈ H i, j ∈ F))

/-- k 次同步删除。 -/
def syncIter {ι : Type} [DecidableEq ι] (H : ι → List ι) : ℕ → List ι → List ι
  | 0, F => F
  | k + 1, F => syncIter H k (syncStep H F)

/-- 已证：同步删除只删不增。 -/
theorem syncStep_sub {ι : Type} [DecidableEq ι] (H : ι → List ι) (F : List ι) :
    ∀ x ∈ syncStep H F, x ∈ F := by
  intro x hx
  unfold syncStep at hx
  exact (List.mem_filter.1 hx).1

/-- 已证：任一封闭集若含于 F，则含于 syncStep F。 -/
theorem closed_sub_syncStep {ι : Type} [DecidableEq ι] (H : ι → List ι) (F G : List ι)
    (hG : ClosedSet H G) (hGF : ∀ x ∈ G, x ∈ F) : ∀ x ∈ G, x ∈ syncStep H F := by
  intro x hx
  unfold syncStep
  rw [List.mem_filter]
  refine ⟨hGF x hx, ?_⟩
  exact decide_eq_true (fun j hj => hGF j (hG x hx j hj))

/-- 已证：任一封闭集若含于 F，则含于每一轮 syncIter k F（故含于固定点：最大封闭集）。 -/
theorem closed_sub_syncIter {ι : Type} [DecidableEq ι] (H : ι → List ι) (G : List ι)
    (hG : ClosedSet H G) : ∀ (k : ℕ) (F : List ι), (∀ x ∈ G, x ∈ F) → ∀ x ∈ G, x ∈ syncIter H k F
  | 0, F, hGF => hGF
  | k + 1, F, hGF => closed_sub_syncIter H G hG k (syncStep H F) (closed_sub_syncStep H F G hG hGF)

/-- 已证：固定点（syncStep F = F）本身封闭。 -/
theorem syncStep_fix_closed {ι : Type} [DecidableEq ι] (H : ι → List ι) (F : List ι)
    (hfix : syncStep H F = F) : ClosedSet H F := by
  intro i hi j hj
  rw [← hfix] at hi
  unfold syncStep at hi
  have h := (List.mem_filter.1 hi).2
  exact (of_decide_eq_true h) j hj

/-- 已证：过滤若改变列表则严格变短。 -/
theorem filter_len_lt_of_ne {α : Type} (p : α → Bool) :
    ∀ l : List α, l.filter p ≠ l → (l.filter p).length < l.length
  | [], h => absurd rfl h
  | a :: l, h => by
      by_cases hp : p a = true
      · rw [List.filter_cons_of_pos hp] at h ⊢
        have hne : l.filter p ≠ l := by
          intro e
          apply h
          rw [e]
        have := filter_len_lt_of_ne p l hne
        simp only [List.length_cons]
        omega
      · rw [List.filter_cons_of_neg hp]
        have := List.length_filter_le p l
        simp only [List.length_cons]
        omega

/-- 已证：同步删除至多 |F| 轮达到固定点。 -/
theorem syncIter_stable {ι : Type} [DecidableEq ι] (H : ι → List ι) :
    ∀ (n : ℕ) (F : List ι), F.length ≤ n →
      ∃ k, k ≤ F.length ∧ syncStep H (syncIter H k F) = syncIter H k F
  | 0, F, hn => by
      refine ⟨0, Nat.zero_le _, ?_⟩
      have hF : F = [] := List.eq_nil_of_length_eq_zero (by omega)
      subst hF
      rfl
  | n + 1, F, hn => by
      by_cases hfix : syncStep H F = F
      · exact ⟨0, Nat.zero_le _, hfix⟩
      · have hlt : (syncStep H F).length < F.length := by
          unfold syncStep at hfix ⊢
          exact filter_len_lt_of_ne _ F hfix
        obtain ⟨k, hk, hks⟩ := syncIter_stable H n (syncStep H F) (by omega)
        exact ⟨k + 1, by omega, hks⟩

end TFN

/-
=====================================================================================
PT-019 TF-N · R44 · TFN_R44_v16.lean（独立合并副本，A02 Opus）
· 上方：TFN_R43_v15.lean 逐字节原样（9a0ef0cc…，A03 编译 rc=0，A00 R43 签）。
· 其后：A02 R44 段——R43-E §2 主机制的抽象有限计数形式：
  （一）同轨道比较引理 (1)：catG（格组串接）、onlyB（恰好只有 i 不达标）、fixOK / grpOK（固定行全过）；
       compare_lower：max(0, d − Σ_{u∈M, u≠i} b_u) · X_d ≤ Y_i（自然数截断减法即 max(0,·)）；
       compare_upper：若只坏 i 的点都满足某谓词 P、每组 P 至多 u 格，则 Y_i ≤ u · X_d
       （P = bad i 为原强票版；P = 父门槛坏为 R43-E「更强的失败必要式」的混合版）；
       orbit_edge：同一 Ω、同一格组 ⇒ lⱼ·Y_i ≤ u_i·Y_j（交叉乘积形，(2) 的边）；
  （二）权积循环判准 (2)：chainGe / chainSome / chainEnd / wA / wB；
       chain_mul（沿链 Πa·Y(起) ≤ Πb·Y(终)）、chain_mul_lt（任一步严格且权为正 ⇒ 严格）；
       cycle_gain（Πa > Πb、起点 Y > 0 ⇒ 矛盾）、cycle_strict（Πa ≥ Πb、任一步严格 ⇒ 矛盾）、
       cycle_tight（权积恰为 1 或更大的环上每一步都取等）；
       edge_strict、delta_identity（A00 开轮式 (Δ)）、seed_pos、filter_len_pos（首组种子给正性）。
  外部前提（由实数/分量侧提供，此处逐项列为假设，不内建）：
       hperm 各模数的格组串接是同一轨道 Ω 的排列；hsize 每组恰 d 格；hconst 固定行在组内达标与否一致；
       hvote 每个移动行每组坏格 ≤ b_v（R15 票界）；hnone 反设 Ω 上无全达标点；hR 行分固定/移动；
       hP / hPvote 混合版的父门槛（由 ¬G(i) 提供）。
不加 import；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
=====================================================================================
-/

/-! ### R44（A02）· 同轨道比较引理 (1) 与权积循环判准 (2)（抽象有限计数） -/
namespace TFN

/-! #### 列表计数小引理 -/

/-- 已证：逐项 ≤ 的映射和 ≤。 -/
theorem sum_map_le_sum_map {β : Type} (f g : β → ℕ) :
    ∀ l : List β, (∀ x ∈ l, f x ≤ g x) → (l.map f).sum ≤ (l.map g).sum
  | [], _ => by simp
  | x :: l, h => by
      have h1 := h x (List.mem_cons.2 (Or.inl rfl))
      have h2 := sum_map_le_sum_map f g l (fun y hy => h y (List.mem_cons.2 (Or.inr hy)))
      simp only [List.map_cons, List.sum_cons]
      omega

/-- 格组串接（各组依次接起来）。 -/
def catG : List (List ℕ) → List ℕ
  | [] => []
  | g :: gs => g ++ catG gs

/-- 已证：串接后的过滤长度等于各组过滤长度之和。 -/
theorem catG_filter_len (P : ℕ → Bool) :
    ∀ gs : List (List ℕ),
      ((catG gs).filter P).length = (gs.map (fun g => (g.filter P).length)).sum
  | [] => by simp [catG]
  | g :: gs => by
      have ih := catG_filter_len P gs
      simp only [catG, List.filter_append, List.length_append, List.map_cons, List.sum_cons]
      omega

/-- 已证：组内的点在串接内。 -/
theorem mem_catG (k : ℕ) (g : List ℕ) : ∀ (gs : List (List ℕ)), g ∈ gs → k ∈ g → k ∈ catG gs
  | [], hg, _ => by simp at hg
  | h :: gs, hg, hk => by
      show k ∈ h ++ catG gs
      rw [List.mem_append]
      rcases List.mem_cons.1 hg with e | e
      · left
        rw [← e]
        exact hk
      · right
        exact mem_catG k g gs e hk

/-- 已证：列上每点 q 或 r 为真 ⇒ 列长 ≤ 两者过滤长度之和。 -/
theorem len_le_filter_add (l : List ℕ) (q r : ℕ → Bool) (h : ∀ k ∈ l, q k = true ∨ r k = true) :
    l.length ≤ (l.filter q).length + (l.filter r).length := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have ih' := ih (fun k hk => h k (List.mem_cons.2 (Or.inr hk)))
    rw [List.filter_cons, List.filter_cons]
    rcases h a (List.mem_cons.2 (Or.inl rfl)) with hq | hr
    · by_cases hr : r a = true <;> simp [hq, hr] <;> omega
    · by_cases hq : q a = true <;> simp [hq, hr] <;> omega

/-- 已证：列上 p ⇒ q，则 p 的过滤长度 ≤ q 的过滤长度。 -/
theorem filter_len_mono (l : List ℕ) (p q : ℕ → Bool) (h : ∀ k ∈ l, p k = true → q k = true) :
    (l.filter p).length ≤ (l.filter q).length := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have ih' := ih (fun k hk => h k (List.mem_cons.2 (Or.inr hk)))
    rw [List.filter_cons, List.filter_cons]
    by_cases hp : p a = true
    · have hq := h a (List.mem_cons.2 (Or.inl rfl)) hp
      simp [hp, hq] <;> omega
    · by_cases hq : q a = true <;> simp [hp, hq] <;> omega

/-- 已证：列上 p 处处为假 ⇒ 过滤长度为 0。 -/
theorem filter_len_zero (l : List ℕ) (p : ℕ → Bool) (h : ∀ k ∈ l, p k = false) :
    (l.filter p).length = 0 := by
  induction l with
  | nil => simp
  | cons a l ih =>
    have ha := h a (List.mem_cons.2 (Or.inl rfl))
    have hna : ¬ p a = true := by simp [ha]
    rw [List.filter_cons_of_neg hna]
    exact ih (fun k hk => h k (List.mem_cons.2 (Or.inr hk)))

/-- 已证：有一个成员满足 x ⇒ 过滤长度为正（首组种子给 X_d ≥ 1）。 -/
theorem filter_len_pos {β : Type} (x : β → Bool) :
    ∀ (gs : List β) (g : β), g ∈ gs → x g = true → 0 < (gs.filter x).length
  | [], g, hg, _ => by simp at hg
  | a :: gs, g, hg, hx => by
      by_cases ha : x a = true
      · rw [List.filter_cons_of_pos ha]
        simp
      · rw [List.filter_cons_of_neg ha]
        rcases List.mem_cons.1 hg with e | e
        · rw [e] at hx
          exact absurd hx ha
        · exact filter_len_pos x gs g e hx

/-- 已证：满足 x 的组 y ≥ l ⇒ Σ y ≥ l ·（满足 x 的组数）。 -/
theorem sum_ge_mul_count {β : Type} (x : β → Bool) (y : β → ℕ) (l : ℕ) :
    ∀ gs : List β, (∀ g ∈ gs, x g = true → l ≤ y g) →
      l * (gs.filter x).length ≤ (gs.map y).sum
  | [], _ => by simp
  | g :: gs, h => by
      have ih := sum_ge_mul_count x y l gs (fun g' hg' => h g' (List.mem_cons.2 (Or.inr hg')))
      by_cases hx : x g = true
      · have h1 := h g (List.mem_cons.2 (Or.inl rfl)) hx
        rw [List.filter_cons_of_pos hx]
        simp only [List.length_cons, List.map_cons, List.sum_cons]
        rw [mul_add, mul_one]
        omega
      · rw [List.filter_cons_of_neg hx]
        simp only [List.map_cons, List.sum_cons]
        omega

/-- 已证：满足 x 的组 y ≤ b、其余组 y = 0 ⇒ Σ y ≤ b ·（满足 x 的组数）。 -/
theorem sum_le_mul_count {β : Type} (x : β → Bool) (y : β → ℕ) (b : ℕ) :
    ∀ gs : List β, (∀ g ∈ gs, x g = true → y g ≤ b) → (∀ g ∈ gs, x g = false → y g = 0) →
      (gs.map y).sum ≤ b * (gs.filter x).length
  | [], _, _ => by simp
  | g :: gs, h1, h0 => by
      have ih := sum_le_mul_count x y b gs (fun g' hg' => h1 g' (List.mem_cons.2 (Or.inr hg')))
        (fun g' hg' => h0 g' (List.mem_cons.2 (Or.inr hg')))
      by_cases hx : x g = true
      · have hy := h1 g (List.mem_cons.2 (Or.inl rfl)) hx
        rw [List.filter_cons_of_pos hx]
        simp only [List.length_cons, List.map_cons, List.sum_cons]
        rw [mul_add, mul_one]
        omega
      · have hy := h0 g (List.mem_cons.2 (Or.inl rfl)) (by simpa using hx)
        rw [List.filter_cons_of_neg hx]
        simp only [List.map_cons, List.sum_cons]
        omega

/-! #### （一）同轨道比较引理 (1) -/

/-- 「恰好只有 i 未达标」：i 坏，且 R 中每个不等于 i 的行都不坏。 -/
def onlyB {ι : Type} [DecidableEq ι] (R : List ι) (bad : ι → ℕ → Bool) (i : ι) (k : ℕ) : Bool :=
  bad i k && R.all (fun v => decide (v = i) || !bad v k)

/-- 固定行在点 k 全部达标。 -/
def fixOK {ι : Type} (W : List ι) (bad : ι → ℕ → Bool) (k : ℕ) : Bool :=
  W.all (fun w => !bad w k)

/-- 格组 g 内固定行处处全部达标（X_d 计这种组）。 -/
def grpOK {ι : Type} (W : List ι) (bad : ι → ℕ → Bool) (g : List ℕ) : Bool :=
  g.all (fixOK W bad)

/-- 已证：只坏 i 的点上 i 确实坏。 -/
theorem onlyB_bad {ι : Type} [DecidableEq ι] (R : List ι) (bad : ι → ℕ → Bool) (i : ι) (k : ℕ)
    (h : onlyB R bad i k = true) : bad i k = true := by
  unfold onlyB at h
  rw [Bool.and_eq_true] at h
  exact h.1

/-- 已证：固定行有一个不过（且 i 不是固定行）⇒ 该点不是「只坏 i」。 -/
theorem onlyB_false_of_fix {ι : Type} [DecidableEq ι] (R W : List ι) (bad : ι → ℕ → Bool)
    (i : ι) (k : ℕ) (hWR : ∀ w ∈ W, w ∈ R) (hiW : i ∉ W) (hk : fixOK W bad k = false) :
    onlyB R bad i k = false := by
  by_contra hc
  have hc' : onlyB R bad i k = true := by simpa using hc
  unfold onlyB at hc'
  rw [Bool.and_eq_true, List.all_eq_true] at hc'
  have hfix : fixOK W bad k = true := by
    unfold fixOK
    rw [List.all_eq_true]
    intro w hw
    have hwi : w ≠ i := fun e => hiW (by rw [← e]; exact hw)
    have hw' := hc'.2 w (hWR w hw)
    simpa [hwi] using hw'
  rw [hk] at hfix
  exact absurd hfix (by simp)

/-- 已证（逐点二分）：固定行全过、某行坏 ⇒ 要么只坏 i，要么 i 以外某个移动行坏。 -/
theorem cover_split {ι : Type} [DecidableEq ι] (R W M : List ι) (bad : ι → ℕ → Bool)
    (i : ι) (k : ℕ) (hR : ∀ v ∈ R, v ∈ W ∨ v ∈ M) (hfix : fixOK W bad k = true)
    (hcov : ∃ v ∈ R, bad v k = true) :
    onlyB R bad i k = true ∨ anyBad ((M.filter (fun u => !decide (u = i))).map bad) k = true := by
  by_cases ho : anyBad ((M.filter (fun u => !decide (u = i))).map bad) k = true
  · exact Or.inr ho
  · left
    have hfix' : ∀ w ∈ W, bad w k = false := by
      intro w hw
      unfold fixOK at hfix
      rw [List.all_eq_true] at hfix
      simpa using hfix w hw
    have hno : ∀ u ∈ M, u ≠ i → bad u k = false := by
      intro u hu hui
      by_contra hb
      apply ho
      unfold anyBad
      rw [List.any_eq_true]
      refine ⟨bad u, ?_, ?_⟩
      · rw [List.mem_map]
        exact ⟨u, List.mem_filter.2 ⟨hu, by simpa using hui⟩, rfl⟩
      · simpa using hb
    obtain ⟨v, hvR, hv⟩ := hcov
    have hvi : v = i := by
      by_contra hvi
      rcases hR v hvR with hw | hm
      · rw [hfix' v hw] at hv
        exact absurd hv (by simp)
      · rw [hno v hm hvi] at hv
        exact absurd hv (by simp)
    rw [hvi] at hv
    unfold onlyB
    rw [Bool.and_eq_true, List.all_eq_true]
    refine ⟨hv, ?_⟩
    intro w hwR
    by_cases hwi : w = i
    · simp [hwi]
    · rcases hR w hwR with hw | hm
      · simp [hwi, hfix' w hw]
      · simp [hwi, hno w hm hwi]

/-- 已证（单组下界）：固定行全过的组 g，组内每点都有行不过（反设无全达标点），
    每个移动行在 g 内坏格 ≤ b ⇒ 只坏 i 的格数 ≥ |g| − Σ_{u∈M, u≠i} b_u（截断减法）。 -/
theorem group_lower {ι : Type} [DecidableEq ι] (R W M : List ι) (bad : ι → ℕ → Bool) (i : ι)
    (b : ι → ℕ) (g : List ℕ) (hR : ∀ v ∈ R, v ∈ W ∨ v ∈ M) (hok : grpOK W bad g = true)
    (hcov : ∀ k ∈ g, ∃ v ∈ R, bad v k = true)
    (hvote : ∀ u ∈ M, (g.filter (bad u)).length ≤ b u) :
    g.length - ((M.filter (fun u => !decide (u = i))).map b).sum
      ≤ (g.filter (onlyB R bad i)).length := by
  have hsplit : g.length ≤ (g.filter (onlyB R bad i)).length
      + (g.filter (anyBad ((M.filter (fun u => !decide (u = i))).map bad))).length := by
    apply len_le_filter_add
    intro k hk
    have hfix : fixOK W bad k = true := by
      unfold grpOK at hok
      rw [List.all_eq_true] at hok
      exact hok k hk
    exact cover_split R W M bad i k hR hfix (hcov k hk)
  have hun := filter_anyBad_le g ((M.filter (fun u => !decide (u = i))).map bad)
  have hsum : (((M.filter (fun u => !decide (u = i))).map bad).map
      (fun P => (g.filter P).length)).sum ≤ ((M.filter (fun u => !decide (u = i))).map b).sum := by
    rw [List.map_map]
    apply sum_map_le_sum_map
    intro u hu
    exact hvote u (List.mem_filter.1 hu).1
  omega

/-- 已证（R43-E (1) 下界）：Ω 为同一平移轨道（点以 ℕ 编号），gs 为 d 格组的划分（串接是 Ω 的排列，每组 d 格）；
    反设 Ω 上每点都有行不过；每个移动行每组坏格 ≤ b_v。则
      max(0, d − Σ_{u∈M, u≠i} b_u) · X_d ≤ Y_i，
    X_d 为固定行全过的组数，Y_i 为 Ω 中只坏 i 的点数。 -/
theorem compare_lower {ι : Type} [DecidableEq ι] (R W M : List ι) (bad : ι → ℕ → Bool) (i : ι)
    (b : ι → ℕ) (d : ℕ) (Ω : List ℕ) (gs : List (List ℕ))
    (hperm : (catG gs).Perm Ω) (hsize : ∀ g ∈ gs, g.length = d)
    (hR : ∀ v ∈ R, v ∈ W ∨ v ∈ M)
    (hnone : ∀ k ∈ Ω, ∃ v ∈ R, bad v k = true)
    (hvote : ∀ g ∈ gs, ∀ u ∈ M, (g.filter (bad u)).length ≤ b u) :
    (d - ((M.filter (fun u => !decide (u = i))).map b).sum) * (gs.filter (grpOK W bad)).length
      ≤ (Ω.filter (onlyB R bad i)).length := by
  have hY : (Ω.filter (onlyB R bad i)).length
      = (gs.map (fun g => (g.filter (onlyB R bad i)).length)).sum :=
    ((hperm.filter (onlyB R bad i)).length_eq).symm.trans (catG_filter_len (onlyB R bad i) gs)
  rw [hY]
  apply sum_ge_mul_count
  intro g hg hok
  have h := group_lower R W M bad i b g hR hok
    (fun k hk => hnone k ((hperm.mem_iff).1 (mem_catG k g gs hg hk))) (hvote g hg)
  rw [hsize g hg] at h
  exact h

/-- 已证（R43-E (1) 上界，带支配谓词）：固定行在每组内达标与否一致（hconst），i 不是固定行；
    Ω 中只坏 i 的点都满足 P，且每组 P 至多 u 格 ⇒ Y_i ≤ u · X_d。
    P = bad i、u = b_i 即原式右半；P =「i 未达父门槛」、u = 父票界即混合版上界（前提 hP 由 ¬G(i) 提供）。 -/
theorem compare_upper {ι : Type} [DecidableEq ι] (R W : List ι) (bad : ι → ℕ → Bool) (i : ι)
    (P : ℕ → Bool) (u : ℕ) (Ω : List ℕ) (gs : List (List ℕ))
    (hperm : (catG gs).Perm Ω) (hWR : ∀ w ∈ W, w ∈ R) (hiW : i ∉ W)
    (hconst : ∀ g ∈ gs, ∀ k ∈ g, ∀ k' ∈ g, fixOK W bad k = fixOK W bad k')
    (hP : ∀ k ∈ Ω, onlyB R bad i k = true → P k = true)
    (hPvote : ∀ g ∈ gs, (g.filter P).length ≤ u) :
    (Ω.filter (onlyB R bad i)).length ≤ u * (gs.filter (grpOK W bad)).length := by
  have hY : (Ω.filter (onlyB R bad i)).length
      = (gs.map (fun g => (g.filter (onlyB R bad i)).length)).sum :=
    ((hperm.filter (onlyB R bad i)).length_eq).symm.trans (catG_filter_len (onlyB R bad i) gs)
  rw [hY]
  apply sum_le_mul_count
  · intro g hg _
    show (g.filter (onlyB R bad i)).length ≤ u
    have h1 : (g.filter (onlyB R bad i)).length ≤ (g.filter P).length :=
      filter_len_mono g _ _ (fun k hk ho => hP k ((hperm.mem_iff).1 (mem_catG k g gs hg hk)) ho)
    exact le_trans h1 (hPvote g hg)
  · intro g hg hnok
    show (g.filter (onlyB R bad i)).length = 0
    have hall : ∀ k ∈ g, fixOK W bad k = false := by
      intro k hk
      by_contra hk'
      have hk'' : fixOK W bad k = true := by simpa using hk'
      have hgood : grpOK W bad g = true := by
        unfold grpOK
        rw [List.all_eq_true]
        intro k' hk2
        rw [← hconst g hg k hk k' hk2]
        exact hk''
      rw [hnok] at hgood
      exact absurd hgood (by simp)
    apply filter_len_zero
    intro k hk
    exact onlyB_false_of_fix R W bad i k hWR hiW (hall k hk)

/-- 已证：两条比较式共用同一 X ⇒ 交叉乘积边 l·Y_i ≤ b·Y_j。 -/
theorem edge_of_compare (Yi Yj X b l : ℕ) (hi : Yi ≤ b * X) (hj : l * X ≤ Yj) :
    l * Yi ≤ b * Yj :=
  calc l * Yi ≤ l * (b * X) := Nat.mul_le_mul (le_refl l) hi
    _ = b * (l * X) := by ring
    _ ≤ b * Yj := Nat.mul_le_mul (le_refl b) hj

/-- 已证（R43-E (2) 的一条边，同一 Ω、同一 d 格组）：
    lⱼ · Y_i ≤ u_i · Y_j，其中 lⱼ = max(0, d − Σ_{v∈M, v≠j} b_v)，u_i 为 i 的（强或父）票界。 -/
theorem orbit_edge {ι : Type} [DecidableEq ι] (R W M : List ι) (bad : ι → ℕ → Bool) (i j : ι)
    (b : ι → ℕ) (P : ℕ → Bool) (u d : ℕ) (Ω : List ℕ) (gs : List (List ℕ))
    (hperm : (catG gs).Perm Ω) (hsize : ∀ g ∈ gs, g.length = d)
    (hR : ∀ v ∈ R, v ∈ W ∨ v ∈ M) (hWR : ∀ w ∈ W, w ∈ R) (hiW : i ∉ W)
    (hconst : ∀ g ∈ gs, ∀ k ∈ g, ∀ k' ∈ g, fixOK W bad k = fixOK W bad k')
    (hnone : ∀ k ∈ Ω, ∃ v ∈ R, bad v k = true)
    (hvote : ∀ g ∈ gs, ∀ v ∈ M, (g.filter (bad v)).length ≤ b v)
    (hP : ∀ k ∈ Ω, onlyB R bad i k = true → P k = true)
    (hPvote : ∀ g ∈ gs, (g.filter P).length ≤ u) :
    (d - ((M.filter (fun v => !decide (v = j))).map b).sum) * (Ω.filter (onlyB R bad i)).length
      ≤ u * (Ω.filter (onlyB R bad j)).length :=
  edge_of_compare _ _ _ _ _
    (compare_upper R W bad i P u Ω gs hperm hWR hiW hconst hP hPvote)
    (compare_lower R W M bad j b d Ω gs hperm hsize hR hnone hvote)

/-- 已证：原强票版的支配谓词（P = bad i）满足 hP。 -/
theorem onlyB_dom {ι : Type} [DecidableEq ι] (R : List ι) (bad : ι → ℕ → Bool) (i : ι)
    (Ω : List ℕ) : ∀ k ∈ Ω, onlyB R bad i k = true → bad i k = true :=
  fun k _ h => onlyB_bad R bad i k h

/-- 已证（首组种子的正性）：l > 0、X ≥ 1、l·X ≤ Y ⇒ Y > 0。 -/
theorem seed_pos (Y X l : ℕ) (hl : 0 < l) (hX : 0 < X) (h : l * X ≤ Y) : 0 < Y :=
  lt_of_lt_of_le (mul_pos hl hX) h

/-- 已证（A00 开轮式 (Δ)）：u·Yⱼ − l·Yᵢ = u·(Yⱼ − l·X) + l·(u·X − Yᵢ)。 -/
theorem delta_identity (u l Yi Yj X : ℤ) :
    u * Yj - l * Yi = u * (Yj - l * X) + l * (u * X - Yi) := by ring

/-- 已证（严格边）：u, l > 0，两条比较式中任一严格（Aⱼ > 0 或 Bᵢ > 0）⇒ l·Y_i < u·Y_j。 -/
theorem edge_strict (Yi Yj X u l : ℕ) (hu : 0 < u) (hl : 0 < l) (hi : Yi ≤ u * X)
    (hj : l * X ≤ Yj) (hs : l * X < Yj ∨ Yi < u * X) : l * Yi < u * Yj := by
  rcases hs with h | h
  · calc l * Yi ≤ l * (u * X) := Nat.mul_le_mul (le_refl l) hi
      _ = u * (l * X) := by ring
      _ < u * Yj := mul_lt_mul_of_pos_left h hu
  · calc l * Yi < l * (u * X) := mul_lt_mul_of_pos_left h hl
      _ = u * (l * X) := by ring
      _ ≤ u * Yj := Nat.mul_le_mul (le_refl u) hj

/-! #### （二）权积循环判准 (2) -/

/-- 链：每步 s = (下一点, a, b) 表示 a·Y(当前) ≤ b·Y(下一点)（a = lⱼ，b = 出发行票界）。 -/
def chainGe {ι : Type} (Y : ι → ℕ) : ι → List (ι × ℕ × ℕ) → Prop
  | _, [] => True
  | i, s :: rest => s.2.1 * Y i ≤ s.2.2 * Y s.1 ∧ chainGe Y s.1 rest

/-- 链上至少一步严格。 -/
def chainSome {ι : Type} (Y : ι → ℕ) : ι → List (ι × ℕ × ℕ) → Prop
  | _, [] => False
  | i, s :: rest => s.2.1 * Y i < s.2.2 * Y s.1 ∨ chainSome Y s.1 rest

/-- 链的终点。 -/
def chainEnd {ι : Type} : ι → List (ι × ℕ × ℕ) → ι
  | i, [] => i
  | _, s :: rest => chainEnd s.1 rest

/-- 分子积 Π a。 -/
def wA {ι : Type} : List (ι × ℕ × ℕ) → ℕ
  | [] => 1
  | s :: rest => s.2.1 * wA rest

/-- 分母积 Π b。 -/
def wB {ι : Type} : List (ι × ℕ × ℕ) → ℕ
  | [] => 1
  | s :: rest => s.2.2 * wB rest

/-- 已证：各 a > 0 ⇒ Π a > 0。 -/
theorem wA_pos {ι : Type} : ∀ steps : List (ι × ℕ × ℕ), (∀ s ∈ steps, 0 < s.2.1) → 0 < wA steps
  | [], _ => Nat.one_pos
  | s :: rest, h => by
      have h1 := h s (List.mem_cons.2 (Or.inl rfl))
      have h2 := wA_pos rest (fun t ht => h t (List.mem_cons.2 (Or.inr ht)))
      show 0 < s.2.1 * wA rest
      exact mul_pos h1 h2

/-- 已证（沿链放大）：Π a · Y(起点) ≤ Π b · Y(终点)。 -/
theorem chain_mul {ι : Type} (Y : ι → ℕ) :
    ∀ (steps : List (ι × ℕ × ℕ)) (i : ι), chainGe Y i steps →
      wA steps * Y i ≤ wB steps * Y (chainEnd i steps)
  | [], _, _ => le_refl _
  | s :: rest, i, h => by
      simp only [chainGe] at h
      obtain ⟨h1, h2⟩ := h
      have ih := chain_mul Y rest s.1 h2
      simp only [wA, wB, chainEnd]
      calc s.2.1 * wA rest * Y i = wA rest * (s.2.1 * Y i) := by ring
        _ ≤ wA rest * (s.2.2 * Y s.1) := Nat.mul_le_mul (le_refl _) h1
        _ = s.2.2 * (wA rest * Y s.1) := by ring
        _ ≤ s.2.2 * (wB rest * Y (chainEnd s.1 rest)) := Nat.mul_le_mul (le_refl _) ih
        _ = s.2.2 * wB rest * Y (chainEnd s.1 rest) := by ring

/-- 已证（严格放大）：各 a, b > 0，且链上某一步严格 ⇒ Π a · Y(起点) < Π b · Y(终点)。 -/
theorem chain_mul_lt {ι : Type} (Y : ι → ℕ) :
    ∀ (steps : List (ι × ℕ × ℕ)) (i : ι), chainGe Y i steps →
      (∀ s ∈ steps, 0 < s.2.1) → (∀ s ∈ steps, 0 < s.2.2) → chainSome Y i steps →
      wA steps * Y i < wB steps * Y (chainEnd i steps)
  | [], _, _, _, _, hs => (hs : False).elim
  | s :: rest, i, h, hA, hB, hs => by
      simp only [chainGe] at h
      obtain ⟨h1, h2⟩ := h
      have hA' : ∀ t ∈ rest, 0 < t.2.1 := fun t ht => hA t (List.mem_cons.2 (Or.inr ht))
      have hB' : ∀ t ∈ rest, 0 < t.2.2 := fun t ht => hB t (List.mem_cons.2 (Or.inr ht))
      have hb : 0 < s.2.2 := hB s (List.mem_cons.2 (Or.inl rfl))
      have hpa : 0 < wA rest := wA_pos rest hA'
      have ihle := chain_mul Y rest s.1 h2
      simp only [chainSome] at hs
      simp only [wA, wB, chainEnd]
      rcases hs with hs | hs
      · calc s.2.1 * wA rest * Y i = wA rest * (s.2.1 * Y i) := by ring
          _ < wA rest * (s.2.2 * Y s.1) := mul_lt_mul_of_pos_left hs hpa
          _ = s.2.2 * (wA rest * Y s.1) := by ring
          _ ≤ s.2.2 * (wB rest * Y (chainEnd s.1 rest)) := Nat.mul_le_mul (le_refl _) ihle
          _ = s.2.2 * wB rest * Y (chainEnd s.1 rest) := by ring
      · have ihlt := chain_mul_lt Y rest s.1 h2 hA' hB' hs
        calc s.2.1 * wA rest * Y i = wA rest * (s.2.1 * Y i) := by ring
          _ ≤ wA rest * (s.2.2 * Y s.1) := Nat.mul_le_mul (le_refl _) h1
          _ = s.2.2 * (wA rest * Y s.1) := by ring
          _ < s.2.2 * (wB rest * Y (chainEnd s.1 rest)) := mul_lt_mul_of_pos_left ihlt hb
          _ = s.2.2 * wB rest * Y (chainEnd s.1 rest) := by ring

/-- 已证（R43-E (2) 循环判准）：环回到起点 i，Π a > Π b（即 Π λ > 1，λ = a/b），Y(i) > 0 ⇒ 矛盾。
    Y(i) > 0 由首组种子给出（seed_pos：lⱼ > 0 且 X_d ≥ 1，取环从 j 起）。 -/
theorem cycle_gain {ι : Type} (Y : ι → ℕ) (steps : List (ι × ℕ × ℕ)) (i : ι)
    (h : chainGe Y i steps) (hcyc : chainEnd i steps = i)
    (hgain : wB steps < wA steps) (hY : 0 < Y i) : False := by
  have hm := chain_mul Y steps i h
  rw [hcyc] at hm
  have hlt : wB steps * Y i < wA steps * Y i := mul_lt_mul_of_pos_right hgain hY
  exact (not_le.2 hlt) hm

/-- 已证（积 ≥ 1 且一步严格）：Π a ≥ Π b，各 a, b > 0，环上某一步严格 ⇒ 矛盾（不需 Y > 0）。 -/
theorem cycle_strict {ι : Type} (Y : ι → ℕ) (steps : List (ι × ℕ × ℕ)) (i : ι)
    (h : chainGe Y i steps) (hcyc : chainEnd i steps = i) (hle : wB steps ≤ wA steps)
    (hA : ∀ s ∈ steps, 0 < s.2.1) (hB : ∀ s ∈ steps, 0 < s.2.2)
    (hs : chainSome Y i steps) : False := by
  have hm := chain_mul_lt Y steps i h hA hB hs
  rw [hcyc] at hm
  have h2 : wB steps * Y i ≤ wA steps * Y i := Nat.mul_le_mul hle (le_refl _)
  exact absurd (lt_of_lt_of_le hm h2) (lt_irrefl _)

/-- 已证（权积恰为 1 迫使每一步取等）：在 cycle_strict 的前提下（去掉 hs），环上没有任何严格步。 -/
theorem cycle_tight {ι : Type} (Y : ι → ℕ) (steps : List (ι × ℕ × ℕ)) (i : ι)
    (h : chainGe Y i steps) (hcyc : chainEnd i steps = i) (hle : wB steps ≤ wA steps)
    (hA : ∀ s ∈ steps, 0 < s.2.1) (hB : ∀ s ∈ steps, 0 < s.2.2) :
    ¬ chainSome Y i steps :=
  fun hs => cycle_strict Y steps i h hcyc hle hA hB hs

end TFN

/-
=====================================================================================
PT-019 TF-N · R45 · TFN_R45_v17.lean（独立合并副本，A02 Opus）
· 上方：TFN_R44_v16.lean 逐字节原样（b606746b…，A03 编译 rc=0，A00 R44 签）。
· 其后：A02 R45 段——
  （甲）实数强点、同圈父段与最近出口（等号明写），接 v16 的 hP：
       safeL_sub、along_refl、inplace_G（原地接回，t = s）；
       near_exit_left / near_exit_right：W·(e ± 1/N) ≤ xᵢ·(1/M − 1/N) ⇒ 显式 t′ = s ∓ E/xᵢ 对 xᵢ :: v 安全、
         cdist(xᵢ t′) = 1/N（接触等号）、且 [s, t′] 上保留行全程放宽安全（R40Along）；
       near_exit（|e| 形）、notG_bound（¬G ⇒ xᵢ(1/M − 1/N) < W(1/N − |e|)，即 ‖xᵢ s‖ < cᵢ）、G_of_big（cᵢ ≤ 0 ⇒ G）；
       badR、hP_of_notG：在 ¬G(i) 下，v16 compare_upper 的前提 hP（只坏 i ⇒ i 未达父门槛）成立。
  （乙）主链骨架（第一环留作前提，其余全部为已证定理）：
       GAt、AllFail、PrimL、FirstRing、EN、normL；
       exists_G（全员 ¬G 不可能 ⇒ ∃ i, G(i)）、safe_of_G、gAt_of_head；
       E_distinct（相异正列：本原 ⇒ 第一环 + E_{N−1}；非本原 ⇒ 除公因数）、E_step、E_upto、E_all；
       tfn_of_firstRing：FirstRing + E₂ + E₃ + Extract_N 完备（hC）⇒ 每个输入都有整数证书。
  外部前提只有四项，全部写在 tfn_of_firstRing 的签名里：FirstRing（第一环）、EN 2、EN 3（已签小 N）、
  hC（R36 Extract_N 的完备性；算法本体不在 Lean 内）。
不加 import；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
=====================================================================================
-/

/-! ### R45（A02）·（甲）最近出口与 hP 接线 ·（乙）主链骨架 -/
namespace TFN

/-! #### （甲）实数强点、同圈父段与最近出口 -/

/-- 已证：L₁ 的成员都在 L₂ 中，则 L₂ 安全 ⇒ L₁ 安全（安全只看成员）。 -/
theorem safeL_sub (N : ℕ) (L1 L2 : List ℤ) (h : ∀ x ∈ L1, x ∈ L2) (t : ℝ)
    (hs : SafeL N L2 t) : SafeL N L1 t :=
  ⟨hs.1, hs.2.1, fun x hx => hs.2.2 x (h x hx)⟩

/-- 已证：退化线段 [s, s] 上的放宽安全即 s 本身安全。 -/
theorem along_refl (N : ℕ) (c : List ℤ) (s : ℝ) (hs : SafeL N c s) : R40Along N c s s := by
  intro τ h1 h2 x hx
  rw [min_self] at h1
  rw [max_self] at h2
  have he : τ = s := le_antisymm h2 h1
  rw [he]
  exact hs.2.2 x hx

/-- 已证（原地接回，t = s）：强点 s（门槛 M ≤ N）上被删行已达 1/N ⇒ s 对 xᵢ :: v 安全，且线段退化。 -/
theorem inplace_G (M N : ℕ) (hM : 0 < M) (hMN : M ≤ N) (v : List ℤ) (s : ℝ) (hs : SafeL M v s)
    (xi : ℤ) (hok : (1 : ℝ) / (N : ℝ) ≤ cdist ((xi : ℝ) * s)) :
    SafeL N (xi :: v) s ∧ R40Along N v s s := by
  have hsN : SafeL N v s := r40_safe_mono hM hMN hs
  refine ⟨⟨hsN.1, hsN.2.1, fun x hx => ?_⟩, along_refl N v s hsN⟩
  rcases List.mem_cons.1 hx with e | e
  · rw [e]
    exact hok
  · exact hsN.2.2 x e

/-- 已证（最近出口·左，等号明写）：强点 s（门槛 M），保留行为正且 ≤ W，e = xᵢ s − m，E = e + 1/N ≥ 0。
    若 W·E ≤ xᵢ·(1/M − 1/N)，则 t′ = s − E/xᵢ 满足：对 xᵢ :: v 安全；cdist(xᵢ t′) = 1/N（恰接触）；
    且 [t′, s] 上保留行全程放宽安全。理由：每个保留行至少有 1/M − 1/N 的相位余量，左移量 x·E/xᵢ ≤ W·E/xᵢ。 -/
theorem near_exit_left (M N : ℕ) (hM : 0 < M) (hMN : M ≤ N) (hN : 2 ≤ N) (v : List ℤ)
    (hv : v ≠ []) (hpos : ∀ x ∈ v, 0 < x) (W : ℤ) (hW : ∀ x ∈ v, x ≤ W) (s : ℝ)
    (hs : SafeL M v s) (xi m : ℤ) (hxi : 0 < xi)
    (hd0 : 0 ≤ (xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ))
    (hgap : (W : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ))
      ≤ (xi : ℝ) * (1 / (M : ℝ) - 1 / (N : ℝ))) :
    SafeL N (xi :: v) (s - ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ)) ∧
      cdist ((xi : ℝ) * (s - ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))) = 1 / (N : ℝ) ∧
      R40Along N v s (s - ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ)) := by
  have hsN : SafeL N v s := r40_safe_mono hM hMN hs
  have hxiR : (0 : ℝ) < (xi : ℝ) := by exact_mod_cast hxi
  have hcond : ∀ x ∈ v, (x : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ))
      ≤ (xi : ℝ) * (Int.fract ((x : ℝ) * s) - 1 / (N : ℝ)) := by
    intro x hx
    have hxW : (x : ℝ) ≤ (W : ℝ) := by exact_mod_cast hW x hx
    have hc : 1 / (M : ℝ) ≤ cdist ((x : ℝ) * s) := hs.2.2 x hx
    have hcd : cdist ((x : ℝ) * s)
        = min (Int.fract ((x : ℝ) * s)) (1 - Int.fract ((x : ℝ) * s)) := rfl
    rw [hcd] at hc
    have hcf : 1 / (M : ℝ) ≤ Int.fract ((x : ℝ) * s) := le_trans hc (min_le_left _ _)
    have k1 : (x : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ))
        ≤ (W : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) :=
      mul_le_mul_of_nonneg_right hxW hd0
    have k2 : (xi : ℝ) * (1 / (M : ℝ) - 1 / (N : ℝ))
        ≤ (xi : ℝ) * (Int.fract ((x : ℝ) * s) - 1 / (N : ℝ)) :=
      mul_le_mul_of_nonneg_left (by linarith) hxiR.le
    linarith
  obtain ⟨hsafe, hcon⟩ := reinsert_left N hN v hv hpos s hsN xi m hxi hd0 hcond
  refine ⟨hsafe, hcon, ?_⟩
  have hdd : 0 ≤ ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ) := div_nonneg hd0 hxiR.le
  have hWd : (W : ℝ) * (((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))
      ≤ 1 / (M : ℝ) - 1 / (N : ℝ) := by
    apply le_of_mul_le_mul_left _ hxiR
    have hE : (xi : ℝ) * (((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))
        = (xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ) := tfn_mul_div_self _ _ hxiR.ne'
    calc (xi : ℝ) * ((W : ℝ) * (((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ)))
        = (W : ℝ) * ((xi : ℝ) * (((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ))) := by ring
      _ = (W : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) := by rw [hE]
      _ ≤ (xi : ℝ) * (1 / (M : ℝ) - 1 / (N : ℝ)) := hgap
  exact radius_along N (by omega) v hpos s (1 / (M : ℝ))
    (((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ)) / (xi : ℝ)) (W : ℝ)
    (fun x hx => hs.2.2 x hx) (fun x hx => by exact_mod_cast hW x hx) hdd hWd _
    (abs_le.2 ⟨by linarith, by linarith⟩)

/-- 已证（最近出口·右，等号明写）：E′ = m − xᵢ s + 1/N ≥ 0，W·E′ ≤ xᵢ·(1/M − 1/N)
    ⇒ t′ = s + E′/xᵢ 对 xᵢ :: v 安全，cdist(xᵢ t′) = 1/N，[s, t′] 上保留行全程放宽安全。 -/
theorem near_exit_right (M N : ℕ) (hM : 0 < M) (hMN : M ≤ N) (hN : 2 ≤ N) (v : List ℤ)
    (hv : v ≠ []) (hpos : ∀ x ∈ v, 0 < x) (W : ℤ) (hW : ∀ x ∈ v, x ≤ W) (s : ℝ)
    (hs : SafeL M v s) (xi m : ℤ) (hxi : 0 < xi)
    (hd0 : 0 ≤ (m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ))
    (hgap : (W : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ))
      ≤ (xi : ℝ) * (1 / (M : ℝ) - 1 / (N : ℝ))) :
    SafeL N (xi :: v) (s + ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ)) ∧
      cdist ((xi : ℝ) * (s + ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ))) = 1 / (N : ℝ) ∧
      R40Along N v s (s + ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ)) := by
  have hsN : SafeL N v s := r40_safe_mono hM hMN hs
  have hxiR : (0 : ℝ) < (xi : ℝ) := by exact_mod_cast hxi
  have hcond : ∀ x ∈ v, (x : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ))
      ≤ (xi : ℝ) * (1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s)) := by
    intro x hx
    have hxW : (x : ℝ) ≤ (W : ℝ) := by exact_mod_cast hW x hx
    have hc : 1 / (M : ℝ) ≤ cdist ((x : ℝ) * s) := hs.2.2 x hx
    have hcd : cdist ((x : ℝ) * s)
        = min (Int.fract ((x : ℝ) * s)) (1 - Int.fract ((x : ℝ) * s)) := rfl
    rw [hcd] at hc
    have hcf : 1 / (M : ℝ) ≤ 1 - Int.fract ((x : ℝ) * s) := le_trans hc (min_le_right _ _)
    have k1 : (x : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ))
        ≤ (W : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) :=
      mul_le_mul_of_nonneg_right hxW hd0
    have k2 : (xi : ℝ) * (1 / (M : ℝ) - 1 / (N : ℝ))
        ≤ (xi : ℝ) * (1 - 1 / (N : ℝ) - Int.fract ((x : ℝ) * s)) :=
      mul_le_mul_of_nonneg_left (by linarith) hxiR.le
    linarith
  obtain ⟨hsafe, hcon⟩ := reinsert_right N hN v hv hpos s hsN xi m hxi hd0 hcond
  refine ⟨hsafe, hcon, ?_⟩
  have hdd : 0 ≤ ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ) := div_nonneg hd0 hxiR.le
  have hWd : (W : ℝ) * (((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ))
      ≤ 1 / (M : ℝ) - 1 / (N : ℝ) := by
    apply le_of_mul_le_mul_left _ hxiR
    have hE : (xi : ℝ) * (((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ))
        = (m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ) := tfn_mul_div_self _ _ hxiR.ne'
    calc (xi : ℝ) * ((W : ℝ) * (((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ)))
        = (W : ℝ) * ((xi : ℝ) * (((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ))) := by ring
      _ = (W : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) := by rw [hE]
      _ ≤ (xi : ℝ) * (1 / (M : ℝ) - 1 / (N : ℝ)) := hgap
  exact radius_along N (by omega) v hpos s (1 / (M : ℝ))
    (((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ)) / (xi : ℝ)) (W : ℝ)
    (fun x hx => hs.2.2 x hx) (fun x hx => by exact_mod_cast hW x hx) hdd hWd _
    (abs_le.2 ⟨by linarith, by linarith⟩)

/-- 已证（最近出口，|e| 形）：|xᵢ s − m| ≤ 1/N 且 W·(1/N − |xᵢ s − m|) ≤ xᵢ·(1/M − 1/N)
    ⇒ 存在 t：对 xᵢ :: v 安全、cdist(xᵢ t) = 1/N、[s, t] 上保留行放宽安全（向近端出口）。 -/
theorem near_exit (M N : ℕ) (hM : 0 < M) (hMN : M ≤ N) (hN : 2 ≤ N) (v : List ℤ)
    (hv : v ≠ []) (hpos : ∀ x ∈ v, 0 < x) (W : ℤ) (hW : ∀ x ∈ v, x ≤ W) (s : ℝ)
    (hs : SafeL M v s) (xi m : ℤ) (hxi : 0 < xi)
    (he : |(xi : ℝ) * s - (m : ℝ)| ≤ 1 / (N : ℝ))
    (hgap : (W : ℝ) * (1 / (N : ℝ) - |(xi : ℝ) * s - (m : ℝ)|)
      ≤ (xi : ℝ) * (1 / (M : ℝ) - 1 / (N : ℝ))) :
    ∃ t : ℝ, SafeL N (xi :: v) t ∧ cdist ((xi : ℝ) * t) = 1 / (N : ℝ) ∧ R40Along N v s t := by
  rcases le_total ((xi : ℝ) * s - (m : ℝ)) 0 with hneg | hnn
  · rw [abs_of_nonpos hneg] at he hgap
    have hd0 : 0 ≤ (xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ) := by linarith
    have hg : (W : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ))
        ≤ (xi : ℝ) * (1 / (M : ℝ) - 1 / (N : ℝ)) := by
      have e1 : (W : ℝ) * ((xi : ℝ) * s - (m : ℝ) + 1 / (N : ℝ))
          = (W : ℝ) * (1 / (N : ℝ) - -((xi : ℝ) * s - (m : ℝ))) := by ring
      rw [e1]
      exact hgap
    obtain ⟨h1, h2, h3⟩ := near_exit_left M N hM hMN hN v hv hpos W hW s hs xi m hxi hd0 hg
    exact ⟨_, h1, h2, h3⟩
  · rw [abs_of_nonneg hnn] at he hgap
    have hd0 : 0 ≤ (m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ) := by linarith
    have hg : (W : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ))
        ≤ (xi : ℝ) * (1 / (M : ℝ) - 1 / (N : ℝ)) := by
      have e1 : (W : ℝ) * ((m : ℝ) - (xi : ℝ) * s + 1 / (N : ℝ))
          = (W : ℝ) * (1 / (N : ℝ) - ((xi : ℝ) * s - (m : ℝ))) := by ring
      rw [e1]
      exact hgap
    obtain ⟨h1, h2, h3⟩ := near_exit_right M N hM hMN hN v hv hpos W hW s hs xi m hxi hd0 hg
    exact ⟨_, h1, h2, h3⟩

/-- 已证（A00 开轮的 cᵢ 界，清分母形）：若从强点 s 出发接不回（不存在同圈父段上的安全 t），
    且 |xᵢ s − m| ≤ 1/N，则 xᵢ·(1/M − 1/N) < W·(1/N − |xᵢ s − m|)。
    M = q = N − 1 时即 ‖xᵢ s‖ < cᵢ = 1/N − xᵢ/(N q W)。 -/
theorem notG_bound (M N : ℕ) (hM : 0 < M) (hMN : M ≤ N) (hN : 2 ≤ N) (v : List ℤ)
    (hv : v ≠ []) (hpos : ∀ x ∈ v, 0 < x) (W : ℤ) (hW : ∀ x ∈ v, x ≤ W) (s : ℝ)
    (hs : SafeL M v s) (xi m : ℤ) (hxi : 0 < xi)
    (he : |(xi : ℝ) * s - (m : ℝ)| ≤ 1 / (N : ℝ))
    (hnot : ¬ ∃ t : ℝ, SafeL N (xi :: v) t ∧ R40Along N v s t) :
    (xi : ℝ) * (1 / (M : ℝ) - 1 / (N : ℝ)) < (W : ℝ) * (1 / (N : ℝ) - |(xi : ℝ) * s - (m : ℝ)|) := by
  by_contra hc
  apply hnot
  obtain ⟨t, h1, _, h3⟩ :=
    near_exit M N hM hMN hN v hv hpos W hW s hs xi m hxi he (le_of_not_lt hc)
  exact ⟨t, h1, h3⟩

/-- 已证（cᵢ ≤ 0 当场接回）：W ≥ 0，W·(1/N) ≤ xᵢ·(1/M − 1/N)，|xᵢ s − m| ≤ 1/N ⇒ 能接回。 -/
theorem G_of_big (M N : ℕ) (hM : 0 < M) (hMN : M ≤ N) (hN : 2 ≤ N) (v : List ℤ)
    (hv : v ≠ []) (hpos : ∀ x ∈ v, 0 < x) (W : ℤ) (hW0 : 0 ≤ W) (hW : ∀ x ∈ v, x ≤ W) (s : ℝ)
    (hs : SafeL M v s) (xi m : ℤ) (hxi : 0 < xi)
    (he : |(xi : ℝ) * s - (m : ℝ)| ≤ 1 / (N : ℝ))
    (hbig : (W : ℝ) * (1 / (N : ℝ)) ≤ (xi : ℝ) * (1 / (M : ℝ) - 1 / (N : ℝ))) :
    ∃ t : ℝ, SafeL N (xi :: v) t ∧ cdist ((xi : ℝ) * t) = 1 / (N : ℝ) ∧ R40Along N v s t := by
  have hWR : (0 : ℝ) ≤ (W : ℝ) := by exact_mod_cast hW0
  have ha : 0 ≤ |(xi : ℝ) * s - (m : ℝ)| := abs_nonneg _
  have hle : (W : ℝ) * (1 / (N : ℝ) - |(xi : ℝ) * s - (m : ℝ)|) ≤ (W : ℝ) * (1 / (N : ℝ)) :=
    mul_le_mul_of_nonneg_left (by linarith) hWR
  exact near_exit M N hM hMN hN v hv hpos W hW s hs xi m hxi he (le_trans hle hbig)

/-- 几何坏格谓词：轨道第 k 点 tm k 上，速度 x 未达门槛 1/T。 -/
noncomputable def badR (T : ℕ) (tm : ℕ → ℝ) (x : ℤ) (k : ℕ) : Bool :=
  decide (cdist ((x : ℝ) * tm k) < 1 / (T : ℝ))

/-- 已证（接 v16 的 hP）：行表 R，c 为删去 i 后的保留行（成员都在 R 且 ≠ i）；轨道点都在 (0,1)。
    若 i 从任何强点都接不回（¬G(i)，原地也不行），则 Ω 上「只坏 i」（强门槛 M）的点上，
    i 必未达父门槛 N。即 compare_upper 取 P = badR N tm i 时的前提 hP。 -/
theorem hP_of_notG (M N : ℕ) (hM : 0 < M) (hMN : M ≤ N) (R c : List ℤ) (i : ℤ) (tm : ℕ → ℝ)
    (Ω : List ℕ) (hc : ∀ x ∈ c, x ∈ R ∧ x ≠ i) (ht : ∀ k ∈ Ω, 0 < tm k ∧ tm k < 1)
    (hnotG : ∀ s : ℝ, SafeL M c s → ¬ ∃ t : ℝ, SafeL N (i :: c) t ∧ R40Along N c s t) :
    ∀ k ∈ Ω, onlyB R (badR M tm) i k = true → badR N tm i k = true := by
  intro k hk ho
  unfold onlyB at ho
  rw [Bool.and_eq_true, List.all_eq_true] at ho
  have hstr : SafeL M c (tm k) := by
    refine ⟨(ht k hk).1, (ht k hk).2, fun x hx => ?_⟩
    have h1 := ho.2 x (hc x hx).1
    have hxi : x ≠ i := (hc x hx).2
    have h2 : badR M tm x k = false := by simpa [hxi] using h1
    unfold badR at h2
    exact not_lt.1 (of_decide_eq_false h2)
  by_contra hcon
  have h3 : badR N tm i k = false := by simpa using hcon
  unfold badR at h3
  have hiok : (1 : ℝ) / (N : ℝ) ≤ cdist ((i : ℝ) * tm k) := not_lt.1 (of_decide_eq_false h3)
  obtain ⟨hsafe, hseg⟩ := inplace_G M N hM hMN c (tm k) hstr i hiok
  exact hnotG (tm k) hstr ⟨tm k, hsafe, hseg⟩

/-! #### （乙）主链骨架：全员 ¬G 不可能 ⇒ ∃ i, G(i) ⇒ E 归纳 ⇒ Extract_N ⇒ TF-N -/

/-- G：v = a ++ w :: b 删去 w；子列 a ++ b 在门槛 N−1 有强点 s，父题有安全点 t，
    且 s 与 t 之间子列全程放宽安全（同圈父段）。 -/
def GAt (N : ℕ) (a b : List ℤ) (w : ℤ) : Prop :=
  ∃ s t : ℝ, SafeL (N - 1) (a ++ b) s ∧ SafeL N (a ++ w :: b) t ∧ R40Along N (a ++ b) s t

/-- 全员失败：每个删法都接不回。 -/
def AllFail (N : ℕ) (v : List ℤ) : Prop :=
  ∀ (a b : List ℤ) (w : ℤ), v = a ++ w :: b → ¬ GAt N a b w

/-- 本原：没有 ≥ 2 的公因数。 -/
def PrimL (v : List ℤ) : Prop :=
  ∀ d : ℤ, 2 ≤ d → ¬ ∀ x ∈ v, d ∣ x

/-- 第一环（R45 唯一目标，此处为前提）：N ≥ 4，本原相异正速度 v（长 N−1），
    每个删法都有强点（各 Sᵢ 非空）⇒ 不可能全员失败。 -/
def FirstRing : Prop :=
  ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
    PrimL v →
    (∀ (a b : List ℤ) (w : ℤ), v = a ++ w :: b → ∃ s : ℝ, SafeL (N - 1) (a ++ b) s) →
    ¬ AllFail N v

/-- E_N（列表形；带号、可重复、非零，长 N−1）。 -/
def EN (N : ℕ) : Prop :=
  ∀ v : List ℤ, v.length = N - 1 → (∀ x ∈ v, x ≠ 0) → ∃ t : ℝ, SafeL N v t

/-- 已证（主链第二环）：不是全员失败 ⇒ 有某个删法能接回。 -/
theorem exists_G {N : ℕ} {v : List ℤ} (h : ¬ AllFail N v) :
    ∃ (a b : List ℤ) (w : ℤ), v = a ++ w :: b ∧ GAt N a b w := by
  by_contra hc
  apply h
  intro a b w hv hG
  exact hc ⟨a, b, w, hv, hG⟩

/-- 已证：接回即给父题安全点。 -/
theorem safe_of_G {N : ℕ} {a b : List ℤ} {w : ℤ} (h : GAt N a b w) :
    ∃ t : ℝ, SafeL N (a ++ w :: b) t := by
  obtain ⟨_, t, _, ht, _⟩ := h
  exact ⟨t, ht⟩

/-- 已证：把「接回行放在表头」的结论（near_exit、inplace_G 的形式）换成 GAt。 -/
theorem gAt_of_head (N : ℕ) (a b : List ℤ) (w : ℤ) (s t : ℝ) (hs : SafeL (N - 1) (a ++ b) s)
    (ht : SafeL N (w :: (a ++ b)) t) (hseg : R40Along N (a ++ b) s t) : GAt N a b w := by
  refine ⟨s, t, hs, safeL_sub N _ _ ?_ t ht, hseg⟩
  intro x hx
  rcases List.mem_append.1 hx with h | h
  · exact List.mem_cons.2 (Or.inr (List.mem_append.2 (Or.inl h)))
  · rcases List.mem_cons.1 h with e | e
    · exact List.mem_cons.2 (Or.inl e)
    · exact List.mem_cons.2 (Or.inr (List.mem_append.2 (Or.inr e)))

/-- 已证：N ≤ 1 时 E_N 平凡（空列，取 t = 1/2）。 -/
theorem enat_le_one (N : ℕ) (hN : N ≤ 1) : EN N := by
  unfold EN
  intro v hlen _
  have hv : v = [] := List.eq_nil_of_length_eq_zero (by omega)
  subst hv
  exact ⟨1 / 2, by norm_num, by norm_num, fun x hx => by simp at hx⟩

/-- 已证：在成员上单射的映射保持无重复。 -/
theorem nodup_map_on {α β : Type} (f : α → β) : ∀ l : List α,
    (∀ x ∈ l, ∀ y ∈ l, f x = f y → x = y) → l.Nodup → (l.map f).Nodup
  | [], _, _ => List.nodup_nil
  | a :: l, h, hnd => by
      rw [List.map_cons, List.nodup_cons]
      have hnd' := List.nodup_cons.1 hnd
      refine ⟨?_, nodup_map_on f l (fun x hx y hy => h x (List.mem_cons.2 (Or.inr hx)) y
        (List.mem_cons.2 (Or.inr hy))) hnd'.2⟩
      intro hmem
      obtain ⟨b, hb, hfb⟩ := List.mem_map.1 hmem
      have hba := h b (List.mem_cons.2 (Or.inr hb)) a (List.mem_cons.2 (Or.inl rfl)) hfb
      rw [hba] at hb
      exact hnd'.1 hb

/-- 已证：有限整数列有自然数上界。 -/
theorem exists_bound : ∀ l : List ℤ, ∃ S : ℕ, ∀ x ∈ l, x ≤ (S : ℤ)
  | [] => ⟨0, fun x hx => by simp at hx⟩
  | a :: l => by
      obtain ⟨S, hS⟩ := exists_bound l
      refine ⟨S + a.toNat, fun x hx => ?_⟩
      rw [Nat.cast_add]
      have h0 : (0 : ℤ) ≤ ((a.toNat : ℕ) : ℤ) := Nat.cast_nonneg _
      have h1 : (0 : ℤ) ≤ ((S : ℕ) : ℤ) := Nat.cast_nonneg _
      rcases List.mem_cons.1 hx with e | e
      · rw [e]
        by_cases ha : 0 ≤ a
        · rw [Int.toNat_of_nonneg ha]
          linarith
        · linarith
      · have h2 := hS x e
        linarith

/-- D2 规范化：取绝对值、去重。 -/
def normL (v : List ℤ) : List ℤ := ((absList v).dedup).map (fun n : ℕ => (n : ℤ))

/-- 已证：原列每项的绝对值都在规范列中（供 safeL_cover）。 -/
theorem normL_cover (v : List ℤ) : ∀ y ∈ v, (((y.natAbs : ℕ) : ℤ)) ∈ normL v := by
  intro y hy
  unfold normL
  apply List.mem_map.2
  refine ⟨y.natAbs, ?_, rfl⟩
  rw [List.mem_dedup]
  unfold absList
  exact List.mem_map.2 ⟨y, hy, rfl⟩

/-- 已证：非零列的规范列各项为正。 -/
theorem normL_pos (v : List ℤ) (hnz : ∀ x ∈ v, x ≠ 0) : ∀ x ∈ normL v, 0 < x := by
  intro x hx
  unfold normL at hx
  obtain ⟨n, hn, rfl⟩ := List.mem_map.1 hx
  rw [List.mem_dedup] at hn
  unfold absList at hn
  obtain ⟨y, hy, rfl⟩ := List.mem_map.1 hn
  exact Nat.cast_pos.2 (Int.natAbs_pos.2 (hnz y hy))

/-- 已证：规范列无重复。 -/
theorem normL_nodup (v : List ℤ) : (normL v).Nodup := by
  unfold normL
  apply nodup_map_on
  · intro a _ b _ h
    have h' : (a : ℤ) = (b : ℤ) := h
    exact_mod_cast h'
  · exact List.nodup_dedup _

/-- 已证：规范列不比原列长。 -/
theorem normL_len (v : List ℤ) : (normL v).length ≤ v.length := by
  unfold normL absList
  rw [List.length_map]
  have h := (List.dedup_sublist (v.map Int.natAbs)).length_le
  rw [List.length_map] at h
  exact h

/-- 已证（主链第三环的核心步）：N ≥ 4，E_M 对一切 M < N 成立，第一环成立。
    相异正列 u（长 N−1，各项 ≤ S）有父题安全点：本原时由第一环（子列强点由 E_{N−1}）给 G；
    非本原时除以公因数 d ≥ 2（各项上界降到 S），所得安全点 t 换成 t/d。 -/
theorem E_distinct (hR : FirstRing) (N : ℕ) (hN : 4 ≤ N) (IH : ∀ M, M < N → EN M) :
    ∀ (S : ℕ) (u : List ℤ), (∀ x ∈ u, x ≤ (S : ℤ)) → u.length = N - 1 → u.Nodup →
      (∀ x ∈ u, 0 < x) → ∃ t : ℝ, SafeL N u t
  | 0, u, hS, hlen, _, hpos => by
      exfalso
      have hne : u ≠ [] := by
        intro h
        have h0 : u.length = 0 := by simp [h]
        omega
      obtain ⟨x, hx⟩ := List.exists_mem_of_ne_nil u hne
      have h1 := hS x hx
      have h2 := hpos x hx
      omega
  | S + 1, u, hS, hlen, hnd, hpos => by
      by_cases hp : PrimL u
      · have hkids : ∀ (a b : List ℤ) (w : ℤ), u = a ++ w :: b →
            ∃ s : ℝ, SafeL (N - 1) (a ++ b) s := by
          intro a b w hu
          have hl : (a ++ b).length = N - 1 - 1 := by
            have hl0 : (a ++ w :: b).length = N - 1 := by rw [← hu]; exact hlen
            simp only [List.length_append, List.length_cons] at hl0
            simp only [List.length_append]
            omega
          have hnz : ∀ x ∈ a ++ b, x ≠ 0 := by
            intro x hx
            have hxu : x ∈ u := by
              rw [hu]
              rcases List.mem_append.1 hx with h | h
              · exact List.mem_append.2 (Or.inl h)
              · exact List.mem_append.2 (Or.inr (List.mem_cons.2 (Or.inr h)))
            exact (hpos x hxu).ne'
          exact IH (N - 1) (by omega) (a ++ b) hl hnz
        obtain ⟨a, b, w, hu, hG⟩ := exists_G (hR N u hN hlen hnd hpos hp hkids)
        obtain ⟨t, ht⟩ := safe_of_G hG
        refine ⟨t, ?_⟩
        rw [hu]
        exact ht
      · have hex : ∃ d : ℤ, 2 ≤ d ∧ ∀ x ∈ u, d ∣ x := by
          by_contra hc
          apply hp
          intro d hd hall
          exact hc ⟨d, hd, hall⟩
        obtain ⟨d, hd, hdiv⟩ := hex
        have hd0 : 0 < d := by omega
        have hmul : ∀ x ∈ u, d * (x / d) = x := fun x hx => Int.mul_ediv_cancel' (hdiv x hx)
        have hqpos : ∀ x ∈ u, 0 < x / d := by
          intro x hx
          by_contra hq
          have hq' : x / d ≤ 0 := le_of_not_lt hq
          have hm : d * (x / d) ≤ d * 0 := mul_le_mul_of_nonneg_left hq' hd0.le
          rw [mul_zero, hmul x hx] at hm
          have := hpos x hx
          linarith
        have hS' : ∀ y ∈ u.map (fun x => x / d), y ≤ (S : ℤ) := by
          intro y hy
          obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hy
          show x / d ≤ (S : ℤ)
          have h1 := hS x hx
          push_cast at h1
          have h2 : 2 * (x / d) ≤ d * (x / d) := mul_le_mul_of_nonneg_right hd (hqpos x hx).le
          have h3 := hmul x hx
          have h4 := hqpos x hx
          linarith
        have hlen' : (u.map (fun x => x / d)).length = N - 1 := by
          rw [List.length_map]
          exact hlen
        have hnd' : (u.map (fun x => x / d)).Nodup := by
          apply nodup_map_on _ u _ hnd
          intro x hx y hy hxy
          have hxy' : x / d = y / d := hxy
          rw [← hmul x hx, ← hmul y hy, hxy']
        have hpos' : ∀ y ∈ u.map (fun x => x / d), 0 < y := by
          intro y hy
          obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hy
          show 0 < x / d
          exact hqpos x hx
        obtain ⟨t, ht⟩ := E_distinct hR N hN IH S (u.map (fun x => x / d)) hS' hlen' hnd' hpos'
        have hdR : (0 : ℝ) < (d : ℝ) := by exact_mod_cast hd0
        have hd2 : (2 : ℝ) ≤ (d : ℝ) := by exact_mod_cast hd
        refine ⟨t / (d : ℝ), div_pos ht.1 hdR, ?_, ?_⟩
        · rw [div_lt_one hdR]
          linarith [ht.2.1]
        · intro x hx
          have hrow := ht.2.2 (x / d) (List.mem_map.2 ⟨x, hx, rfl⟩)
          have hxR : (x : ℝ) = (d : ℝ) * ((x / d : ℤ) : ℝ) := by
            have h5 := hmul x hx
            exact_mod_cast h5.symm
          have e : (x : ℝ) * (t / (d : ℝ)) = ((x / d : ℤ) : ℝ) * t := by
            rw [hxR]
            calc (d : ℝ) * ((x / d : ℤ) : ℝ) * (t / (d : ℝ))
                = ((x / d : ℤ) : ℝ) * ((d : ℝ) * (t / (d : ℝ))) := by ring
              _ = ((x / d : ℤ) : ℝ) * t := by rw [tfn_mul_div_self _ _ hdR.ne']
          rw [e]
          exact hrow

/-- 已证（E 归纳的一步）：E_M 对一切 M < N 成立 ⇒ E_N。
    N ≤ 1 平凡；N = 2、3 取前提；N ≥ 4：规范化（取绝对值、去重），若变短则用较小门槛的 E 再放宽，
    否则交 E_distinct（第一环 + 除公因数）。最后经 safeL_cover 搬回原列（带号、可重复）。 -/
theorem E_step (hR : FirstRing) (hE2 : EN 2) (hE3 : EN 3) (N : ℕ)
    (IH : ∀ M, M < N → EN M) : EN N := by
  by_cases hN1 : N ≤ 1
  · exact enat_le_one N hN1
  by_cases hN2 : N = 2
  · rw [hN2]
    exact hE2
  by_cases hN3 : N = 3
  · rw [hN3]
    exact hE3
  have hN : 4 ≤ N := by omega
  unfold EN
  intro v hlen hnz
  have hcov := normL_cover v
  have hle := normL_len v
  rcases Nat.lt_or_eq_of_le (show (normL v).length ≤ N - 1 by omega) with hlt | heq
  · obtain ⟨t, ht⟩ := IH ((normL v).length + 1) (by omega) (normL v) (by omega)
      (fun x hx => (normL_pos v hnz x hx).ne')
    have htN : SafeL N (normL v) t := r40_safe_mono (by omega) (by omega) ht
    exact ⟨t, safeL_cover N v (normL v) hcov t htN⟩
  · obtain ⟨S, hS⟩ := exists_bound (normL v)
    obtain ⟨t, ht⟩ := E_distinct hR N hN IH S (normL v) hS heq (normL_nodup v) (normL_pos v hnz)
    exact ⟨t, safeL_cover N v (normL v) hcov t ht⟩

/-- 已证：E 对一切 M ≤ N 成立（对 N 普通归纳，内含强归纳）。 -/
theorem E_upto (hR : FirstRing) (hE2 : EN 2) (hE3 : EN 3) :
    ∀ N M : ℕ, M ≤ N → EN M
  | 0, M, hM => enat_le_one M (by omega)
  | N + 1, M, hM => by
      rcases Nat.lt_or_eq_of_le hM with h | h
      · exact E_upto hR hE2 hE3 N M (by omega)
      · rw [h]
        exact E_step hR hE2 hE3 (N + 1) (fun K hK => E_upto hR hE2 hE3 N K (by omega))

/-- 已证（主链第三环）：第一环 + E₂ + E₃ ⇒ 一般 E（一切 N）。 -/
theorem E_all (hR : FirstRing) (hE2 : EN 2) (hE3 : EN 3) : ∀ N : ℕ, EN N :=
  fun N => E_upto hR hE2 hE3 N N (le_refl N)

/-- 已证：E_N ⇒ D4 的 ExistsSafe。 -/
theorem existsSafe_of_ENat (I : Input) (h : EN I.N) : ExistsSafe I :=
  h I.v I.len I.nz

/-- 已证（主链全链，条件式）：第一环 FirstRing、已签小 N（E₂、E₃）、
    规则表末项 Extract_N 的完备性 hC（R36：ExistsSafe ⇒ FirstValid 不回 MISS）
    ⇒ 每个合法输入都有 D3 整数证书（TF-N 的存在与验收部分）。 -/
theorem tfn_of_firstRing (Fs : List Rule) (hR : FirstRing) (hE2 : EN 2) (hE3 : EN 3)
    (hC : ∀ I : Input, ExistsSafe I → firstValid Fs I ≠ none) :
    ∀ I : Input, ∃ a D : ℤ, Accept I a D :=
  tf_of_E_C Fs (fun I => existsSafe_of_ENat I (E_all hR hE2 hE3 I.N)) hC

end TFN

/-
=====================================================================================
PT-019 TF-N · R46 · TFN_R46_v18.lean（独立合并副本，A02 Opus）
· 上方：TFN_R45_v17.lean 逐字节原样（4cfdb638…，A03 编译 rc=0，A00 R45 签）。
· 其后：A02 R46 段——
  （一）在 Lean 内证 E₂、E₃，主链前提减到 FirstRing + hC：
       cdist_half、en_two（t = (1/2)/|x|）；
       floor_div_exists、cdist_window、two_rows（0 < a ≤ b：取 k 使 n ≤ 3ak ≤ 2n，n = a + b，t = k/n；
         a t 的小数部分落在 [1/3, 2/3]，b t = k − a t 同理）、en_three；
       tfn_of_firstRing_hC：只留 FirstRing 与 hC。
  （二）近侧 (L) 与左右相容式（同一对带号整数 A = u m − i f、B = i p − v m，闭端保留）：
       near_L（左出口为近侧且被 u 严格阻挡 ⇒ i ≤ M·A ∧ N·A < i + u）、near_R（右侧反射）；
       lr_compat（同一 J 的左右端：v(M·A − i) + u(M·B − i) ≥ M·u·v·i·(s₁ − s₀)，清分母形，
         即 z_L + z_R ≥ i·长度(K)）、lr_compat_nonneg（s₀ ≤ s₁ ⇒ 右边 ≥ 0）。
不加 import；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
=====================================================================================
-/

/-! ### R46（A02）·（一）E₂、E₃ ·（二）近侧 (L) 与左右相容式 -/
namespace TFN

/-! #### （一）E₂、E₃ -/

/-- 已证：cdist(1/2) = 1/2。 -/
theorem cdist_half : cdist (1 / 2) = 1 / 2 := by
  unfold cdist
  rw [Int.fract_eq_self.2 ⟨by norm_num, by norm_num⟩]
  norm_num

/-- 已证（E₂）：单个非零整数 x，取 t = (1/2)/|x|，则 cdist(x t) = 1/2。 -/
theorem en_two : EN 2 := by
  unfold EN
  intro v hlen hnz
  have h1 : v.length = 1 := by omega
  obtain ⟨x, rfl⟩ := List.length_eq_one.1 h1
  have hx : x ≠ 0 := hnz x (List.mem_singleton.2 rfl)
  have hz : (0 : ℤ) < ((x.natAbs : ℕ) : ℤ) := Nat.cast_pos.2 (Int.natAbs_pos.2 hx)
  have hz1 : (1 : ℤ) ≤ ((x.natAbs : ℕ) : ℤ) := by omega
  have haR : (0 : ℝ) < ((((x.natAbs : ℕ) : ℤ)) : ℝ) := Int.cast_pos.2 hz
  have ha1 : (1 : ℝ) ≤ ((((x.natAbs : ℕ) : ℤ)) : ℝ) := by
    have h : ((1 : ℤ) : ℝ) ≤ ((((x.natAbs : ℕ) : ℤ)) : ℝ) := Int.cast_le.2 hz1
    rw [Int.cast_one] at h
    exact h
  refine ⟨(1 / 2) / ((((x.natAbs : ℕ) : ℤ)) : ℝ), div_pos (by norm_num) haR,
    (div_lt_one haR).2 (by linarith), fun z hz => ?_⟩
  rw [List.mem_singleton.1 hz, ← cdist_natAbs x _, tfn_mul_div_self _ _ haR.ne', cdist_half]
  norm_num

/-- 已证：向下取整的存在（不用除法库）：对 a > 0 与任意 m，有 k 使 3ak ≤ m < 3ak + 3a。 -/
theorem floor_div_exists (a : ℕ) (ha : 0 < a) :
    ∀ m : ℕ, ∃ k : ℕ, 3 * (a * k) ≤ m ∧ m < 3 * (a * k) + 3 * a
  | 0 => ⟨0, by omega, by omega⟩
  | m + 1 => by
      obtain ⟨k, h1, h2⟩ := floor_div_exists a ha m
      by_cases h : m + 1 < 3 * (a * k) + 3 * a
      · exact ⟨k, by omega, h⟩
      · refine ⟨k + 1, ?_, ?_⟩ <;> rw [mul_add, mul_one] <;> omega

/-- 已证：小数部分落在 [1/3, 2/3] ⇒ cdist ≥ 1/3。 -/
theorem cdist_window (y x : ℝ) (hfx : Int.fract y = x) (h1 : 1 / 3 ≤ x) (h2 : x ≤ 2 / 3) :
    1 / 3 ≤ cdist y := by
  unfold cdist
  rw [hfx]
  exact le_min h1 (by linarith)

/-- 已证（两行、门槛 1/3）：0 < a ≤ b，n = a + b。取 k 使 n ≤ 3ak ≤ 2n，t = k/n。
    则 a t 的小数部分为 ak/n ∈ [1/3, 2/3]；b t = k − a t，小数部分为 1 − ak/n，同样在窗内。 -/
theorem two_rows (a b : ℕ) (ha : 0 < a) (hab : a ≤ b) :
    ∃ t : ℝ, 0 < t ∧ t < 1 ∧ 1 / 3 ≤ cdist ((a : ℝ) * t) ∧ 1 / 3 ≤ cdist ((b : ℝ) * t) := by
  obtain ⟨k, hk1, hk2⟩ := floor_div_exists a ha (2 * (a + b))
  have hkpos : 0 < k := by
    rcases Nat.eq_zero_or_pos k with h0 | h0
    · subst h0
      rw [Nat.mul_zero] at hk2
      omega
    · exact h0
  have hak : a * 1 ≤ a * k := Nat.mul_le_mul (le_refl a) (show 1 ≤ k by omega)
  rw [Nat.mul_one] at hak
  have hlow : a + b ≤ 3 * (a * k) := by omega
  have hk' : 1 * k ≤ a * k := Nat.mul_le_mul (show 1 ≤ a by omega) (le_refl k)
  rw [Nat.one_mul] at hk'
  have hkn : k < a + b := by omega
  have hS : (0 : ℝ) < (a : ℝ) + (b : ℝ) := by
    have h : 0 < a + b := by omega
    exact_mod_cast h
  have hlowR : (a : ℝ) + (b : ℝ) ≤ 3 * ((a : ℝ) * (k : ℝ)) := by exact_mod_cast hlow
  have hupR : 3 * ((a : ℝ) * (k : ℝ)) ≤ 2 * ((a : ℝ) + (b : ℝ)) := by exact_mod_cast hk1
  have hkR : (0 : ℝ) < (k : ℝ) := by exact_mod_cast hkpos
  have hknR : (k : ℝ) < (a : ℝ) + (b : ℝ) := by exact_mod_cast hkn
  have hx1 : 1 / 3 ≤ (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ))) := by
    rw [← mul_div_assoc, le_div_iff₀ hS]
    linarith
  have hx2 : (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ))) ≤ 2 / 3 := by
    rw [← mul_div_assoc, div_le_iff₀ hS]
    linarith
  refine ⟨(k : ℝ) / ((a : ℝ) + (b : ℝ)), div_pos hkR hS, (div_lt_one hS).2 hknR, ?_, ?_⟩
  · exact cdist_window _ _ (Int.fract_eq_self.2 ⟨by linarith, by linarith⟩) hx1 hx2
  · have hbt : (b : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ)))
        = (k : ℝ) - (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ))) := by
      have e := tfn_mul_div_self ((a : ℝ) + (b : ℝ)) (k : ℝ) hS.ne'
      calc (b : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ)))
          = ((a : ℝ) + (b : ℝ)) * ((k : ℝ) / ((a : ℝ) + (b : ℝ)))
            - (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ))) := by ring
        _ = (k : ℝ) - (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ))) := by rw [e]
    apply cdist_window _ (1 - (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ)))) _
      (by linarith) (by linarith)
    rw [Int.fract_eq_iff]
    refine ⟨by linarith, by linarith, (k : ℤ) - 1, ?_⟩
    rw [hbt]
    push_cast
    ring

/-- 已证（E₃）：两个非零整数（可负、可相等），按绝对值大小调用 two_rows，经 cdist_natAbs 搬回。 -/
theorem en_three : EN 3 := by
  unfold EN
  intro v hlen hnz
  have h2 : v.length = 2 := by omega
  obtain ⟨x, y, rfl⟩ := List.length_eq_two.1 h2
  have hx : x ≠ 0 := hnz x (List.mem_cons.2 (Or.inl rfl))
  have hy : y ≠ 0 := hnz y (List.mem_cons.2 (Or.inr (List.mem_singleton.2 rfl)))
  have hxa : 0 < x.natAbs := Int.natAbs_pos.2 hx
  have hya : 0 < y.natAbs := Int.natAbs_pos.2 hy
  have key : ∃ t : ℝ, 0 < t ∧ t < 1 ∧ 1 / 3 ≤ cdist (((x.natAbs : ℕ) : ℝ) * t) ∧
      1 / 3 ≤ cdist (((y.natAbs : ℕ) : ℝ) * t) := by
    rcases le_total x.natAbs y.natAbs with h | h
    · exact two_rows _ _ hxa h
    · obtain ⟨t, h0, h1, ha, hb⟩ := two_rows _ _ hya h
      exact ⟨t, h0, h1, hb, ha⟩
  obtain ⟨t, h0, h1, ha, hb⟩ := key
  have conv : ∀ z : ℤ, 1 / 3 ≤ cdist (((z.natAbs : ℕ) : ℝ) * t) →
      (1 : ℝ) / ((3 : ℕ) : ℝ) ≤ cdist ((z : ℝ) * t) := by
    intro z hz
    rw [← cdist_natAbs z t]
    have e : ((((z.natAbs : ℕ) : ℤ)) : ℝ) = ((z.natAbs : ℕ) : ℝ) := Int.cast_natCast _
    have e3 : (1 : ℝ) / ((3 : ℕ) : ℝ) = 1 / 3 := by norm_num
    rw [e, e3]
    exact hz
  refine ⟨t, h0, h1, fun z hz => ?_⟩
  rcases List.mem_cons.1 hz with e | e
  · rw [e]
    exact conv x ha
  · rw [List.mem_singleton.1 e]
    exact conv y hb

/-- 已证（主链全链，前提只剩第一环与 hC）：FirstRing、Extract_N 完备性 hC ⇒ 每个合法输入都有 D3 整数证书。 -/
theorem tfn_of_firstRing_hC (Fs : List Rule) (hR : FirstRing)
    (hC : ∀ I : Input, ExistsSafe I → firstValid Fs I ≠ none) :
    ∀ I : Input, ∃ a D : ℤ, Accept I a D :=
  tfn_of_firstRing Fs hR en_two en_three hC

/-! #### （二）近侧 (L) 与左右相容式：同一对带号整数 A = u m − i f、B = i p − v m -/

/-- 已证（Neon (L)，左出口）：u 在 s 强（同圈 f：u s − f ≥ 1/M），左出口为近侧（i s − m ≤ 0），
    且左出口被 u 严格阻挡（R40 左式严格反向）。则 A = u m − i f 满足 i ≤ M·A 与 N·A < i + u，
    即 i/M ≤ A < (i + u)/N（左端闭）。 -/
theorem near_L (M N : ℕ) (hM : 0 < M) (hN : 0 < N) (i u m f : ℤ) (hi : 0 ≤ i) (hu : 0 < u)
    (s : ℝ) (hstr : 1 / (M : ℝ) ≤ (u : ℝ) * s - (f : ℝ))
    (hnear : (i : ℝ) * s - (m : ℝ) ≤ 0)
    (hblk : (i : ℝ) * ((u : ℝ) * s - (f : ℝ) - 1 / (N : ℝ))
      < (u : ℝ) * ((i : ℝ) * s - (m : ℝ) + 1 / (N : ℝ))) :
    i ≤ (M : ℤ) * (u * m - i * f) ∧ (N : ℤ) * (u * m - i * f) < i + u := by
  have hMR : (0 : ℝ) < (M : ℝ) := by exact_mod_cast hM
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  have hiR : (0 : ℝ) ≤ (i : ℝ) := by exact_mod_cast hi
  have huR : (0 : ℝ) < (u : ℝ) := by exact_mod_cast hu
  have hA : (((u * m - i * f : ℤ)) : ℝ)
      = (i : ℝ) * ((u : ℝ) * s - (f : ℝ)) - (u : ℝ) * ((i : ℝ) * s - (m : ℝ)) := by
    push_cast
    ring
  constructor
  · have k1 : (i : ℝ) * (1 / (M : ℝ)) ≤ (i : ℝ) * ((u : ℝ) * s - (f : ℝ)) :=
      mul_le_mul_of_nonneg_left hstr hiR
    have k2 : (u : ℝ) * ((i : ℝ) * s - (m : ℝ)) ≤ (u : ℝ) * 0 :=
      mul_le_mul_of_nonneg_left hnear huR.le
    rw [mul_zero] at k2
    have k3 : (i : ℝ) * (1 / (M : ℝ)) ≤ (((u * m - i * f : ℤ)) : ℝ) := by
      rw [hA]
      linarith
    have k4 : (M : ℝ) * ((i : ℝ) * (1 / (M : ℝ))) ≤ (M : ℝ) * (((u * m - i * f : ℤ)) : ℝ) :=
      mul_le_mul_of_nonneg_left k3 hMR.le
    have e : (M : ℝ) * ((i : ℝ) * (1 / (M : ℝ))) = (i : ℝ) := by
      rw [mul_one_div]
      exact tfn_mul_div_self _ _ hMR.ne'
    rw [e] at k4
    exact_mod_cast k4
  · have e4 : (i : ℝ) * ((u : ℝ) * s - (f : ℝ) - 1 / (N : ℝ))
        - (u : ℝ) * ((i : ℝ) * s - (m : ℝ) + 1 / (N : ℝ))
        = (((u * m - i * f : ℤ)) : ℝ) - ((i : ℝ) + (u : ℝ)) * (1 / (N : ℝ)) := by
      push_cast
      ring
    have k1 : (((u * m - i * f : ℤ)) : ℝ) < ((i : ℝ) + (u : ℝ)) * (1 / (N : ℝ)) := by
      linarith
    have k2 : (N : ℝ) * (((u * m - i * f : ℤ)) : ℝ)
        < (N : ℝ) * (((i : ℝ) + (u : ℝ)) * (1 / (N : ℝ))) :=
      mul_lt_mul_of_pos_left k1 hNR
    have e : (N : ℝ) * (((i : ℝ) + (u : ℝ)) * (1 / (N : ℝ))) = (i : ℝ) + (u : ℝ) := by
      rw [mul_one_div]
      exact tfn_mul_div_self _ _ hNR.ne'
    rw [e] at k2
    exact_mod_cast k2

/-- 已证（(L) 的右出口反射）：v 在 s 强（同圈 p − 1：p − v s ≥ 1/M），右出口为近侧（i s − m ≥ 0），
    右出口被 v 严格阻挡（R40 右式严格反向）。则 B = i p − v m 满足 i ≤ M·B 与 N·B < i + v。 -/
theorem near_R (M N : ℕ) (hM : 0 < M) (hN : 0 < N) (i v m p : ℤ) (hi : 0 ≤ i) (hv : 0 < v)
    (s : ℝ) (hstr : 1 / (M : ℝ) ≤ (p : ℝ) - (v : ℝ) * s)
    (hnear : 0 ≤ (i : ℝ) * s - (m : ℝ))
    (hblk : (i : ℝ) * ((p : ℝ) - (v : ℝ) * s - 1 / (N : ℝ))
      < (v : ℝ) * ((m : ℝ) - (i : ℝ) * s + 1 / (N : ℝ))) :
    i ≤ (M : ℤ) * (i * p - v * m) ∧ (N : ℤ) * (i * p - v * m) < i + v := by
  have hMR : (0 : ℝ) < (M : ℝ) := by exact_mod_cast hM
  have hNR : (0 : ℝ) < (N : ℝ) := by exact_mod_cast hN
  have hiR : (0 : ℝ) ≤ (i : ℝ) := by exact_mod_cast hi
  have hvR : (0 : ℝ) < (v : ℝ) := by exact_mod_cast hv
  have hB : (((i * p - v * m : ℤ)) : ℝ)
      = (i : ℝ) * ((p : ℝ) - (v : ℝ) * s) + (v : ℝ) * ((i : ℝ) * s - (m : ℝ)) := by
    push_cast
    ring
  constructor
  · have k1 : (i : ℝ) * (1 / (M : ℝ)) ≤ (i : ℝ) * ((p : ℝ) - (v : ℝ) * s) :=
      mul_le_mul_of_nonneg_left hstr hiR
    have k2 : (v : ℝ) * 0 ≤ (v : ℝ) * ((i : ℝ) * s - (m : ℝ)) :=
      mul_le_mul_of_nonneg_left hnear hvR.le
    rw [mul_zero] at k2
    have k3 : (i : ℝ) * (1 / (M : ℝ)) ≤ (((i * p - v * m : ℤ)) : ℝ) := by
      rw [hB]
      linarith
    have k4 : (M : ℝ) * ((i : ℝ) * (1 / (M : ℝ))) ≤ (M : ℝ) * (((i * p - v * m : ℤ)) : ℝ) :=
      mul_le_mul_of_nonneg_left k3 hMR.le
    have e : (M : ℝ) * ((i : ℝ) * (1 / (M : ℝ))) = (i : ℝ) := by
      rw [mul_one_div]
      exact tfn_mul_div_self _ _ hMR.ne'
    rw [e] at k4
    exact_mod_cast k4
  · have e4 : (i : ℝ) * ((p : ℝ) - (v : ℝ) * s - 1 / (N : ℝ))
        - (v : ℝ) * ((m : ℝ) - (i : ℝ) * s + 1 / (N : ℝ))
        = (((i * p - v * m : ℤ)) : ℝ) - ((i : ℝ) + (v : ℝ)) * (1 / (N : ℝ)) := by
      push_cast
      ring
    have k1 : (((i * p - v * m : ℤ)) : ℝ) < ((i : ℝ) + (v : ℝ)) * (1 / (N : ℝ)) := by
      linarith
    have k2 : (N : ℝ) * (((i * p - v * m : ℤ)) : ℝ)
        < (N : ℝ) * (((i : ℝ) + (v : ℝ)) * (1 / (N : ℝ))) :=
      mul_lt_mul_of_pos_left k1 hNR
    have e : (N : ℝ) * (((i : ℝ) + (v : ℝ)) * (1 / (N : ℝ))) = (i : ℝ) + (v : ℝ) := by
      rw [mul_one_div]
      exact tfn_mul_div_self _ _ hNR.ne'
    rw [e] at k2
    exact_mod_cast k2

/-- 已证（左右相容式，清分母形）：同一放宽段 J 的左端行 u（圈 f）与右端行 v（圈 p − 1）共用开禁弧中心 m。
    u 在强分量左端 s₀ 强（f + 1/M ≤ u s₀），v 在右端 s₁ 强（v s₁ ≤ p − 1/M）。则
      v·(A − i/M) + u·(B − i/M) ≥ u·v·i·(s₁ − s₀)，A = u m − i f，B = i p − v m。
    除以 u v 即 z_L + z_R ≥ i·长度(K)，其中 z_L = (A − i/M)/u，z_R = (B − i/M)/v（右端反射中心 i − m）。 -/
theorem lr_compat (M : ℕ) (i u v m f p : ℤ) (hi : 0 ≤ i) (hu : 0 < u) (hv : 0 < v) (s0 s1 : ℝ)
    (h0 : (f : ℝ) + 1 / (M : ℝ) ≤ (u : ℝ) * s0) (h1 : (v : ℝ) * s1 ≤ (p : ℝ) - 1 / (M : ℝ)) :
    (u : ℝ) * (v : ℝ) * (i : ℝ) * (s1 - s0) ≤
      (v : ℝ) * ((((u * m - i * f : ℤ)) : ℝ) - (i : ℝ) / (M : ℝ)) +
      (u : ℝ) * ((((i * p - v * m : ℤ)) : ℝ) - (i : ℝ) / (M : ℝ)) := by
  have huR : (0 : ℝ) ≤ (u : ℝ) := by exact_mod_cast hu.le
  have hvR : (0 : ℝ) ≤ (v : ℝ) := by exact_mod_cast hv.le
  have hiR : (0 : ℝ) ≤ (i : ℝ) := by exact_mod_cast hi
  have k1 : (u : ℝ) * ((v : ℝ) * s1) ≤ (u : ℝ) * ((p : ℝ) - 1 / (M : ℝ)) :=
    mul_le_mul_of_nonneg_left h1 huR
  have k2 : (v : ℝ) * ((f : ℝ) + 1 / (M : ℝ)) ≤ (v : ℝ) * ((u : ℝ) * s0) :=
    mul_le_mul_of_nonneg_left h0 hvR
  have k3 : (u : ℝ) * (v : ℝ) * (s1 - s0)
      ≤ (u : ℝ) * ((p : ℝ) - 1 / (M : ℝ)) - (v : ℝ) * ((f : ℝ) + 1 / (M : ℝ)) := by
    have e1 : (u : ℝ) * (v : ℝ) * (s1 - s0)
        = (u : ℝ) * ((v : ℝ) * s1) - (v : ℝ) * ((u : ℝ) * s0) := by ring
    rw [e1]
    linarith
  have k4 := mul_le_mul_of_nonneg_left k3 hiR
  have e2 : (v : ℝ) * ((((u * m - i * f : ℤ)) : ℝ) - (i : ℝ) / (M : ℝ)) +
      (u : ℝ) * ((((i * p - v * m : ℤ)) : ℝ) - (i : ℝ) / (M : ℝ))
      = (i : ℝ) * ((u : ℝ) * ((p : ℝ) - 1 / (M : ℝ)) - (v : ℝ) * ((f : ℝ) + 1 / (M : ℝ))) := by
    push_cast
    ring
  have e3 : (u : ℝ) * (v : ℝ) * (i : ℝ) * (s1 - s0) = (i : ℝ) * ((u : ℝ) * (v : ℝ) * (s1 - s0)) := by
    ring
  rw [e2, e3]
  exact k4

/-- 已证：在 lr_compat 的前提下若 s₀ ≤ s₁（强分量非空），则 v(A − i/M) + u(B − i/M) ≥ 0。 -/
theorem lr_compat_nonneg (M : ℕ) (i u v m f p : ℤ) (hi : 0 ≤ i) (hu : 0 < u) (hv : 0 < v)
    (s0 s1 : ℝ) (hs : s0 ≤ s1)
    (h0 : (f : ℝ) + 1 / (M : ℝ) ≤ (u : ℝ) * s0) (h1 : (v : ℝ) * s1 ≤ (p : ℝ) - 1 / (M : ℝ)) :
    0 ≤ (v : ℝ) * ((((u * m - i * f : ℤ)) : ℝ) - (i : ℝ) / (M : ℝ)) +
      (u : ℝ) * ((((i * p - v * m : ℤ)) : ℝ) - (i : ℝ) / (M : ℝ)) := by
  have h := lr_compat M i u v m f p hi hu hv s0 s1 h0 h1
  have huR : (0 : ℝ) ≤ (u : ℝ) := by exact_mod_cast hu.le
  have hvR : (0 : ℝ) ≤ (v : ℝ) := by exact_mod_cast hv.le
  have hiR : (0 : ℝ) ≤ (i : ℝ) := by exact_mod_cast hi
  have hd : 0 ≤ s1 - s0 := by linarith
  have hp : 0 ≤ (u : ℝ) * (v : ℝ) * (i : ℝ) * (s1 - s0) :=
    mul_nonneg (mul_nonneg (mul_nonneg huR hvR) hiR) hd
  linarith

end TFN

/-
=====================================================================================
PT-019 TF-N · R48 · TFN_R48_v19.lean（独立合并副本，A02 Opus）
· 上方：TFN_R46_v18a.lean 逐字节原样（0c63b62c…，A03 修正 1 行，rc=0，0 sorry）。
· 其后：A02 R48 段——
  （一）DIRECTED（R47 签 PROOF）全部进 Lean：
       工具：cdist_add_int、cdist_intCast'、cdist_exists_int、cdist_sub_abs、cdist_win、
             nearZ / abs_sub_nearZ / nearZ_eq / nearZ_intCast、sgnR、exists_min_on；
       §2 压缩：dr_nodiv（本原 ⇒ 不能每行都 p ∣ k·x）、dr_alpha（必要时反射 k ↦ p − k，造出负误差）、
             dr_compress（锚 b = p 零误差；j 取 β 最小；P、Q、z；z 全正、z_b = z_j）；
       §3 方向：dir_win（下层两时间的先后决定取整方向）；
       §4 同向取整：dr_core（t = {Qτ + Δα}，保留行达 1/q，全行达 1/N）；
       dr_close（原地 G ⇒ ¬AllFail）、dr_main（回返 (R) + 较小 E + 较小 G ⇒ ¬AllFail）。
  （二）较小 G 与较小 E 的局部形：GM、LG、no_cross、gm_of_gAt、gm_scale、lg_three（三人基底）、
       FR_at、E_distinct_loc / E_step_loc / E_upto_loc、lg_of_ring / lg_of_ring'。
  （三）FULL-RANK 乙与条件总定理：ReturnP、dr_consts、ring_step（最少失败人数的失败列必满足 FRk、OddP、SingP）、
       ring_upto、firstRing_of_R48、tfn_of_R48。
  外部前提（全部写在签名里）：
       FRk / OddP / SingP 为抽象谓词（满秩 (1)、奇支撑 (2)、单例 (3)；其定义需线性代数，不在六个窄 import 内）；
       hFullA：¬FRk ⇒ ReturnP（FULL-RANK 甲，傅立叶核，R47 签）；hOdd：全败 ⇒ OddP（ODD，R47 签）；
       hSing：全败 ⇒ SingP（R47 §4 第一条，R47 签）；hS：R48-S（主攻命题，OPEN）；hC：Extract_N 完备（R36）。
不加 import；无 sorry，无自订 axiom。状态：未编译（作者环境无 Lean），请 A03 代编。
=====================================================================================
-/

/-! ### R48（A02）· DIRECTED、较小 G、FULL-RANK 乙与条件总定理 -/
namespace TFN

/-! #### 工具 -/

/-- 已证：整数平移不改 cdist。 -/
theorem cdist_add_int (y : ℝ) (n : ℤ) : cdist (y + (n : ℝ)) = cdist y := by
  unfold cdist
  rw [Int.fract_add_int]

/-- 已证：整数点的 cdist 为 0。 -/
theorem cdist_intCast' (n : ℤ) : cdist (n : ℝ) = 0 := by
  have h : Int.fract (n : ℝ) = 0 := by
    rw [Int.fract_eq_iff]
    exact ⟨le_refl 0, zero_lt_one, n, by rw [sub_zero]⟩
  unfold cdist
  rw [h, sub_zero]
  exact min_eq_left zero_le_one

/-- 已证：cdist y 等于 y 到某个整数的距离。 -/
theorem cdist_exists_int (y : ℝ) : ∃ n : ℤ, cdist y = |y - (n : ℝ)| := by
  have hf : Int.fract y = y - ((⌊y⌋ : ℤ) : ℝ) := rfl
  have h0 := Int.fract_nonneg y
  have h1 := Int.fract_lt_one y
  unfold cdist
  by_cases h : Int.fract y ≤ 1 - Int.fract y
  · refine ⟨⌊y⌋, ?_⟩
    rw [min_eq_left h, ← hf, abs_of_nonneg h0]
  · refine ⟨⌊y⌋ + 1, ?_⟩
    rw [min_eq_right (le_of_lt (lt_of_not_le h))]
    have e : y - (((⌊y⌋ + 1 : ℤ)) : ℝ) = Int.fract y - 1 := by
      rw [hf]
      push_cast <;> ring
    rw [e, abs_of_neg (by linarith)]
    ring

/-- 已证（1-Lipschitz 下界）：cdist y − |δ| ≤ cdist (y + δ)。 -/
theorem cdist_sub_abs (y δ : ℝ) : cdist y - |δ| ≤ cdist (y + δ) := by
  obtain ⟨n, hn⟩ := cdist_exists_int (y + δ)
  have h1 := cdist_le_abs_sub y n
  have h2 : |y - (n : ℝ)| ≤ |y + δ - (n : ℝ)| + |δ| := by
    rw [abs_le]
    have a1 := le_abs_self (y + δ - (n : ℝ))
    have a2 := neg_abs_le (y + δ - (n : ℝ))
    have a3 := le_abs_self δ
    have a4 := neg_abs_le δ
    constructor <;> linarith
  rw [hn]
  linarith

/-- 已证（窗内同圈）：{y} + δ ∈ [0, 1)，且落在 [a, 1 − a] ⇒ cdist (y + δ) ≥ a。 -/
theorem cdist_win (y δ a : ℝ) (h0 : 0 ≤ Int.fract y + δ) (h1 : Int.fract y + δ < 1)
    (ha : a ≤ Int.fract y + δ) (hb : Int.fract y + δ ≤ 1 - a) : a ≤ cdist (y + δ) := by
  have hf : Int.fract y = y - ((⌊y⌋ : ℤ) : ℝ) := rfl
  have e : Int.fract (y + δ) = Int.fract y + δ := by
    rw [Int.fract_eq_iff]
    refine ⟨h0, h1, ⌊y⌋, ?_⟩
    rw [hf]
    ring
  unfold cdist
  rw [e]
  exact le_min ha (by linarith)

/-- 最近整数（平手取下）。 -/
noncomputable def nearZ (y : ℝ) : ℤ := if Int.fract y ≤ 1 / 2 then ⌊y⌋ else ⌊y⌋ + 1

/-- 已证：|y − nearZ y| = cdist y。 -/
theorem abs_sub_nearZ (y : ℝ) : |y - (nearZ y : ℝ)| = cdist y := by
  have hf : Int.fract y = y - ((⌊y⌋ : ℤ) : ℝ) := rfl
  have h0 := Int.fract_nonneg y
  have h1 := Int.fract_lt_one y
  unfold nearZ cdist
  by_cases h : Int.fract y ≤ 1 / 2
  · rw [if_pos h, ← hf, abs_of_nonneg h0, min_eq_left (by linarith)]
  · have h' : 1 / 2 < Int.fract y := lt_of_not_le h
    rw [if_neg h]
    have e : y - (((⌊y⌋ + 1 : ℤ)) : ℝ) = Int.fract y - 1 := by
      rw [hf]
      push_cast <;> ring
    rw [e, abs_of_neg (by linarith), min_eq_right (by linarith)]
    ring

/-- 已证：|y − n| < 1/2 ⇒ nearZ y = n。 -/
theorem nearZ_eq (y : ℝ) (n : ℤ) (h : |y - (n : ℝ)| < 1 / 2) : nearZ y = n := by
  rw [abs_lt] at h
  obtain ⟨h1, h2⟩ := h
  unfold nearZ
  rcases le_or_lt (n : ℝ) y with hy | hy
  · have hfl : ⌊y⌋ = n := Int.floor_eq_iff.2 ⟨hy, by linarith⟩
    have hf : Int.fract y = y - (n : ℝ) := by
      show y - ((⌊y⌋ : ℤ) : ℝ) = _
      rw [hfl]
    have hc : Int.fract y ≤ 1 / 2 := by
      rw [hf]
      linarith
    rw [if_pos hc, hfl]
  · have hfl : ⌊y⌋ = n - 1 :=
      Int.floor_eq_iff.2 ⟨by push_cast; linarith, by push_cast; linarith⟩
    have hf : Int.fract y = y - ((n : ℝ) - 1) := by
      show y - ((⌊y⌋ : ℤ) : ℝ) = _
      rw [hfl]
      push_cast <;> ring
    have hc : ¬ Int.fract y ≤ 1 / 2 := by
      rw [hf]
      intro hh
      linarith
    rw [if_neg hc, hfl]
    omega

/-- 已证：整数的最近整数是它自己。 -/
theorem nearZ_intCast (n : ℤ) : nearZ (n : ℝ) = n :=
  nearZ_eq _ _ (by rw [sub_self, abs_zero]; norm_num)

/-- 误差的符号（非负取 1，负取 −1）。 -/
noncomputable def sgnR (e : ℝ) : ℤ := if 0 ≤ e then 1 else -1

theorem sgnR_cases (e : ℝ) : sgnR e = 1 ∨ sgnR e = -1 := by
  unfold sgnR
  by_cases h : 0 ≤ e
  · left
    rw [if_pos h]
  · right
    rw [if_neg h]

theorem sgnR_mul (e : ℝ) : (sgnR e : ℝ) * e = |e| := by
  unfold sgnR
  by_cases h : 0 ≤ e
  · rw [if_pos h, abs_of_nonneg h]
    simp
  · rw [if_neg h, abs_of_neg (lt_of_not_le h)]
    simp

theorem sgnR_pos (e : ℝ) (h : 0 ≤ e) : sgnR e = 1 := by
  unfold sgnR
  rw [if_pos h]

theorem sgnR_neg (e : ℝ) (h : e < 0) : sgnR e = -1 := by
  unfold sgnR
  rw [if_neg (not_le.2 h)]

/-- 已证：满足 Pr 的成员中，f 取到最小。 -/
theorem exists_min_on {β : Type} (Pr : β → Prop) (f : β → ℝ) :
    ∀ l : List β, (∃ x ∈ l, Pr x) → ∃ x ∈ l, Pr x ∧ ∀ y ∈ l, Pr y → f x ≤ f y
  | [], h => by
      obtain ⟨x, hx, _⟩ := h
      simp at hx
  | a :: l, h => by
      by_cases hl : ∃ x ∈ l, Pr x
      · obtain ⟨c, hc, hPc, hmin⟩ := exists_min_on Pr f l hl
        by_cases ha : Pr a ∧ f a ≤ f c
        · refine ⟨a, List.mem_cons.2 (Or.inl rfl), ha.1, ?_⟩
          intro y hy hPy
          rcases List.mem_cons.1 hy with e | e
          · exact le_of_eq (congrArg f e).symm
          · exact le_trans ha.2 (hmin y e hPy)
        · refine ⟨c, List.mem_cons.2 (Or.inr hc), hPc, ?_⟩
          intro y hy hPy
          rcases List.mem_cons.1 hy with e | e
          · rw [e] at hPy
            have hn : ¬ f a ≤ f c := fun h' => ha ⟨hPy, h'⟩
            calc f c ≤ f a := le_of_lt (lt_of_not_le hn)
              _ = f y := (congrArg f e).symm
          · exact hmin y e hPy
      · obtain ⟨x, hx, hPx⟩ := h
        rcases List.mem_cons.1 hx with e | e
        · refine ⟨a, List.mem_cons.2 (Or.inl rfl), (by rw [← e]; exact hPx), ?_⟩
          intro y hy hPy
          rcases List.mem_cons.1 hy with e' | e'
          · exact le_of_eq (congrArg f e').symm
          · exact absurd ⟨y, e', hPy⟩ hl
        · exact absurd ⟨x, e, hPx⟩ hl

/-! #### （一）DIRECTED §2：压缩 -/

/-- 已证（本原 ⇒ 不能每行都被 p 整除到 k 倍）：0 < k < p，若 ∀ x, p ∣ k·x 则 p/k 型公因数 ≥ 2，与本原矛盾。
    对 k 的上界 n 归纳：余数 r = p mod k > 0 时换成 r 继续；r = 0 时 a = p/k ≥ 2 整除每一行。 -/
theorem dr_nodiv (v : List ℤ) (hp : PrimL v) (p : ℤ) (hp0 : 0 < p) :
    ∀ n : ℕ, ∀ k : ℤ, 0 < k → k ≤ (n : ℤ) → k < p → (∀ x ∈ v, p ∣ k * x) → False
  | 0, k, hk, hkn, _, _ => by omega
  | n + 1, k, hk, hkn, hkp, hdv => by
      have hdiv := Int.ediv_add_emod p k
      have hr0 : 0 ≤ p % k := Int.emod_nonneg _ hk.ne'
      have hrk : p % k < k := Int.emod_lt_of_pos _ hk
      by_cases hr : p % k = 0
      · rw [hr, add_zero] at hdiv
        have ha2 : 2 ≤ p / k := by
          by_contra hlt
          have hle : p / k ≤ 1 := by omega
          have hm : k * (p / k) ≤ k * 1 := mul_le_mul_of_nonneg_left hle hk.le
          omega
        apply hp (p / k) ha2
        intro x hx
        have h1 := hdv x hx
        rw [← hdiv] at h1
        exact (mul_dvd_mul_iff_left hk.ne').1 h1
      · have hrpos : 0 < p % k := lt_of_le_of_ne hr0 (Ne.symm hr)
        apply dr_nodiv v hp p hp0 n (p % k) hrpos (by omega) (by omega)
        intro x hx
        have hrp : p % k = p - k * (p / k) := by omega
        have e : p % k * x = p * x - p / k * (k * x) := by
          rw [hrp]
          ring
        rw [e]
        exact dvd_sub (dvd_mul_right p x) (Dvd.dvd.mul_left (hdv x hx) _)

/-- 已证（选 α，必要时反射）：回返 (R) 给 α₁ = k/p。若 α₁ 下已有负误差，取 α = α₁；
    否则本原保证某行误差非零（dr_nodiv），于是该行误差为正，改取 α = 1 − α₁ 使其变负。
    两种情形下 p·α 都是整数，各行 cdist(x α) ≤ εK。 -/
theorem dr_alpha (v : List ℤ) (hpos : ∀ x ∈ v, 0 < x) (hp : PrimL v) (εK : ℝ) (hε : εK < 1 / 2)
    (p k : ℤ) (hpm : p ∈ v) (hk0 : 0 < k) (hkp : k < p)
    (hR : ∀ x ∈ v, cdist ((x : ℝ) * ((k : ℝ) / (p : ℝ))) ≤ εK) :
    ∃ α : ℝ, (∀ x ∈ v, cdist ((x : ℝ) * α) ≤ εK) ∧ (∃ n : ℤ, (p : ℝ) * α = (n : ℝ)) ∧
      ∃ x0 ∈ v, (x0 : ℝ) * α - (nearZ ((x0 : ℝ) * α) : ℝ) < 0 := by
  have hp0 : 0 < p := hpos p hpm
  have hpR : (0 : ℝ) < (p : ℝ) := by exact_mod_cast hp0
  have hint : (p : ℝ) * ((k : ℝ) / (p : ℝ)) = (k : ℝ) := tfn_mul_div_self _ _ hpR.ne'
  by_cases hneg : ∃ x0 ∈ v,
      (x0 : ℝ) * ((k : ℝ) / (p : ℝ)) - (nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) : ℝ) < 0
  · exact ⟨(k : ℝ) / (p : ℝ), hR, ⟨k, hint⟩, hneg⟩
  · obtain ⟨S, hS⟩ := exists_bound [k]
    have hkS : k ≤ (S : ℤ) := hS k (List.mem_singleton.2 rfl)
    have hex : ∃ x0 ∈ v, ¬ (p ∣ k * x0) := by
      by_contra hall
      apply dr_nodiv v hp p hp0 S k hk0 hkS hkp
      intro x hx
      by_contra hnd
      exact hall ⟨x, hx, hnd⟩
    obtain ⟨x0, hx0, hnd0⟩ := hex
    have hA0 : 0 ≤ (x0 : ℝ) * ((k : ℝ) / (p : ℝ))
        - (nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) : ℝ) := by
      by_contra hlt
      exact hneg ⟨x0, hx0, lt_of_not_le hlt⟩
    have hA1 : (x0 : ℝ) * ((k : ℝ) / (p : ℝ))
        - (nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) : ℝ) ≠ 0 := by
      intro h0
      apply hnd0
      refine ⟨nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))), ?_⟩
      have h1 : (x0 : ℝ) * ((k : ℝ) / (p : ℝ))
          = (nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) : ℝ) := by linarith
      have h2 : (p : ℝ) * ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) = (x0 : ℝ) * (k : ℝ) := by
        calc (p : ℝ) * ((x0 : ℝ) * ((k : ℝ) / (p : ℝ)))
            = (x0 : ℝ) * ((p : ℝ) * ((k : ℝ) / (p : ℝ))) := by ring
          _ = (x0 : ℝ) * (k : ℝ) := by rw [hint]
      rw [h1] at h2
      have h3 : ((k * x0 : ℤ) : ℝ) = ((p * nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) : ℤ) : ℝ) := by
        rw [Int.cast_mul, Int.cast_mul, mul_comm (k : ℝ) (x0 : ℝ)]
        exact h2.symm
      exact_mod_cast h3
    have hpos0 : 0 < (x0 : ℝ) * ((k : ℝ) / (p : ℝ))
        - (nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) : ℝ) := lt_of_le_of_ne hA0 (Ne.symm hA1)
    have hc : (x0 : ℝ) * ((k : ℝ) / (p : ℝ))
        - (nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) : ℝ) ≤ εK := by
      have h := hR x0 hx0
      rw [← abs_sub_nearZ, abs_of_nonneg hA0] at h
      exact h
    refine ⟨1 - (k : ℝ) / (p : ℝ), ?_, ⟨p - k, ?_⟩, x0, hx0, ?_⟩
    · intro x hx
      have e : (x : ℝ) * (1 - (k : ℝ) / (p : ℝ)) = -((x : ℝ) * ((k : ℝ) / (p : ℝ))) + (x : ℝ) := by
        ring
      rw [e, cdist_add_int, cdist_neg]
      exact hR x hx
    · push_cast
      calc (p : ℝ) * (1 - (k : ℝ) / (p : ℝ)) = (p : ℝ) - (p : ℝ) * ((k : ℝ) / (p : ℝ)) := by ring
        _ = (p : ℝ) - (k : ℝ) := by rw [hint]
    · have hnz : nearZ ((x0 : ℝ) * (1 - (k : ℝ) / (p : ℝ)))
          = x0 - nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) := by
        apply nearZ_eq
        have e : (x0 : ℝ) * (1 - (k : ℝ) / (p : ℝ))
            - (((x0 - nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) : ℤ)) : ℝ)
            = -((x0 : ℝ) * ((k : ℝ) / (p : ℝ)) - (nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) : ℝ)) := by
          push_cast <;> ring
        rw [e, abs_neg, abs_of_nonneg hA0]
        linarith
      rw [hnz]
      have e2 : (x0 : ℝ) * (1 - (k : ℝ) / (p : ℝ))
          - (((x0 - nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) : ℤ)) : ℝ)
          = -((x0 : ℝ) * ((k : ℝ) / (p : ℝ)) - (nearZ ((x0 : ℝ) * ((k : ℝ) / (p : ℝ))) : ℝ)) := by
        push_cast <;> ring
      rw [e2]
      linarith

/-- 已证（DIRECTED §2 压缩）：本原相异正列 v、回返 (R)。存在 α、P、Q、m、z、σ 与 b ≠ j，使
    b 零误差、z_b = z_j、各行误差 ≤ εK、σ 为误差符号、z = σ(Q x − P m)、各 z > 0。
    取 b = p（整圈行）；j 在「误差非零且 σ_j j < p」的行中使 β = |e_j|/(p − σ_j j) 最小；
    P = p − σ_j j > 0，Q = m_p − σ_j m_j，于是 Q − Pα = |e_j|，z_x = |e_j|·σ_x x + P|e_x|。 -/
theorem dr_compress (v : List ℤ) (hpos : ∀ x ∈ v, 0 < x) (hp : PrimL v) (εK : ℝ)
    (hε : εK < 1 / 2) (p k : ℤ) (hpm : p ∈ v) (hk0 : 0 < k) (hkp : k < p)
    (hR : ∀ x ∈ v, cdist ((x : ℝ) * ((k : ℝ) / (p : ℝ))) ≤ εK) :
    ∃ (α : ℝ) (P Q : ℤ) (m z σ : ℤ → ℤ) (b j : ℤ), b ∈ v ∧ j ∈ v ∧ b ≠ j ∧ z b = z j ∧
      (b : ℝ) * α - (m b : ℝ) = 0 ∧
      (∀ x ∈ v, |(x : ℝ) * α - (m x : ℝ)| ≤ εK) ∧
      (∀ x ∈ v, σ x = 1 ∨ σ x = -1) ∧
      (∀ x ∈ v, (σ x : ℝ) * ((x : ℝ) * α - (m x : ℝ)) = |(x : ℝ) * α - (m x : ℝ)|) ∧
      (∀ x ∈ v, z x = σ x * (Q * x - P * m x)) ∧
      (∀ x ∈ v, 0 < z x) := by
  have hp0 : 0 < p := hpos p hpm
  obtain ⟨α, hαR, ⟨n, hn⟩, x0, hx0, hneg⟩ := dr_alpha v hpos hp εK hε p k hpm hk0 hkp hR
  obtain ⟨m, hmE, hmp, hm0⟩ : ∃ m : ℤ → ℤ, (∀ x ∈ v, |(x : ℝ) * α - (m x : ℝ)| ≤ εK) ∧
      (p : ℝ) * α - (m p : ℝ) = 0 ∧ (x0 : ℝ) * α - (m x0 : ℝ) < 0 := by
    refine ⟨fun x => nearZ ((x : ℝ) * α), fun x hx => ?_, ?_, hneg⟩
    · show |(x : ℝ) * α - (nearZ ((x : ℝ) * α) : ℝ)| ≤ εK
      rw [abs_sub_nearZ]
      exact hαR x hx
    · show (p : ℝ) * α - (nearZ ((p : ℝ) * α) : ℝ) = 0
      rw [hn, nearZ_intCast]
      exact sub_self _
  -- 候选与 β 最小
  obtain ⟨j, hj, hPj, hmin⟩ := exists_min_on
    (fun (x : ℤ) => (x : ℝ) * α - (m x : ℝ) ≠ 0 ∧ sgnR ((x : ℝ) * α - (m x : ℝ)) * x < p)
    (fun (x : ℤ) => |(x : ℝ) * α - (m x : ℝ)| / ((p : ℝ) - ((sgnR ((x : ℝ) * α - (m x : ℝ)) * x : ℤ) : ℝ)))
    v ⟨x0, hx0, ne_of_lt hm0, by
      rw [sgnR_neg _ hm0]
      have := hpos x0 hx0
      omega⟩
  obtain ⟨hej, hσj⟩ := hPj
  obtain ⟨P, hP⟩ : ∃ P : ℤ, P = p - sgnR ((j : ℝ) * α - (m j : ℝ)) * j := ⟨_, rfl⟩
  obtain ⟨Q, hQ⟩ : ∃ Q : ℤ, Q = m p - sgnR ((j : ℝ) * α - (m j : ℝ)) * m j := ⟨_, rfl⟩
  have hP0 : 0 < P := by rw [hP]; omega
  have hPR : (0 : ℝ) < (P : ℝ) := by exact_mod_cast hP0
  have hPR' : (P : ℝ) = (p : ℝ) - ((sgnR ((j : ℝ) * α - (m j : ℝ)) : ℤ) : ℝ) * (j : ℝ) := by
    rw [hP]
    push_cast <;> ring
  have hQP : (Q : ℝ) - (P : ℝ) * α = |(j : ℝ) * α - (m j : ℝ)| := by
    have e1 : (Q : ℝ) - (P : ℝ) * α = -((p : ℝ) * α - (m p : ℝ))
        + ((sgnR ((j : ℝ) * α - (m j : ℝ)) : ℤ) : ℝ) * ((j : ℝ) * α - (m j : ℝ)) := by
      rw [hP, hQ]
      push_cast <;> ring
    rw [e1, hmp, sgnR_mul]
    ring
  have hzx : ∀ x : ℤ, ((Q * x - P * m x : ℤ) : ℝ)
      = |(j : ℝ) * α - (m j : ℝ)| * (x : ℝ) + (P : ℝ) * ((x : ℝ) * α - (m x : ℝ)) := by
    intro x
    have e2 : ((Q * x - P * m x : ℤ) : ℝ)
        = ((Q : ℝ) - (P : ℝ) * α) * (x : ℝ) + (P : ℝ) * ((x : ℝ) * α - (m x : ℝ)) := by
      push_cast <;> ring
    rw [e2, hQP]
  have hzR : ∀ x : ℤ, ((sgnR ((x : ℝ) * α - (m x : ℝ)) * (Q * x - P * m x) : ℤ) : ℝ)
      = |(j : ℝ) * α - (m j : ℝ)| * (((sgnR ((x : ℝ) * α - (m x : ℝ)) : ℤ) : ℝ) * (x : ℝ))
        + (P : ℝ) * |(x : ℝ) * α - (m x : ℝ)| := by
    intro x
    rw [Int.cast_mul, hzx x, ← sgnR_mul ((x : ℝ) * α - (m x : ℝ))]
    ring
  have hejpos : 0 < |(j : ℝ) * α - (m j : ℝ)| := abs_pos.2 hej
  have hpj : p ≠ j := by
    intro e
    apply hej
    rw [← e]
    exact hmp
  refine ⟨α, P, Q, m, fun x => sgnR ((x : ℝ) * α - (m x : ℝ)) * (Q * x - P * m x),
    fun x => sgnR ((x : ℝ) * α - (m x : ℝ)), p, j, hpm, hj, hpj, ?_, hmp, hmE,
    fun x _ => sgnR_cases _, fun x _ => sgnR_mul _, fun x _ => rfl, ?_⟩
  · -- z_p = z_j = |e_j|·p
    show sgnR ((p : ℝ) * α - (m p : ℝ)) * (Q * p - P * m p)
      = sgnR ((j : ℝ) * α - (m j : ℝ)) * (Q * j - P * m j)
    have h1 := hzR p
    have h2 := hzR j
    rw [hmp, abs_zero, mul_zero, add_zero, sgnR_pos 0 (le_refl 0)] at h1
    have h3 : ((sgnR ((p : ℝ) * α - (m p : ℝ)) * (Q * p - P * m p) : ℤ) : ℝ)
        = ((sgnR ((j : ℝ) * α - (m j : ℝ)) * (Q * j - P * m j) : ℤ) : ℝ) := by
      rw [hmp, sgnR_pos 0 (le_refl 0), h1, h2, hPR']
      push_cast <;> ring
    exact_mod_cast h3
  · -- 全正
    intro x hx
    show 0 < sgnR ((x : ℝ) * α - (m x : ℝ)) * (Q * x - P * m x)
    have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hpos x hx
    have hreal : (0 : ℝ) < ((sgnR ((x : ℝ) * α - (m x : ℝ)) * (Q * x - P * m x) : ℤ) : ℝ) := by
      rw [hzR x]
      by_cases hex : 0 ≤ (x : ℝ) * α - (m x : ℝ)
      · rw [sgnR_pos _ hex, Int.cast_one, one_mul]
        have h1 := mul_pos hejpos hxR
        have h2 := mul_nonneg hPR.le (abs_nonneg ((x : ℝ) * α - (m x : ℝ)))
        linarith
      · have hlt : (x : ℝ) * α - (m x : ℝ) < 0 := lt_of_not_le hex
        have hσx := sgnR_neg _ hlt
        have hcand : (x : ℝ) * α - (m x : ℝ) ≠ 0 ∧ sgnR ((x : ℝ) * α - (m x : ℝ)) * x < p := by
          refine ⟨ne_of_lt hlt, ?_⟩
          rw [hσx]
          have := hpos x hx
          omega
        have hm : |(j : ℝ) * α - (m j : ℝ)|
              / ((p : ℝ) - ((sgnR ((j : ℝ) * α - (m j : ℝ)) * j : ℤ) : ℝ))
            ≤ |(x : ℝ) * α - (m x : ℝ)|
              / ((p : ℝ) - ((sgnR ((x : ℝ) * α - (m x : ℝ)) * x : ℤ) : ℝ)) := hmin x hx hcand
        have hdj : (p : ℝ) - ((sgnR ((j : ℝ) * α - (m j : ℝ)) * j : ℤ) : ℝ) = (P : ℝ) := by
          rw [hPR']
          push_cast <;> ring
        have hdx : (p : ℝ) - ((sgnR ((x : ℝ) * α - (m x : ℝ)) * x : ℤ) : ℝ) = (p : ℝ) + (x : ℝ) := by
          rw [hσx]
          push_cast <;> ring
        have hpR : (0 : ℝ) < (p : ℝ) := by exact_mod_cast hp0
        have hpx : (0 : ℝ) < (p : ℝ) + (x : ℝ) := by linarith
        rw [hdj, hdx, div_le_div_iff₀ hPR hpx] at hm
        rw [hσx]
        have e3 : |(j : ℝ) * α - (m j : ℝ)| * ((((-1 : ℤ)) : ℝ) * (x : ℝ))
            = -(|(j : ℝ) * α - (m j : ℝ)| * (x : ℝ)) := by
          push_cast <;> ring
        have e4 : |(j : ℝ) * α - (m j : ℝ)| * ((p : ℝ) + (x : ℝ))
            = |(j : ℝ) * α - (m j : ℝ)| * (p : ℝ) + |(j : ℝ) * α - (m j : ℝ)| * (x : ℝ) := by ring
        have e5 : |(x : ℝ) * α - (m x : ℝ)| * (P : ℝ) = (P : ℝ) * |(x : ℝ) * α - (m x : ℝ)| := by ring
        rw [e3]
        have h1 := mul_pos hejpos hpR
        linarith
    exact_mod_cast hreal

/-! #### （一）DIRECTED §4：同向取整，父子共用时间 -/

/-- 已证（DIRECTED §4 核心）：给定压缩数据（各行 x α = m x + e x，|e| ≤ εK，σ 为 e 的符号，z = σ(Q x − P m)），
    下层父时间 τ（各 z 行 cdist ≥ a1）、整数 ℓ（|ℓ − Pτ| ≤ 1），以及每个保留行的条件：
    或零误差，或按 Δ = ℓ − Pτ 的符号落在对应的方向窗内。令 t = {Qτ + Δα}。则
    σ x t ≡ zτ + Δ|e| (mod 1)，保留行 cdist ≥ a1，全行 cdist ≥ aN，且 0 < t < 1。
    数值约定：εK ≤ a0 − a1（强边余量）、aN ≤ a1 − εK（父门槛）。 -/
theorem dr_core (v : List ℤ) (i0 : ℤ) (hi0 : i0 ∈ v)
    (a0 a1 aN εK : ℝ) (haN : 0 < aN) (hg1 : εK ≤ a0 - a1) (hg2 : aN ≤ a1 - εK) (hε : 0 ≤ εK)
    (α τ : ℝ) (P Q ℓ : ℤ) (m z σ : ℤ → ℤ)
    (hE : ∀ x ∈ v, |(x : ℝ) * α - (m x : ℝ)| ≤ εK)
    (hσ : ∀ x ∈ v, σ x = 1 ∨ σ x = -1)
    (hσe : ∀ x ∈ v, (σ x : ℝ) * ((x : ℝ) * α - (m x : ℝ)) = |(x : ℝ) * α - (m x : ℝ)|)
    (hz : ∀ x ∈ v, z x = σ x * (Q * x - P * m x))
    (hΔ : |(ℓ : ℝ) - (P : ℝ) * τ| ≤ 1)
    (hpar : ∀ x ∈ v, a1 ≤ cdist ((z x : ℝ) * τ))
    (hwin : ∀ x ∈ v, x ≠ i0 → (x : ℝ) * α - (m x : ℝ) = 0 ∨
      (0 ≤ (ℓ : ℝ) - (P : ℝ) * τ ∧ a1 ≤ Int.fract ((z x : ℝ) * τ) ∧
        Int.fract ((z x : ℝ) * τ) ≤ 1 - a0) ∨
      ((ℓ : ℝ) - (P : ℝ) * τ ≤ 0 ∧ a0 ≤ Int.fract ((z x : ℝ) * τ) ∧
        Int.fract ((z x : ℝ) * τ) ≤ 1 - a1)) :
    ∃ t : ℝ, 0 < t ∧ t < 1 ∧ (∀ x ∈ v, x ≠ i0 → a1 ≤ cdist ((x : ℝ) * t)) ∧
      (∀ x ∈ v, aN ≤ cdist ((x : ℝ) * t)) := by
  have hphase : ∀ x ∈ v,
      cdist ((x : ℝ) * Int.fract ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α))
      = cdist ((z x : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * |(x : ℝ) * α - (m x : ℝ)|) := by
    intro x hx
    have hf : Int.fract ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α)
        = ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α)
          - ((⌊(Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α⌋ : ℤ) : ℝ) := rfl
    have e1 : (x : ℝ) * Int.fract ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α)
        = (x : ℝ) * ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α)
          + ((-(x * ⌊(Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α⌋) : ℤ) : ℝ) := by
      rw [hf]
      push_cast <;> ring
    rw [e1, cdist_add_int]
    have e2 : (σ x : ℝ) * ((x : ℝ) * ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α))
        = (z x : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * |(x : ℝ) * α - (m x : ℝ)|
          + ((σ x * ℓ * m x : ℤ) : ℝ) := by
      rw [← hσe x hx, hz x hx]
      push_cast <;> ring
    rcases hσ x hx with h1 | h1
    · rw [h1] at e2
      have e3 : ((1 : ℤ) : ℝ) * ((x : ℝ) * ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α))
          = (x : ℝ) * ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α) := by
        rw [Int.cast_one, one_mul]
      rw [e3] at e2
      rw [e2, cdist_add_int]
    · rw [h1] at e2
      have e3 : ((-1 : ℤ) : ℝ) * ((x : ℝ) * ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α))
          = -((x : ℝ) * ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α)) := by
        rw [Int.cast_neg, Int.cast_one, neg_one_mul]
      rw [e3] at e2
      have hn := cdist_neg ((x : ℝ) * ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α))
      rw [← hn, e2, cdist_add_int]
  have hδ : ∀ x ∈ v, abs (((ℓ : ℝ) - (P : ℝ) * τ) * |(x : ℝ) * α - (m x : ℝ)|) ≤ εK := by
    intro x hx
    rw [abs_mul, abs_abs]
    have h := mul_le_mul hΔ (hE x hx) (abs_nonneg _) zero_le_one
    linarith
  have hall : ∀ x ∈ v,
      aN ≤ cdist ((x : ℝ) * Int.fract ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α)) := by
    intro x hx
    rw [hphase x hx]
    have h1 := cdist_sub_abs ((z x : ℝ) * τ)
      (((ℓ : ℝ) - (P : ℝ) * τ) * |(x : ℝ) * α - (m x : ℝ)|)
    have h2 := hδ x hx
    have h3 := hpar x hx
    linarith
  have hret : ∀ x ∈ v, x ≠ i0 →
      a1 ≤ cdist ((x : ℝ) * Int.fract ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α)) := by
    intro x hx hxi
    rw [hphase x hx]
    have hea : 0 ≤ |(x : ℝ) * α - (m x : ℝ)| := abs_nonneg _
    have hdabs := hδ x hx
    have hdu := le_abs_self (((ℓ : ℝ) - (P : ℝ) * τ) * |(x : ℝ) * α - (m x : ℝ)|)
    have hdl := neg_abs_le (((ℓ : ℝ) - (P : ℝ) * τ) * |(x : ℝ) * α - (m x : ℝ)|)
    have hfr0 := Int.fract_nonneg ((z x : ℝ) * τ)
    rcases hwin x hx hxi with h0 | ⟨hΔ0, hw1, hw2⟩ | ⟨hΔ0, hw1, hw2⟩
    · rw [h0, abs_zero, mul_zero, add_zero]
      exact hpar x hx
    · have hd0 : 0 ≤ ((ℓ : ℝ) - (P : ℝ) * τ) * |(x : ℝ) * α - (m x : ℝ)| := mul_nonneg hΔ0 hea
      exact cdist_win _ _ _ (by linarith) (by linarith) (by linarith) (by linarith)
    · have hd0 : ((ℓ : ℝ) - (P : ℝ) * τ) * |(x : ℝ) * α - (m x : ℝ)|
          ≤ 0 * |(x : ℝ) * α - (m x : ℝ)| := mul_le_mul_of_nonneg_right hΔ0 hea
      rw [zero_mul] at hd0
      exact cdist_win _ _ _ (by linarith) (by linarith) (by linarith) (by linarith)
  have hc0 : cdist (0 : ℝ) = 0 := by
    have h := cdist_intCast' 0
    simpa using h
  have ht0 : 0 < Int.fract ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α) := by
    rcases lt_or_eq_of_le (Int.fract_nonneg ((Q : ℝ) * τ + ((ℓ : ℝ) - (P : ℝ) * τ) * α)) with h | h
    · exact h
    · exfalso
      have h1 := hall i0 hi0
      rw [← h, mul_zero, hc0] at h1
      linarith
  exact ⟨_, ht0, Int.fract_lt_one _, hret, hall⟩

/-- 已证（DIRECTED §3 方向）：x > 0，η 为强点（cdist ≥ a0）、τ 为父点（cdist ≥ a1），且 ⌊xη⌋ = ⌊xτ⌋。
    τ ≤ η ⇒ {xτ} ∈ [a1, 1 − a0]；η < τ ⇒ {xτ} ∈ [a0, 1 − a1]。 -/
theorem dir_win (x : ℤ) (hx : 0 < x) (η τ a0 a1 : ℝ)
    (hη : a0 ≤ cdist ((x : ℝ) * η)) (hτ : a1 ≤ cdist ((x : ℝ) * τ))
    (hfl : ⌊(x : ℝ) * η⌋ = ⌊(x : ℝ) * τ⌋) :
    (τ ≤ η → a1 ≤ Int.fract ((x : ℝ) * τ) ∧ Int.fract ((x : ℝ) * τ) ≤ 1 - a0) ∧
    (η < τ → a0 ≤ Int.fract ((x : ℝ) * τ) ∧ Int.fract ((x : ℝ) * τ) ≤ 1 - a1) := by
  have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hx
  have hfη : Int.fract ((x : ℝ) * η) = (x : ℝ) * η - ((⌊(x : ℝ) * η⌋ : ℤ) : ℝ) := rfl
  have hfτ : Int.fract ((x : ℝ) * τ) = (x : ℝ) * τ - ((⌊(x : ℝ) * τ⌋ : ℤ) : ℝ) := rfl
  have hd : Int.fract ((x : ℝ) * τ) - Int.fract ((x : ℝ) * η) = (x : ℝ) * (τ - η) := by
    rw [hfη, hfτ, hfl]
    ring
  have hcη : cdist ((x : ℝ) * η)
      = min (Int.fract ((x : ℝ) * η)) (1 - Int.fract ((x : ℝ) * η)) := rfl
  have hcτ : cdist ((x : ℝ) * τ)
      = min (Int.fract ((x : ℝ) * τ)) (1 - Int.fract ((x : ℝ) * τ)) := rfl
  rw [hcη] at hη
  rw [hcτ] at hτ
  have hη1 := le_trans hη (min_le_left _ _)
  have hη2 := le_trans hη (min_le_right _ _)
  have hτ1 := le_trans hτ (min_le_left _ _)
  have hτ2 := le_trans hτ (min_le_right _ _)
  constructor
  · intro h
    have hm : (x : ℝ) * (τ - η) ≤ (x : ℝ) * 0 :=
      mul_le_mul_of_nonneg_left (by linarith) hxR.le
    rw [mul_zero] at hm
    constructor <;> linarith
  · intro h
    have hm : 0 < (x : ℝ) * (τ - η) := mul_pos hxR (by linarith)
    constructor <;> linarith

/-! #### 列表小引理 -/

/-- 已证：映射后无重复 ⇒ 原列无重复。 -/
theorem nodup_of_map {α β : Type} (f : α → β) : ∀ l : List α, (l.map f).Nodup → l.Nodup
  | [], _ => List.nodup_nil
  | a :: l, h => by
      rw [List.map_cons, List.nodup_cons] at h
      rw [List.nodup_cons]
      exact ⟨fun ha => h.1 (List.mem_map.2 ⟨a, ha, rfl⟩), nodup_of_map f l h.2⟩

/-- 已证：映射后无重复 ⇒ 映射在成员上单射。 -/
theorem inj_of_nodup_map {α β : Type} (f : α → β) : ∀ l : List α, (l.map f).Nodup →
    ∀ x ∈ l, ∀ y ∈ l, f x = f y → x = y
  | [], _, x, hx, _, _, _ => by simp at hx
  | a :: l, h, x, hx, y, hy, hxy => by
      rw [List.map_cons, List.nodup_cons] at h
      rcases List.mem_cons.1 hx with ex | ex <;> rcases List.mem_cons.1 hy with ey | ey
      · rw [ex, ey]
      · exfalso
        apply h.1
        rw [← ex, hxy]
        exact List.mem_map.2 ⟨y, ey, rfl⟩
      · exfalso
        apply h.1
        rw [← ey, ← hxy]
        exact List.mem_map.2 ⟨x, ex, rfl⟩
      · exact inj_of_nodup_map f l h.2 x ex y ey hxy

/-- 已证：正列的规范列中的成员都在原列中。 -/
theorem normL_mem (L : List ℤ) (hpos : ∀ y ∈ L, 0 < y) (x : ℤ) (hx : x ∈ normL L) : x ∈ L := by
  unfold normL at hx
  obtain ⟨n, hn, rfl⟩ := List.mem_map.1 hx
  rw [List.mem_dedup] at hn
  unfold absList at hn
  obtain ⟨y, hy, rfl⟩ := List.mem_map.1 hn
  show ((y.natAbs : ℕ) : ℤ) ∈ L
  rw [Int.natAbs_of_nonneg (hpos y hy).le]
  exact hy

/-- 已证：规范列与原列等长 ⇒ 原列无重复。 -/
theorem normL_len_eq (L : List ℤ) (h : (normL L).length = L.length) : L.Nodup := by
  unfold normL at h
  rw [List.length_map] at h
  have hsub := List.dedup_sublist (absList L)
  have hlen : (absList L).length = L.length := by
    unfold absList
    rw [List.length_map]
  have heq := hsub.eq_of_length (by rw [h, hlen])
  have hnd : (absList L).Nodup := by
    rw [← heq]
    exact List.nodup_dedup _
  unfold absList at hnd
  exact nodup_of_map _ L hnd

/-! #### （二）较小 G：成员形 GM 与 LG -/

/-- 成员形 G：U 中删去 w；η 为保留行的强点（门槛 M−1），τ 为全列父安全点（门槛 M），
    保留行在 η、τ 圈号相同。 -/
def GM (M : ℕ) (U : List ℤ) (w : ℤ) : Prop :=
  ∃ η τ : ℝ, (∀ y ∈ U, y ≠ w → (1 : ℝ) / ((M - 1 : ℕ) : ℝ) ≤ cdist ((y : ℝ) * η)) ∧
    (∀ y ∈ U, (1 : ℝ) / (M : ℝ) ≤ cdist ((y : ℝ) * τ)) ∧
    (∀ y ∈ U, y ≠ w → ⌊(y : ℝ) * η⌋ = ⌊(y : ℝ) * τ⌋)

/-- M 人较小 G：每个长 M−1 的相异正列（不必本原）有某个 w 使 GM 成立。 -/
def LG (M : ℕ) : Prop :=
  ∀ U : List ℤ, U.length = M - 1 → U.Nodup → (∀ x ∈ U, 0 < x) → ∃ w ∈ U, GM M U w

/-- 已证（同圈即不跨整数）：沿 [s, t] 放宽安全的正速度行，在 s、t 的圈号相同。 -/
theorem no_cross (N : ℕ) (hN : 0 < N) (c : List ℤ) (s t : ℝ) (h : R40Along N c s t)
    (x : ℤ) (hx : x ∈ c) (hxpos : 0 < x) : ⌊(x : ℝ) * s⌋ = ⌊(x : ℝ) * t⌋ := by
  have hxR : (0 : ℝ) < (x : ℝ) := by exact_mod_cast hxpos
  have hNR : (0 : ℝ) < 1 / (N : ℝ) := one_div_pos.2 (by exact_mod_cast hN)
  have key : ∀ a b : ℝ, min s t ≤ a → b ≤ max s t → a ≤ b →
      ¬ ⌊(x : ℝ) * a⌋ < ⌊(x : ℝ) * b⌋ := by
    intro a b ha hb hab hlt
    have h1 : ((⌊(x : ℝ) * b⌋ : ℤ) : ℝ) ≤ (x : ℝ) * b := Int.floor_le _
    have h2 : (x : ℝ) * a < ((⌊(x : ℝ) * b⌋ : ℤ) : ℝ) := Int.floor_lt.1 hlt
    have hτa : a < ((⌊(x : ℝ) * b⌋ : ℤ) : ℝ) / (x : ℝ) := by
      rw [lt_div_iff₀ hxR, mul_comm a (x : ℝ)]
      exact h2
    have hτb : ((⌊(x : ℝ) * b⌋ : ℤ) : ℝ) / (x : ℝ) ≤ b := by
      rw [div_le_iff₀ hxR, mul_comm b (x : ℝ)]
      exact h1
    have hrow := h (((⌊(x : ℝ) * b⌋ : ℤ) : ℝ) / (x : ℝ)) (by linarith) (by linarith) x hx
    rw [tfn_mul_div_self _ _ hxR.ne', cdist_intCast'] at hrow
    linarith
  rcases le_total s t with hst | hts
  · have hle : ⌊(x : ℝ) * s⌋ ≤ ⌊(x : ℝ) * t⌋ :=
      Int.floor_mono (mul_le_mul_of_nonneg_left hst hxR.le)
    exact le_antisymm hle (not_lt.1 (key s t (min_le_left _ _) (le_max_right _ _) hst))
  · have hle : ⌊(x : ℝ) * t⌋ ≤ ⌊(x : ℝ) * s⌋ :=
      Int.floor_mono (mul_le_mul_of_nonneg_left hts hxR.le)
    exact (le_antisymm hle (not_lt.1 (key t s (min_le_right _ _) (le_max_left _ _) hts))).symm

/-- 已证：GAt ⇒ 成员形 GM。 -/
theorem gm_of_gAt (N : ℕ) (hN : 2 ≤ N) (a b : List ℤ) (w : ℤ) (hpos : ∀ x ∈ a ++ w :: b, 0 < x)
    (h : GAt N a b w) : GM N (a ++ w :: b) w := by
  obtain ⟨s, t, hs, ht, hseg⟩ := h
  have hmem : ∀ y ∈ a ++ w :: b, y ≠ w → y ∈ a ++ b := by
    intro y hy hyw
    rcases List.mem_append.1 hy with h1 | h1
    · exact List.mem_append.2 (Or.inl h1)
    · rcases List.mem_cons.1 h1 with h2 | h2
      · exact absurd h2 hyw
      · exact List.mem_append.2 (Or.inr h2)
  refine ⟨s, t, fun y hy hyw => hs.2.2 y (hmem y hy hyw), fun y hy => ht.2.2 y hy,
    fun y hy hyw => ?_⟩
  exact no_cross N (by omega) (a ++ b) s t hseg y (hmem y hy hyw) (hpos y hy)

/-- 已证（GM 按公因数搬回）：U 各项被 d > 0 整除，U/d 的 GM 给 U 的 GM（时间各除以 d）。 -/
theorem gm_scale (M : ℕ) (U : List ℤ) (d : ℤ) (hd0 : 0 < d) (hmul : ∀ x ∈ U, d * (x / d) = x)
    (w' : ℤ) (hw' : w' ∈ U.map (fun x => x / d)) (h : GM M (U.map (fun x => x / d)) w') :
    ∃ w ∈ U, GM M U w := by
  obtain ⟨w, hwU, hww⟩ := List.mem_map.1 hw'
  obtain ⟨η, τ, h1, h2, h3⟩ := h
  have hdR : (0 : ℝ) < (d : ℝ) := by exact_mod_cast hd0
  have hph : ∀ x ∈ U, ∀ θ : ℝ, (x : ℝ) * (θ / (d : ℝ)) = ((x / d : ℤ) : ℝ) * θ := by
    intro x hx θ
    have hxR : (x : ℝ) = (d : ℝ) * ((x / d : ℤ) : ℝ) := by
      have h5 := hmul x hx
      exact_mod_cast h5.symm
    rw [hxR]
    calc (d : ℝ) * ((x / d : ℤ) : ℝ) * (θ / (d : ℝ))
        = ((x / d : ℤ) : ℝ) * ((d : ℝ) * (θ / (d : ℝ))) := by ring
      _ = ((x / d : ℤ) : ℝ) * θ := by rw [tfn_mul_div_self _ _ hdR.ne']
  have hne : ∀ y ∈ U, y ≠ w → y / d ≠ w' := by
    intro y hy hyw hyd
    apply hyw
    rw [← hmul y hy, ← hmul w hwU, hyd, hww]
  refine ⟨w, hwU, η / (d : ℝ), τ / (d : ℝ), ?_, ?_, ?_⟩
  · intro y hy hyw
    rw [hph y hy η]
    exact h1 (y / d) (List.mem_map.2 ⟨y, hy, rfl⟩) (hne y hy hyw)
  · intro y hy
    rw [hph y hy τ]
    exact h2 (y / d) (List.mem_map.2 ⟨y, hy, rfl⟩)
  · intro y hy hyw
    rw [hph y hy η, hph y hy τ]
    exact h3 (y / d) (List.mem_map.2 ⟨y, hy, rfl⟩) (hne y hy hyw)

/-- 已证（two_rows 的带窗版，证明逐字沿用 v18a two_rows）：另给出 a t ∈ [1/3, 2/3]。 -/
theorem two_rows_win (a b : ℕ) (ha : 0 < a) (hab : a ≤ b) :
    ∃ t : ℝ, 0 < t ∧ t < 1 ∧ 1 / 3 ≤ (a : ℝ) * t ∧ (a : ℝ) * t ≤ 2 / 3 ∧
      1 / 3 ≤ cdist ((b : ℝ) * t) := by
  obtain ⟨k, hk1, hk2⟩ := floor_div_exists a ha (2 * (a + b))
  have hkpos : 0 < k := by
    rcases Nat.eq_zero_or_pos k with h0 | h0
    · subst h0
      rw [Nat.mul_zero] at hk2
      omega
    · exact h0
  have hak : a * 1 ≤ a * k := Nat.mul_le_mul (le_refl a) (show 1 ≤ k by omega)
  rw [Nat.mul_one] at hak
  have hlow : a + b ≤ 3 * (a * k) := by omega
  have hk' : 1 * k ≤ a * k := Nat.mul_le_mul (show 1 ≤ a by omega) (le_refl k)
  rw [Nat.one_mul] at hk'
  have hkn : k < a + b := by omega
  have hS : (0 : ℝ) < (a : ℝ) + (b : ℝ) := by
    have h : 0 < a + b := by omega
    exact_mod_cast h
  have hlowR : (a : ℝ) + (b : ℝ) ≤ 3 * ((a : ℝ) * (k : ℝ)) := by exact_mod_cast hlow
  have hupR : 3 * ((a : ℝ) * (k : ℝ)) ≤ 2 * ((a : ℝ) + (b : ℝ)) := by exact_mod_cast hk1
  have hkR : (0 : ℝ) < (k : ℝ) := by exact_mod_cast hkpos
  have hknR : (k : ℝ) < (a : ℝ) + (b : ℝ) := by exact_mod_cast hkn
  have hx1 : 1 / 3 ≤ (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ))) := by
    rw [← mul_div_assoc, le_div_iff₀ hS]
    linarith
  have hx2 : (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ))) ≤ 2 / 3 := by
    rw [← mul_div_assoc, div_le_iff₀ hS]
    linarith
  refine ⟨(k : ℝ) / ((a : ℝ) + (b : ℝ)), div_pos hkR hS, (div_lt_one hS).2 hknR, hx1, hx2, ?_⟩
  · have hbt : (b : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ)))
        = (k : ℝ) - (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ))) := by
      have e := tfn_mul_div_self ((a : ℝ) + (b : ℝ)) (k : ℝ) hS.ne'
      calc (b : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ)))
          = ((a : ℝ) + (b : ℝ)) * ((k : ℝ) / ((a : ℝ) + (b : ℝ)))
            - (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ))) := by ring
        _ = (k : ℝ) - (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ))) := by rw [e]
    apply cdist_window _ (1 - (a : ℝ) * ((k : ℝ) / ((a : ℝ) + (b : ℝ)))) _
      (by linarith) (by linarith)
    rw [Int.fract_eq_iff]
    refine ⟨by linarith, by linarith, (k : ℤ) - 1, ?_⟩
    rw [hbt]
    push_cast
    ring

/-- 已证（三人基底）：0 < a ≤ c，L 只含 a、c。删 c，保留 a：η = (1/2)/a 使 a η = 1/2；
    τ 取 two_rows_win 的时间（a τ ∈ [1/3, 2/3]，c 行 ≥ 1/3）。两点 a 都在第零圈。 -/
theorem gm3 (a c : ℤ) (ha : 0 < a) (hac : a ≤ c) (L : List ℤ) (hL : ∀ y ∈ L, y = a ∨ y = c) :
    GM 3 L c := by
  obtain ⟨na, hna⟩ : ∃ na : ℕ, (na : ℤ) = a := ⟨a.toNat, Int.toNat_of_nonneg ha.le⟩
  obtain ⟨nc, hnc⟩ : ∃ nc : ℕ, (nc : ℤ) = c := ⟨c.toNat, Int.toNat_of_nonneg (by omega)⟩
  obtain ⟨τ, hτ0, hτ1, hw1, hw2, hcτ⟩ := two_rows_win na nc (by omega) (by omega)
  have haN : ((na : ℕ) : ℝ) = (a : ℝ) := by
    rw [← hna]
    norm_cast
  have hcN : ((nc : ℕ) : ℝ) = (c : ℝ) := by
    rw [← hnc]
    norm_cast
  rw [haN] at hw1 hw2
  rw [hcN] at hcτ
  have haR : (0 : ℝ) < (a : ℝ) := by exact_mod_cast ha
  have e2 : (1 : ℝ) / (((3 - 1 : ℕ)) : ℝ) = 1 / 2 := by norm_num
  have e3 : (1 : ℝ) / ((3 : ℕ) : ℝ) = 1 / 3 := by norm_num
  have hηa : (a : ℝ) * ((1 / 2) / (a : ℝ)) = 1 / 2 := tfn_mul_div_self _ _ haR.ne'
  have haτ : 1 / 3 ≤ cdist ((a : ℝ) * τ) :=
    cdist_window _ _ (Int.fract_eq_self.2 ⟨by linarith, by linarith⟩) hw1 hw2
  refine ⟨(1 / 2) / (a : ℝ), τ, ?_, ?_, ?_⟩
  · intro y hy hyc
    rcases hL y hy with e | e
    · rw [e, e2, hηa]
      exact le_of_eq cdist_half.symm
    · exact absurd e hyc
  · intro y hy
    rw [e3]
    rcases hL y hy with e | e
    · rw [e]
      exact haτ
    · rw [e]
      exact hcτ
  · intro y hy hyc
    rcases hL y hy with e | e
    · rw [e, hηa]
      have h1 : ⌊(1 / 2 : ℝ)⌋ = 0 := Int.floor_eq_iff.2 ⟨by norm_num, by norm_num⟩
      have h2 : ⌊(a : ℝ) * τ⌋ = 0 := Int.floor_eq_iff.2 ⟨by push_cast; linarith, by push_cast; linarith⟩
      rw [h1, h2]
    · exact absurd e hyc

/-- 已证：LG 3（任意两个相异正整数，删较大者）。 -/
theorem lg_three : LG 3 := by
  unfold LG
  intro U hlen _ hpos
  have h2 : U.length = 2 := by omega
  obtain ⟨x, y, rfl⟩ := List.length_eq_two.1 h2
  have hx := hpos x (List.mem_cons.2 (Or.inl rfl))
  have hy := hpos y (List.mem_cons.2 (Or.inr (List.mem_singleton.2 rfl)))
  have hmem : ∀ u ∈ [x, y], u = x ∨ u = y := by
    intro u hu
    rcases List.mem_cons.1 hu with e | e
    · exact Or.inl e
    · exact Or.inr (List.mem_singleton.1 e)
  rcases le_total x y with hxy | hyx
  · exact ⟨y, List.mem_cons.2 (Or.inr (List.mem_singleton.2 rfl)), gm3 x y hx hxy [x, y] hmem⟩
  · refine ⟨x, List.mem_cons.2 (Or.inl rfl), gm3 y x hy hyx [x, y] ?_⟩
    intro u hu
    rcases hmem u hu with e | e
    · exact Or.inr e
    · exact Or.inl e

/-! #### 第一环的逐人数形与局部 E -/

/-- 第一环在固定人数 N 的形式（N < 4 时为空命题）。 -/
def FR_at (N : ℕ) : Prop :=
  4 ≤ N → ∀ v : List ℤ, v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) → PrimL v →
    (∀ (a b : List ℤ) (w : ℤ), v = a ++ w :: b → ∃ s : ℝ, SafeL (N - 1) (a ++ b) s) →
    ¬ AllFail N v

/-- 已证：逐人数的第一环 ⇒ FirstRing。 -/
theorem firstRing_of_FR_at (h : ∀ N, FR_at N) : FirstRing :=
  fun N v hN hlen hnd hpos hp hk => h N hN v hlen hnd hpos hp hk

/-- 已证（E_distinct 的局部版，证明逐字沿用 v18a，只把全局 FirstRing 换成本人数 FR_at N）。 -/
theorem E_distinct_loc (N : ℕ) (hRN : FR_at N) (hN : 4 ≤ N) (IH : ∀ M, M < N → EN M) :
    ∀ (S : ℕ) (u : List ℤ), (∀ x ∈ u, x ≤ (S : ℤ)) → u.length = N - 1 → u.Nodup →
      (∀ x ∈ u, 0 < x) → ∃ t : ℝ, SafeL N u t
  | 0, u, hS, hlen, _, hpos => by
      exfalso
      have hne : u ≠ [] := by
        intro h
        have h0 : u.length = 0 := by simp [h]
        omega
      obtain ⟨x, hx⟩ := List.exists_mem_of_ne_nil u hne
      have h1 := hS x hx
      have h2 := hpos x hx
      omega
  | S + 1, u, hS, hlen, hnd, hpos => by
      by_cases hp : PrimL u
      · have hkids : ∀ (a b : List ℤ) (w : ℤ), u = a ++ w :: b →
            ∃ s : ℝ, SafeL (N - 1) (a ++ b) s := by
          intro a b w hu
          have hl : (a ++ b).length = N - 1 - 1 := by
            have hl0 : (a ++ w :: b).length = N - 1 := by rw [← hu]; exact hlen
            simp only [List.length_append, List.length_cons] at hl0
            simp only [List.length_append]
            omega
          have hnz : ∀ x ∈ a ++ b, x ≠ 0 := by
            intro x hx
            have hxu : x ∈ u := by
              rw [hu]
              rcases List.mem_append.1 hx with h | h
              · exact List.mem_append.2 (Or.inl h)
              · exact List.mem_append.2 (Or.inr (List.mem_cons.2 (Or.inr h)))
            exact (hpos x hxu).ne'
          exact IH (N - 1) (by omega) (a ++ b) hl hnz
        obtain ⟨a, b, w, hu, hG⟩ := exists_G (hRN hN u hlen hnd hpos hp hkids)
        obtain ⟨t, ht⟩ := safe_of_G hG
        refine ⟨t, ?_⟩
        rw [hu]
        exact ht
      · have hex : ∃ d : ℤ, 2 ≤ d ∧ ∀ x ∈ u, d ∣ x := by
          by_contra hc
          apply hp
          intro d hd hall
          exact hc ⟨d, hd, hall⟩
        obtain ⟨d, hd, hdiv⟩ := hex
        have hd0 : 0 < d := by omega
        have hmul : ∀ x ∈ u, d * (x / d) = x := fun x hx => Int.mul_ediv_cancel' (hdiv x hx)
        have hqpos : ∀ x ∈ u, 0 < x / d := by
          intro x hx
          by_contra hq
          have hq' : x / d ≤ 0 := le_of_not_lt hq
          have hm : d * (x / d) ≤ d * 0 := mul_le_mul_of_nonneg_left hq' hd0.le
          rw [mul_zero, hmul x hx] at hm
          have := hpos x hx
          linarith
        have hS' : ∀ y ∈ u.map (fun x => x / d), y ≤ (S : ℤ) := by
          intro y hy
          obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hy
          show x / d ≤ (S : ℤ)
          have h1 := hS x hx
          push_cast at h1
          have h2 : 2 * (x / d) ≤ d * (x / d) := mul_le_mul_of_nonneg_right hd (hqpos x hx).le
          have h3 := hmul x hx
          have h4 := hqpos x hx
          linarith
        have hlen' : (u.map (fun x => x / d)).length = N - 1 := by
          rw [List.length_map]
          exact hlen
        have hnd' : (u.map (fun x => x / d)).Nodup := by
          apply nodup_map_on _ u _ hnd
          intro x hx y hy hxy
          have hxy' : x / d = y / d := hxy
          rw [← hmul x hx, ← hmul y hy, hxy']
        have hpos' : ∀ y ∈ u.map (fun x => x / d), 0 < y := by
          intro y hy
          obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hy
          show 0 < x / d
          exact hqpos x hx
        obtain ⟨t, ht⟩ := E_distinct_loc N hRN hN IH S (u.map (fun x => x / d)) hS' hlen' hnd' hpos'
        have hdR : (0 : ℝ) < (d : ℝ) := by exact_mod_cast hd0
        have hd2 : (2 : ℝ) ≤ (d : ℝ) := by exact_mod_cast hd
        refine ⟨t / (d : ℝ), div_pos ht.1 hdR, ?_, ?_⟩
        · rw [div_lt_one hdR]
          linarith [ht.2.1]
        · intro x hx
          have hrow := ht.2.2 (x / d) (List.mem_map.2 ⟨x, hx, rfl⟩)
          have hxR : (x : ℝ) = (d : ℝ) * ((x / d : ℤ) : ℝ) := by
            have h5 := hmul x hx
            exact_mod_cast h5.symm
          have e : (x : ℝ) * (t / (d : ℝ)) = ((x / d : ℤ) : ℝ) * t := by
            rw [hxR]
            calc (d : ℝ) * ((x / d : ℤ) : ℝ) * (t / (d : ℝ))
                = ((x / d : ℤ) : ℝ) * ((d : ℝ) * (t / (d : ℝ))) := by ring
              _ = ((x / d : ℤ) : ℝ) * t := by rw [tfn_mul_div_self _ _ hdR.ne']
          rw [e]
          exact hrow

/-- 已证（E_step 的局部版：E₂、E₃ 用 en_two、en_three，第一环只用本人数 FR_at N）。 -/
theorem E_step_loc (N : ℕ) (hRN : FR_at N)
    (IH : ∀ M, M < N → EN M) : EN N := by
  by_cases hN1 : N ≤ 1
  · exact enat_le_one N hN1
  by_cases hN2 : N = 2
  · rw [hN2]
    exact en_two
  by_cases hN3 : N = 3
  · rw [hN3]
    exact en_three
  have hN : 4 ≤ N := by omega
  unfold EN
  intro v hlen hnz
  have hcov := normL_cover v
  have hle := normL_len v
  rcases Nat.lt_or_eq_of_le (show (normL v).length ≤ N - 1 by omega) with hlt | heq
  · obtain ⟨t, ht⟩ := IH ((normL v).length + 1) (by omega) (normL v) (by omega)
      (fun x hx => (normL_pos v hnz x hx).ne')
    have htN : SafeL N (normL v) t := r40_safe_mono (by omega) (by omega) ht
    exact ⟨t, safeL_cover N v (normL v) hcov t htN⟩
  · obtain ⟨S, hS⟩ := exists_bound (normL v)
    obtain ⟨t, ht⟩ := E_distinct_loc N hRN hN IH S (normL v) hS heq (normL_nodup v) (normL_pos v hnz)
    exact ⟨t, safeL_cover N v (normL v) hcov t ht⟩

/-- 已证：E 对一切 M ≤ n 成立，只要第一环对一切 M ≤ n 成立（E₂、E₃ 用 v18a 的 en_two、en_three）。 -/
theorem E_upto_loc : ∀ n : ℕ, (∀ M, M ≤ n → FR_at M) → ∀ M, M ≤ n → EN M
  | 0, _, M, hM => enat_le_one M (by omega)
  | n + 1, hR, M, hM => by
      rcases Nat.lt_or_eq_of_le hM with h | h
      · exact E_upto_loc n (fun K hK => hR K (by omega)) M (by omega)
      · rw [h]
        exact E_step_loc (n + 1) (hR (n + 1) (le_refl _))
          (fun K hK => E_upto_loc n (fun K' hK' => hR K' (by omega)) K (by omega))

/-- 已证（较小 G 的取得）：M ≥ 4，第一环在 M 成立，E_{M−1} 成立 ⇒ 任意相异正列（长 M−1，不必本原）有 GM。
    本原时由第一环；非本原时除公因数（对上界 S 归纳）再按 gm_scale 搬回。 -/
theorem lg_of_ring (M : ℕ) (hM : 4 ≤ M) (hR : FR_at M) (hE : EN (M - 1)) :
    ∀ (S : ℕ) (U : List ℤ), (∀ x ∈ U, x ≤ (S : ℤ)) → U.length = M - 1 → U.Nodup →
      (∀ x ∈ U, 0 < x) → ∃ w ∈ U, GM M U w
  | 0, U, hS, hlen, _, hpos => by
      exfalso
      have hne : U ≠ [] := by
        intro h
        have h0 : U.length = 0 := by simp [h]
        omega
      obtain ⟨x, hx⟩ := List.exists_mem_of_ne_nil U hne
      have h1 := hS x hx
      have h2 := hpos x hx
      omega
  | S + 1, U, hS, hlen, hnd, hpos => by
      by_cases hp : PrimL U
      · have hkids : ∀ (a b : List ℤ) (w : ℤ), U = a ++ w :: b →
            ∃ s : ℝ, SafeL (M - 1) (a ++ b) s := by
          intro a b w hu
          have hl : (a ++ b).length = M - 1 - 1 := by
            have hl0 : (a ++ w :: b).length = M - 1 := by rw [← hu]; exact hlen
            simp only [List.length_append, List.length_cons] at hl0
            simp only [List.length_append]
            omega
          have hnz : ∀ x ∈ a ++ b, x ≠ 0 := by
            intro x hx
            have hxu : x ∈ U := by
              rw [hu]
              rcases List.mem_append.1 hx with h | h
              · exact List.mem_append.2 (Or.inl h)
              · exact List.mem_append.2 (Or.inr (List.mem_cons.2 (Or.inr h)))
            exact (hpos x hxu).ne'
          exact hE (a ++ b) hl hnz
        obtain ⟨a, b, w, hu, hG⟩ := exists_G (hR hM U hlen hnd hpos hp hkids)
        have hpos' : ∀ x ∈ a ++ w :: b, 0 < x := by
          rw [← hu]
          exact hpos
        refine ⟨w, ?_, ?_⟩
        · rw [hu]
          exact List.mem_append.2 (Or.inr (List.mem_cons.2 (Or.inl rfl)))
        · rw [hu]
          exact gm_of_gAt M (by omega) a b w hpos' hG
      · have hex : ∃ d : ℤ, 2 ≤ d ∧ ∀ x ∈ U, d ∣ x := by
          by_contra hc
          apply hp
          intro d hd hall
          exact hc ⟨d, hd, hall⟩
        obtain ⟨d, hd, hdiv⟩ := hex
        have hd0 : 0 < d := by omega
        have hmul : ∀ x ∈ U, d * (x / d) = x := fun x hx => Int.mul_ediv_cancel' (hdiv x hx)
        have hqpos : ∀ x ∈ U, 0 < x / d := by
          intro x hx
          by_contra hq
          have hq' : x / d ≤ 0 := le_of_not_lt hq
          have hm : d * (x / d) ≤ d * 0 := mul_le_mul_of_nonneg_left hq' hd0.le
          rw [mul_zero, hmul x hx] at hm
          have := hpos x hx
          linarith
        have hS' : ∀ y ∈ U.map (fun x => x / d), y ≤ (S : ℤ) := by
          intro y hy
          obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hy
          show x / d ≤ (S : ℤ)
          have h1 := hS x hx
          push_cast at h1
          have h2 : 2 * (x / d) ≤ d * (x / d) := mul_le_mul_of_nonneg_right hd (hqpos x hx).le
          have h3 := hmul x hx
          have h4 := hqpos x hx
          linarith
        have hlen' : (U.map (fun x => x / d)).length = M - 1 := by
          rw [List.length_map]
          exact hlen
        have hnd' : (U.map (fun x => x / d)).Nodup := by
          apply nodup_map_on _ U _ hnd
          intro x hx y hy hxy
          have hxy' : x / d = y / d := hxy
          rw [← hmul x hx, ← hmul y hy, hxy']
        have hpos' : ∀ y ∈ U.map (fun x => x / d), 0 < y := by
          intro y hy
          obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hy
          show 0 < x / d
          exact hqpos x hx
        obtain ⟨w', hw', hgm⟩ := lg_of_ring M hM hR hE S (U.map (fun x => x / d)) hS' hlen' hnd' hpos'
        exact gm_scale M U d hd0 hmul w' hw' hgm

/-- 已证：LG M（M ≥ 4）由第一环在 M 与 E_{M−1} 给出。 -/
theorem lg_of_ring' (M : ℕ) (hM : 4 ≤ M) (hR : FR_at M) (hE : EN (M - 1)) : LG M := by
  unfold LG
  intro U hlen hnd hpos
  obtain ⟨S, hS⟩ := exists_bound U
  exact lg_of_ring M hM hR hE S U hS hlen hnd hpos

/-! #### （三）FULL-RANK 乙与条件总定理 -/

/-- 整圈回返 (R)：某行 p 与 0 < k < p，使各行 ‖k x / p‖ ≤ 1/K，K = q(q+1) = (N−1)N。 -/
def ReturnP (N : ℕ) (v : List ℤ) : Prop :=
  ∃ p ∈ v, ∃ k : ℤ, 0 < k ∧ k < p ∧
    ∀ x ∈ v, cdist ((x : ℝ) * ((k : ℝ) / (p : ℝ))) ≤ 1 / (((N - 1 : ℕ) : ℝ) * (N : ℝ))

/-- 已证：Q ≥ 4 时 DIRECTED 所需的四个数值事实。 -/
theorem dr_consts (Q : ℝ) (hQ : 4 ≤ Q) :
    1 / ((Q - 1) * Q) ≤ 1 / (Q - 2) - 1 / (Q - 1) ∧
    1 / Q ≤ 1 / (Q - 1) - 1 / ((Q - 1) * Q) ∧
    0 < 1 / Q ∧ 0 ≤ 1 / ((Q - 1) * Q) ∧ 1 / ((Q - 1) * Q) < 1 / 2 := by
  have h1 : (0 : ℝ) < Q - 2 := by linarith
  have h2 : (0 : ℝ) < Q - 1 := by linarith
  have h3 : (0 : ℝ) < Q := by linarith
  have h4 : (0 : ℝ) < (Q - 1) * Q := mul_pos h2 h3
  have h5 : (0 : ℝ) < (Q - 2) * (Q - 1) := mul_pos h1 h2
  have e1 : 1 / (Q - 2) - 1 / (Q - 1) = 1 / ((Q - 2) * (Q - 1)) := by
    rw [div_sub_div _ _ h1.ne' h2.ne', div_eq_div_iff h5.ne' h5.ne']
    ring
  have e2 : 1 / (Q - 1) - 1 / ((Q - 1) * Q) = 1 / Q := by
    rw [div_sub_div _ _ h2.ne' h4.ne', div_eq_div_iff (mul_pos h2 h4).ne' h3.ne']
    ring
  refine ⟨?_, le_of_eq e2.symm, one_div_pos.2 h3, (one_div_pos.2 h4).le, ?_⟩
  · rw [e1]
    apply one_div_le_one_div_of_le h5
    nlinarith
  · rw [one_div_lt_one_div h4 (by norm_num)]
    nlinarith

/-- 已证（原地 G ⇒ 不是全员失败）：v 无重复，i0 ∈ v，t ∈ (0,1)，删 i0 后各保留行达 1/(N−1)，全行达 1/N。 -/
theorem dr_close (N : ℕ) (hN : 2 ≤ N) (v : List ℤ) (hnd : v.Nodup) (i0 : ℤ) (hi0 : i0 ∈ v)
    (t : ℝ) (ht0 : 0 < t) (ht1 : t < 1)
    (hret : ∀ x ∈ v, x ≠ i0 → (1 : ℝ) / (((N - 1 : ℕ)) : ℝ) ≤ cdist ((x : ℝ) * t))
    (hall : ∀ x ∈ v, (1 : ℝ) / (N : ℝ) ≤ cdist ((x : ℝ) * t)) : ¬ AllFail N v := by
  intro hfail
  obtain ⟨a, c, hsplit⟩ := List.append_of_mem hi0
  apply hfail a c i0 hsplit
  have hnd' : (a ++ i0 :: c).Nodup := by
    rw [← hsplit]
    exact hnd
  have hnot : i0 ∉ a ++ c := (List.nodup_cons.1 (List.nodup_middle.1 hnd')).1
  have hmem : ∀ y ∈ a ++ c, y ∈ v ∧ y ≠ i0 := by
    intro y hy
    refine ⟨?_, fun e => hnot (by rw [← e]; exact hy)⟩
    rw [hsplit]
    rcases List.mem_append.1 hy with h | h
    · exact List.mem_append.2 (Or.inl h)
    · exact List.mem_append.2 (Or.inr (List.mem_cons.2 (Or.inr h)))
  have hs : SafeL (N - 1) (a ++ c) t :=
    ⟨ht0, ht1, fun y hy => hret y (hmem y hy).1 (hmem y hy).2⟩
  have hsN : SafeL N (a ++ c) t := r40_safe_mono (by omega) (Nat.sub_le N 1) hs
  refine ⟨t, t, hs, ⟨ht0, ht1, fun y hy => hall y ?_⟩, along_refl N (a ++ c) t hsN⟩
  rw [hsplit]
  exact hy

/-- 已证（DIRECTED 全文）：N ≥ 4，较小 E（M ≤ N − 2）与较小 G（LG (N−1)）可用。本原相异正列 v 若有整圈回返 (R)，
    则存在原地 G，故不是全员失败。压缩列 L′ = (v.erase j).map z 的规范列长度若 < N − 2，用较小 E 取 τ（方向任取，
    ℓ = ⌈Pτ⌉）；若恰为 N − 2，用较小 G 取 η、τ 与删速 w，按 τ ≤ η 取 ⌈Pτ⌉，否则 ⌊Pτ⌋；
    w = z_b 时删 j 保留零误差的 b，否则删 z 值为 w 的唯一原行。 -/
theorem dr_main (N : ℕ) (hN : 4 ≤ N) (hE : ∀ M, M ≤ N - 2 → EN M) (hLG : LG (N - 1))
    (v : List ℤ) (hlen : v.length = N - 1) (hnd : v.Nodup) (hpos : ∀ x ∈ v, 0 < x)
    (hp : PrimL v) (hret : ReturnP N v) : ¬ AllFail N v := by
  obtain ⟨p, hpm, k, hk0, hkp, hR⟩ := hret
  have hQ4 : (4 : ℝ) ≤ (N : ℝ) := by exact_mod_cast hN
  have cq : ((N - 1 : ℕ) : ℝ) = (N : ℝ) - 1 := by
    have h : N - 1 + 1 = N := by omega
    have h' : ((N - 1 : ℕ) : ℝ) + 1 = (N : ℝ) := by exact_mod_cast h
    linarith
  have cq1 : ((N - 1 - 1 : ℕ) : ℝ) = (N : ℝ) - 2 := by
    have h : N - 1 - 1 + 2 = N := by omega
    have h' : ((N - 1 - 1 : ℕ) : ℝ) + 2 = (N : ℝ) := by exact_mod_cast h
    linarith
  obtain ⟨hg1, hg2, haN, hε0, hεh⟩ := dr_consts (N : ℝ) hQ4
  have hR' : ∀ x ∈ v,
      cdist ((x : ℝ) * ((k : ℝ) / (p : ℝ))) ≤ 1 / (((N : ℝ) - 1) * (N : ℝ)) := by
    intro x hx
    have h := hR x hx
    rw [cq] at h
    exact h
  obtain ⟨α, P, Q, m, z, σ, b, j, hb, hj, hbj, hzbj, heb, hEm, hσ, hσe, hz, hzpos⟩ :=
    dr_compress v hpos hp _ hεh p k hpm hk0 hkp hR'
  have ha01 : 1 / ((N : ℝ) - 1) ≤ 1 / ((N : ℝ) - 2) := by linarith
  -- 压缩列
  have hcovL : ∀ x ∈ v, z x ∈ (v.erase j).map z := by
    intro x hx
    by_cases hxj : x = j
    · rw [hxj, ← hzbj]
      exact List.mem_map.2 ⟨b, (List.mem_erase_of_ne hbj).2 hb, rfl⟩
    · exact List.mem_map.2 ⟨x, (List.mem_erase_of_ne hxj).2 hx, rfl⟩
  have hLpos : ∀ y ∈ (v.erase j).map z, 0 < y := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := List.mem_map.1 hy
    exact hzpos x (List.mem_of_mem_erase hx)
  have hLlen : ((v.erase j).map z).length = N - 1 - 1 := by
    have h1 := List.length_erase_of_mem hj
    rw [List.length_map]
    try simp only [Nat.pred_eq_sub_one] at h1
    omega
  have hzU : ∀ x ∈ v, z x ∈ normL ((v.erase j).map z) := by
    intro x hx
    have h := normL_cover ((v.erase j).map z) (z x) (hcovL x hx)
    rw [Int.natAbs_of_nonneg (hzpos x hx).le] at h
    exact h
  have hUlen : (normL ((v.erase j).map z)).length ≤ N - 1 - 1 := by
    have h := normL_len ((v.erase j).map z)
    omega
  have hUpos : ∀ x ∈ normL ((v.erase j).map z), 0 < x :=
    normL_pos _ (fun y hy => (hLpos y hy).ne')
  rcases Nat.lt_or_eq_of_le hUlen with hlt | heq
  · -- 情形甲：较小 E
    obtain ⟨τ, hτ⟩ := hE ((normL ((v.erase j).map z)).length + 1) (by omega)
      (normL ((v.erase j).map z)) (by omega) (fun x hx => (hUpos x hx).ne')
    have hτs : SafeL (N - 1 - 1) (normL ((v.erase j).map z)) τ :=
      r40_safe_mono (by omega) (by omega) hτ
    have hz0 : ∀ x ∈ v, 1 / ((N : ℝ) - 2) ≤ cdist ((z x : ℝ) * τ) := by
      intro x hx
      have h := hτs.2.2 (z x) (hzU x hx)
      rw [cq1] at h
      exact h
    have hΔ : |((⌈(P : ℝ) * τ⌉ : ℤ) : ℝ) - (P : ℝ) * τ| ≤ 1 := by
      have h1 := Int.le_ceil ((P : ℝ) * τ)
      have h2 := Int.ceil_lt_add_one ((P : ℝ) * τ)
      rw [abs_le]
      constructor <;> linarith
    obtain ⟨t, ht0, ht1, hret', hall⟩ := dr_core v j hj (1 / ((N : ℝ) - 2)) (1 / ((N : ℝ) - 1))
      (1 / (N : ℝ)) (1 / (((N : ℝ) - 1) * (N : ℝ))) haN hg1 hg2 hε0 α τ P Q ⌈(P : ℝ) * τ⌉ m z σ
      hEm hσ hσe hz hΔ (fun x hx => le_trans ha01 (hz0 x hx)) (by
        intro x hx _
        right
        left
        have hc := hz0 x hx
        have hcd : cdist ((z x : ℝ) * τ)
            = min (Int.fract ((z x : ℝ) * τ)) (1 - Int.fract ((z x : ℝ) * τ)) := rfl
        rw [hcd] at hc
        have h1 := le_trans hc (min_le_left _ _)
        have h2 := le_trans hc (min_le_right _ _)
        have h3 := Int.le_ceil ((P : ℝ) * τ)
        refine ⟨by linarith, by linarith, by linarith⟩)
    apply dr_close N (by omega) v hnd j hj t ht0 ht1 _ hall
    intro x hx hxj
    rw [cq]
    exact hret' x hx hxj
  · -- 情形乙：较小 G
    obtain ⟨w, hwU, η, τ, hη, hτ, hfl⟩ :=
      hLG (normL ((v.erase j).map z)) heq (normL_nodup _) hUpos
    have hLnd : ((v.erase j).map z).Nodup := normL_len_eq _ (by rw [heq, hLlen])
    have hinj := inj_of_nodup_map z (v.erase j) hLnd
    have hτ' : ∀ x ∈ v, 1 / ((N : ℝ) - 1) ≤ cdist ((z x : ℝ) * τ) := by
      intro x hx
      have h := hτ (z x) (hzU x hx)
      rw [cq] at h
      exact h
    -- 选删行 i0：保留行中 z 值为 w 者必为零误差
    obtain ⟨i0, hi0, hPret⟩ : ∃ i0 ∈ v, ∀ x ∈ v, x ≠ i0 → z x = w →
        (x : ℝ) * α - (m x : ℝ) = 0 := by
      by_cases hwb : w = z b
      · refine ⟨j, hj, fun x hx hxj hzx => ?_⟩
        have hxe : x ∈ v.erase j := (List.mem_erase_of_ne hxj).2 hx
        have hbe : b ∈ v.erase j := (List.mem_erase_of_ne hbj).2 hb
        have hxb : x = b := hinj x hxe b hbe (by rw [hzx, hwb])
        rw [hxb]
        exact heb
      · have hwL := normL_mem _ hLpos w hwU
        obtain ⟨x0, hx0, hzx0⟩ := List.mem_map.1 hwL
        refine ⟨x0, List.mem_of_mem_erase hx0, fun x hx hxi hzx => ?_⟩
        exfalso
        by_cases hxj : x = j
        · apply hwb
          rw [← hzx, hxj, hzbj]
        · have hxe : x ∈ v.erase j := (List.mem_erase_of_ne hxj).2 hx
          exact hxi (hinj x hxe x0 hx0 (by rw [hzx, hzx0]))
    have hdir : ∀ x ∈ v, x ≠ i0 → z x ≠ w →
        (τ ≤ η → 1 / ((N : ℝ) - 1) ≤ Int.fract ((z x : ℝ) * τ) ∧
          Int.fract ((z x : ℝ) * τ) ≤ 1 - 1 / ((N : ℝ) - 2)) ∧
        (η < τ → 1 / ((N : ℝ) - 2) ≤ Int.fract ((z x : ℝ) * τ) ∧
          Int.fract ((z x : ℝ) * τ) ≤ 1 - 1 / ((N : ℝ) - 1)) := by
      intro x hx _ hzw
      have h1 := hη (z x) (hzU x hx) hzw
      rw [cq1] at h1
      exact dir_win (z x) (hzpos x hx) η τ _ _ h1 (hτ' x hx) (hfl (z x) (hzU x hx) hzw)
    by_cases hτη : τ ≤ η
    · have hΔ : |((⌈(P : ℝ) * τ⌉ : ℤ) : ℝ) - (P : ℝ) * τ| ≤ 1 := by
        have h1 := Int.le_ceil ((P : ℝ) * τ)
        have h2 := Int.ceil_lt_add_one ((P : ℝ) * τ)
        rw [abs_le]
        constructor <;> linarith
      obtain ⟨t, ht0, ht1, hret', hall⟩ := dr_core v i0 hi0 (1 / ((N : ℝ) - 2))
        (1 / ((N : ℝ) - 1)) (1 / (N : ℝ)) (1 / (((N : ℝ) - 1) * (N : ℝ))) haN hg1 hg2 hε0
        α τ P Q ⌈(P : ℝ) * τ⌉ m z σ hEm hσ hσe hz hΔ hτ' (by
          intro x hx hxi
          by_cases hzw : z x = w
          · left
            exact hPret x hx hxi hzw
          · right
            left
            have h3 := Int.le_ceil ((P : ℝ) * τ)
            obtain ⟨h4, h5⟩ := (hdir x hx hxi hzw).1 hτη
            exact ⟨by linarith, h4, h5⟩)
      apply dr_close N (by omega) v hnd i0 hi0 t ht0 ht1 _ hall
      intro x hx hxi
      rw [cq]
      exact hret' x hx hxi
    · have hΔ : |((⌊(P : ℝ) * τ⌋ : ℤ) : ℝ) - (P : ℝ) * τ| ≤ 1 := by
        have h1 := Int.floor_le ((P : ℝ) * τ)
        have h2 := Int.lt_floor_add_one ((P : ℝ) * τ)
        rw [abs_le]
        constructor <;> linarith
      obtain ⟨t, ht0, ht1, hret', hall⟩ := dr_core v i0 hi0 (1 / ((N : ℝ) - 2))
        (1 / ((N : ℝ) - 1)) (1 / (N : ℝ)) (1 / (((N : ℝ) - 1) * (N : ℝ))) haN hg1 hg2 hε0
        α τ P Q ⌊(P : ℝ) * τ⌋ m z σ hEm hσ hσe hz hΔ hτ' (by
          intro x hx hxi
          by_cases hzw : z x = w
          · left
            exact hPret x hx hxi hzw
          · right
            right
            have h3 := Int.floor_le ((P : ℝ) * τ)
            obtain ⟨h4, h5⟩ := (hdir x hx hxi hzw).2 (lt_of_not_le hτη)
            exact ⟨by linarith, h4, h5⟩)
      apply dr_close N (by omega) v hnd i0 hi0 t ht0 ht1 _ hall
      intro x hx hxi
      rw [cq]
      exact hret' x hx hxi

/-- 已证（FULL-RANK 乙 + 主链一步）：较小人数的第一环都成立时，人数 N 的第一环成立，只要：
    hFullA（¬FRk ⇒ 回返 (R)）、hOdd（全败 ⇒ OddP）、hSing（全败 ⇒ SingP）、hS（R48-S：满足三条的列不全败）。
    证明：较小 E 由 E_upto_loc，较小 G 由 lg_three / lg_of_ring'；若 v 全败而 ¬FRk，则 hFullA 给回返，
    dr_main 给矛盾，故 FRk v（这就是「最少失败列满秩」）；再由 hOdd、hSing 与 hS 得矛盾。 -/
theorem ring_step (FRk OddP SingP : List ℤ → Prop)
    (hFullA : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → ¬ FRk v → ReturnP N v)
    (hOdd : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → AllFail N v → OddP v)
    (hSing : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → AllFail N v → SingP v)
    (hS : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v →
      (∀ (a b : List ℤ) (w : ℤ), v = a ++ w :: b → ∃ s : ℝ, SafeL (N - 1) (a ++ b) s) →
      FRk v → OddP v → SingP v → (∀ K, K < N → FR_at K) → ¬ AllFail N v)
    (N : ℕ) (IH : ∀ K, K < N → FR_at K) : FR_at N := by
  intro hN v hlen hnd hpos hp hkids hfail
  have hE : ∀ M, M ≤ N - 1 → EN M := E_upto_loc (N - 1) (fun K hK => IH K (by omega))
  have hLG : LG (N - 1) := by
    by_cases h3 : N - 1 = 3
    · rw [h3]
      exact lg_three
    · exact lg_of_ring' (N - 1) (by omega) (IH (N - 1) (by omega)) (hE (N - 1 - 1) (by omega))
  have hFR : FRk v := by
    by_contra hnf
    exact dr_main N hN (fun M hM => hE M (by omega)) hLG v hlen hnd hpos hp
      (hFullA N v hN hlen hnd hpos hp hnf) hfail
  exact hS N v hN hlen hnd hpos hp hkids hFR (hOdd N v hN hlen hnd hpos hp hfail)
    (hSing N v hN hlen hnd hpos hp hfail) IH hfail

/-- 已证：第一环对一切 M ≤ n 成立（对 n 普通归纳，内含强归纳）。 -/
theorem ring_upto (FRk OddP SingP : List ℤ → Prop)
    (hFullA : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → ¬ FRk v → ReturnP N v)
    (hOdd : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → AllFail N v → OddP v)
    (hSing : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → AllFail N v → SingP v)
    (hS : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v →
      (∀ (a b : List ℤ) (w : ℤ), v = a ++ w :: b → ∃ s : ℝ, SafeL (N - 1) (a ++ b) s) →
      FRk v → OddP v → SingP v → (∀ K, K < N → FR_at K) → ¬ AllFail N v) :
    ∀ n M : ℕ, M ≤ n → FR_at M
  | 0, M, hM => fun h4 => absurd h4 (by omega)
  | n + 1, M, hM => by
      rcases Nat.lt_or_eq_of_le hM with h | h
      · exact ring_upto FRk OddP SingP hFullA hOdd hSing hS n M (by omega)
      · rw [h]
        exact ring_step FRk OddP SingP hFullA hOdd hSing hS (n + 1)
          (fun K hK => ring_upto FRk OddP SingP hFullA hOdd hSing hS n K (by omega))

/-- 已证（条件版第一环）：四个显式前提 ⇒ FirstRing。 -/
theorem firstRing_of_R48 (FRk OddP SingP : List ℤ → Prop)
    (hFullA : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → ¬ FRk v → ReturnP N v)
    (hOdd : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → AllFail N v → OddP v)
    (hSing : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → AllFail N v → SingP v)
    (hS : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v →
      (∀ (a b : List ℤ) (w : ℤ), v = a ++ w :: b → ∃ s : ℝ, SafeL (N - 1) (a ++ b) s) →
      FRk v → OddP v → SingP v → (∀ K, K < N → FR_at K) → ¬ AllFail N v) : FirstRing :=
  firstRing_of_FR_at (fun N => ring_upto FRk OddP SingP hFullA hOdd hSing hS N N (le_refl N))

/-- 已证（R48 条件总定理）：hFullA、hOdd、hSing、hS（R48-S）与 hC（Extract_N 完备）⇒ 每个合法输入都有 D3 整数证书。 -/
theorem tfn_of_R48 (Fs : List Rule) (FRk OddP SingP : List ℤ → Prop)
    (hFullA : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → ¬ FRk v → ReturnP N v)
    (hOdd : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → AllFail N v → OddP v)
    (hSing : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v → AllFail N v → SingP v)
    (hS : ∀ (N : ℕ) (v : List ℤ), 4 ≤ N → v.length = N - 1 → v.Nodup → (∀ x ∈ v, 0 < x) →
      PrimL v →
      (∀ (a b : List ℤ) (w : ℤ), v = a ++ w :: b → ∃ s : ℝ, SafeL (N - 1) (a ++ b) s) →
      FRk v → OddP v → SingP v → (∀ K, K < N → FR_at K) → ¬ AllFail N v)
    (hC : ∀ I : Input, ExistsSafe I → firstValid Fs I ≠ none) :
    ∀ I : Input, ∃ a D : ℤ, Accept I a D :=
  tfn_of_firstRing_hC Fs (firstRing_of_R48 FRk OddP SingP hFullA hOdd hSing hS) hC

end TFN

/-
A00 proposed appendix only. Append after unchanged v19a. Not compiled here.
The geometry for h4, hFullA, hCore, hClose and the extractor hC are explicit inputs.
-/
namespace TFN

theorem r48_nr_of_fail (N : ℕ) (hN : 5 ≤ N) (v : List ℤ)
    (hlen : v.length = N - 1) (hnd : v.Nodup) (hpos : ∀ x ∈ v, 0 < x)
    (hp : PrimL v) (ih : ∀ K, K < N → FR_at K) (hf : AllFail N v) :
    ¬ ReturnP N v := by
  have he : ∀ M, M ≤ N - 1 → EN M :=
    E_upto_loc (N - 1) (fun K hK => ih K (by omega))
  have hg : LG (N - 1) :=
    lg_of_ring' (N - 1) (by omega) (ih (N - 1) (by omega)) (he (N - 1 - 1) (by omega))
  intro hr
  exact dr_main N (by omega) (fun M hM => he M (by omega)) hg v hlen hnd hpos hp hr hf

theorem r48_all_at_of_step (step : ∀ n : ℕ, (∀ m, m < n → FR_at m) → FR_at n) :
    ∀ n m : ℕ, m ≤ n → FR_at m
  | 0, m, hm => fun h4 => absurd h4 (by omega)
  | n + 1, m, hm => by
      rcases Nat.lt_or_eq_of_le hm with h | h
      · exact r48_all_at_of_step step n m (by omega)
      · rw [h]
        exact step (n + 1) (fun k hk => r48_all_at_of_step step n k (by omega))

theorem tfn_of_R48_core_draft (Fs : List Rule) (Full Core : List ℤ → Prop)
    (h4 : FR_at 4)
    (hFullA : ∀ (N : ℕ) (v : List ℤ), 5 ≤ N → v.length = N - 1 → v.Nodup →
      (∀ x ∈ v, 0 < x) → PrimL v → ¬ Full v → ReturnP N v)
    (hCore : ∀ (N : ℕ) (v : List ℤ), 5 ≤ N → v.length = N - 1 → v.Nodup →
      (∀ x ∈ v, 0 < x) → PrimL v → AllFail N v → Core v)
    (hClose : ∀ (N : ℕ) (v : List ℤ), 5 ≤ N → v.length = N - 1 → v.Nodup →
      (∀ x ∈ v, 0 < x) → PrimL v →
      (∀ (a b : List ℤ) (w : ℤ), v = a ++ w :: b → ∃ s : ℝ, SafeL (N - 1) (a ++ b) s) →
      (∀ K, K < N → FR_at K) → ¬ ReturnP N v → Full v → Core v → ¬ AllFail N v)
    (hC : ∀ I : Input, ExistsSafe I → firstValid Fs I ≠ none) :
    ∀ I : Input, ∃ a D : ℤ, Accept I a D := by
  have step : ∀ N : ℕ, (∀ K, K < N → FR_at K) → FR_at N := by
    intro N ih hN v hlen hnd hpos hp hkids hf
    by_cases h : N = 4
    · subst N
      exact h4 hN v hlen hnd hpos hp hkids hf
    have h5 : 5 ≤ N := by omega
    have hnr := r48_nr_of_fail N h5 v hlen hnd hpos hp ih hf
    have hfull : Full v := by
      by_contra hn
      exact hnr (hFullA N v h5 hlen hnd hpos hp hn)
    exact hClose N v h5 hlen hnd hpos hp hkids ih hnr hfull
      (hCore N v h5 hlen hnd hpos hp hf) hf
  exact tfn_of_firstRing_hC Fs
    (firstRing_of_FR_at (fun N => r48_all_at_of_step step N N (le_refl N))) hC

#print axioms TFN.tfn_of_R48
#print axioms TFN.tfn_of_R48_core_draft
end TFN
