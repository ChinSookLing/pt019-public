/-
PT-019 · TF-N 工程骨架 E1（预算 · 终止 · 输出）
A03 Hesper · 2026-12-28 (+08) · 只依赖 Lean 4 核心 + 冻结规格 TFN_Spec_v02（不改其任何字）
目的：给出一个显式、可计算、必停机、输出自验收的取时器 F_N。
  · 候选：每行 v（m = |v|）的边界点 t = (kN ± 1)/(N m)，0 ≤ k ≤ m；
  · 取时器：按固定顺序扫候选，返回第一个通过 Accept 的 (a, D)；
  · 终止：候选表有限（长度 ≤ Σ 2(|v|+1)），扫描是结构递归，必停；
  · 输出：返回值一定通过 Accept（soundness，本档已证）；
  · 完备性：若 Accept 有解，则某边界点也通过（端点引理 EndpointLemma）。
    端点引理已在本档证明（endpoint）；WHY（TFN_Exists）仍是唯一具名前提，不用 sorry，不用公理。
预算现状：候选数随 |v| 线性、对位长 L 为指数，因此只到层 2（显式 + 停机 + 自验收），
  未达 D12a；D12a 仍 OPEN。
-/
import TFN_Spec_v02

namespace PT019Spec
namespace Engine

/-- 单行检验（布尔）。 -/
def rowOK (N a D : Nat) (x : Int) : Bool :=
  let r : Int := ((a : Int) * x) % (D : Int)
  decide ((D : Int) ≤ (N : Int) * min r ((D : Int) - r))

/-- 整表检验（布尔）。 -/
def acceptB (N : Nat) (v : List Int) (a D : Nat) : Bool :=
  decide (0 < a) && decide (a < D) && v.all (rowOK N a D)

theorem acceptB_sound (I : Input) (a D : Nat) (h : acceptB I.N I.v a D = true) :
    Accept I a D := by
  simp only [acceptB, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true] at h
  obtain ⟨⟨h1, h2⟩, h3⟩ := h
  refine ⟨h1, h2, ?_⟩
  intro x hx
  have := h3 x hx
  simp only [rowOK, decide_eq_true_eq] at this
  exact this

/-- 一行 v 的边界候选：(kN+1, Nm) 与 (kN−1, Nm)，k = 0..m，只留 0 < a < D。 -/
def rowCands (N : Nat) (x : Int) : List (Nat × Nat) :=
  let m := x.natAbs
  let D := N * m
  ((List.range (m + 1)).flatMap fun k => [(k * N + 1, D), (k * N - 1, D)]).filter
    fun p => decide (0 < p.1) && decide (p.1 < p.2)

/-- 全部候选（按行顺序拼接）。 -/
def cands (N : Nat) (v : List Int) : List (Nat × Nat) :=
  v.flatMap (rowCands N)

/-- 取时器 F_N：返回第一个通过验收的候选。结构递归于有限列表，必停机。 -/
def firstOK (N : Nat) (v : List Int) : List (Nat × Nat) → Option (Nat × Nat)
  | [] => none
  | p :: ps => if acceptB N v p.1 p.2 then some p else firstOK N v ps

def F (I : Input) : Option (Nat × Nat) := firstOK I.N I.v (cands I.N I.v)

/-- 输出自验收（soundness）：F 一旦给出 (a, D)，就通过 Accept。 -/
theorem firstOK_sound (I : Input) :
    ∀ (l : List (Nat × Nat)) (a D : Nat), firstOK I.N I.v l = some (a, D) → Accept I a D
  | [], _, _, h => by simp [firstOK] at h
  | p :: ps, a, D, h => by
    unfold firstOK at h
    split at h
    · rename_i hp
      simp only [Option.some.injEq] at h
      subst h
      exact acceptB_sound I _ _ hp
    · exact firstOK_sound I ps a D h

theorem F_sound (I : Input) (a D : Nat) (h : F I = some (a, D)) : Accept I a D :=
  firstOK_sound I _ a D h

/-- 完备性的拆分：若候选中有一个通过，F 必给出结果。 -/
theorem firstOK_complete (I : Input) :
    ∀ (l : List (Nat × Nat)) (p : Nat × Nat), p ∈ l → acceptB I.N I.v p.1 p.2 = true →
      ∃ q, firstOK I.N I.v l = some q
  | [], _, hp, _ => by simp at hp
  | r :: rs, p, hp, hacc => by
    unfold firstOK
    split
    · exact ⟨r, rfl⟩
    · rename_i hr
      cases List.mem_cons.mp hp with
      | inl e => subst e; exact absurd hacc hr
      | inr hin => exact firstOK_complete I rs p hin hacc


/-! ## 端点引理的证明（A03 Hesper 2026-12-28）
把解 a/D 往左滑到各行最近左边界 (q·N+1)/(N|x|) 中最大的那一个：每行在 [左边界, a/D] 内不跨边界。 -/
macro "nrm" : tactic => `(tactic| simp only [Int.mul_add, Int.add_mul, Int.mul_sub, Int.sub_mul, Int.mul_one, Int.one_mul, Int.neg_mul, Int.mul_neg, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at *)

def SafeQ (N a D x q : Int) : Prop := (q*N+1)*D ≤ N*(a*x) ∧ N*(a*x) ≤ ((q+1)*N-1)*D

theorem fwd (N a D x : Int) (hN : 0 < N) (hD : 0 < D)
    (h : D ≤ N * min ((a*x) % D) (D - (a*x) % D)) : SafeQ N a D x ((a*x)/D) := by
  unfold SafeQ
  have h1 := Int.emod_add_ediv (a*x) D
  have hmin1 : N * min ((a*x) % D) (D - (a*x) % D) ≤ N*((a*x) % D) :=
    Int.mul_le_mul_of_nonneg_left (Int.min_le_left _ _) (Int.le_of_lt hN)
  have hmin2 : N * min ((a*x) % D) (D - (a*x) % D) ≤ N*(D - (a*x) % D) :=
    Int.mul_le_mul_of_nonneg_left (Int.min_le_right _ _) (Int.le_of_lt hN)
  generalize N * min ((a*x) % D) (D - (a*x) % D) = Mn at *
  generalize (a*x) % D = r at *
  generalize (a*x) / D = q at *
  generalize a*x = P at *
  subst h1
  nrm
  omega

theorem bwd (N a D x q : Int) (hN : 0 < N) (hD : 0 < D) (h : SafeQ N a D x q) :
    D ≤ N * min ((a*x) % D) (D - (a*x) % D) := by
  unfold SafeQ at h
  have h1 := Int.emod_add_ediv (a*x) D
  have h2 := Int.emod_nonneg (a*x) (Int.ne_of_gt hD)
  have h3 := Int.emod_lt_of_pos (a*x) hD
  generalize (a*x) % D = r at *
  generalize (a*x) / D = q0 at *
  generalize a*x = P at *
  subst h1
  have hND : 0 < N*D := Int.mul_pos hN hD
  have hr1 : N*r < N*D := Int.mul_lt_mul_of_pos_left h3 hN
  have hr0 : 0 ≤ N*r := Int.mul_nonneg (Int.le_of_lt hN) h2
  -- q = q0
  have e1 : N*D*q < N*D*(q0+1) := by nrm; omega
  have e2 : N*D*q0 < N*D*(q+1) := by nrm; omega
  have l1 := Int.lt_of_mul_lt_mul_left e1 (Int.le_of_lt hND)
  have l2 := Int.lt_of_mul_lt_mul_left e2 (Int.le_of_lt hND)
  have hq : q = q0 := by omega
  subst hq
  rcases Int.le_total r (D - r) with hc | hc
  · rw [Int.min_eq_left hc]; nrm; omega
  · rw [Int.min_eq_right hc]; nrm; omega

theorem neg (N a D x q : Int) (h : SafeQ N a D x q) : SafeQ N a D (-x) (-q-1) := by
  unfold SafeQ at *; nrm; omega

def rc (N a D x : Int) : Prop := D ≤ N * min ((a*x) % D) (D - (a*x) % D)

theorem rc_neg (N a D x : Int) (hN : 0 < N) (hD : 0 < D) (h : rc N a D x) : rc N a D (-x) :=
  bwd _ _ _ _ _ hN hD (neg _ _ _ _ _ (fwd _ _ _ _ hN hD h))

theorem rc_abs (N a D x : Int) (hN : 0 < N) (hD : 0 < D) : rc N a D x ↔ rc N a D (x.natAbs : Int) := by
  obtain ⟨n, rfl | rfl⟩ := Int.eq_nat_or_neg x
  · simp
  · rw [Int.natAbs_neg, Int.natAbs_ofNat]; constructor
    · intro h; have := rc_neg N a D _ hN hD h; rwa [Int.neg_neg] at this
    · intro h; exact rc_neg N a D _ hN hD h

theorem exists_max {α : Type} (le : α → α → Prop) (tot : ∀ a b, le a b ∨ le b a)
    (tr : ∀ a b c, le a b → le b c → le a c) :
    ∀ (l : List α), l ≠ [] → ∃ m ∈ l, ∀ y ∈ l, le y m
  | [], h => absurd rfl h
  | [a], _ => ⟨a, by simp, by intro y hy; simp at hy; subst hy; rcases tot y y with h | h <;> exact h⟩
  | a :: b :: t, _ => by
    obtain ⟨m, hm, hmax⟩ := exists_max le tot tr (b :: t) (by simp)
    rcases tot a m with h | h
    · exact ⟨m, List.mem_cons_of_mem _ hm, by
        intro y hy; rcases List.mem_cons.mp hy with e | e
        · subst e; exact h
        · exact hmax y e⟩
    · exact ⟨a, List.mem_cons_self _ _, by
        intro y hy; rcases List.mem_cons.mp hy with e | e
        · subst e; rcases tot y y with h' | h' <;> exact h'
        · exact tr _ _ _ (hmax y e) h⟩

theorem slide (N a D : Int) (hN : 0 < N) (hD : 0 < D) (ha : 0 < a) (haD : a < D)
    (ms : List Int) (hpos : ∀ m ∈ ms, 0 < m) (hne : ms ≠ [])
    (hsafe : ∀ m ∈ ms, rc N a D m) :
    ∃ m0 ∈ ms, 0 < ((a*m0)/D)*N+1 ∧ ((a*m0)/D)*N+1 < N*m0 ∧
      ∀ m ∈ ms, rc N (((a*m0)/D)*N+1) (N*m0) m := by
  let c : Int → Int := fun m => ((a*m)/D)*N+1
  let E : Int → Int := fun m => N*(max m 1)
  have hE : ∀ m, 0 < E m := fun m => Int.mul_pos hN (by omega)
  have hEm : ∀ m, 0 < m → E m = N*m := fun m hm => by simp only [E]; rw [Int.max_eq_left (by omega)]
  let le : Int → Int → Prop := fun m1 m2 => c m1 * E m2 ≤ c m2 * E m1
  have tot : ∀ x y, le x y ∨ le y x := fun x y => Int.le_total _ _
  have tr : ∀ x y z, le x y → le y z → le x z := by
    intro x y z h1 h2
    have i1 := Int.mul_le_mul_of_nonneg_right h1 (Int.le_of_lt (hE z))
    have i2 := Int.mul_le_mul_of_nonneg_right h2 (Int.le_of_lt (hE x))
    have i3 : c x * E z * E y ≤ c z * E x * E y := by
      have e1 : c x * E y * E z = c x * E z * E y := by ac_rfl
      have e2 : c y * E x * E z = c y * E z * E x := by ac_rfl
      have e3 : c z * E y * E x = c z * E x * E y := by ac_rfl
      rw [e1, e2] at i1; rw [e3] at i2; exact Int.le_trans i1 i2
    exact Int.le_of_mul_le_mul_right i3 (hE y)
  obtain ⟨m0, hm0, hmax⟩ := exists_max le tot tr ms hne
  have hp0 := hpos m0 hm0
  have S : ∀ m ∈ ms, SafeQ N a D m ((a*m)/D) := fun m hm => fwd N a D m hN hD (hsafe m hm)
  have S0 := S m0 hm0
  unfold SafeQ at S0
  have hq0 : 0 ≤ (a*m0)/D := Int.ediv_nonneg (Int.le_of_lt (Int.mul_pos ha hp0)) (Int.le_of_lt hD)
  have hc0 : 0 < c m0 := by
    have := Int.mul_nonneg hq0 (Int.le_of_lt hN); simp only [c]; omega
  -- A : c0 * D ≤ a * E0
  have A : c m0 * D ≤ a * (N*m0) := by
    have := S0.1; simp only [c]; nrm; omega
  have hcE : c m0 < N*m0 := by
    have h1 : a * (N*m0) < D * (N*m0) := Int.mul_lt_mul_of_pos_right haD (Int.mul_pos hN hp0)
    have h2 : c m0 * D < (N*m0) * D := by
      have : D * (N*m0) = (N*m0) * D := Int.mul_comm _ _
      omega
    exact Int.lt_of_mul_lt_mul_right h2 (Int.le_of_lt hD)
  refine ⟨m0, hm0, hc0, hcE, ?_⟩
  intro m hm
  have hp := hpos m hm
  have Sm := S m hm
  unfold SafeQ at Sm
  have hle := hmax m hm
  simp only [le] at hle
  rw [hEm m0 hp0, hEm m hp] at hle
  refine bwd N (c m0) (N*m0) m ((a*m)/D) hN (Int.mul_pos hN hp0) ⟨?_, ?_⟩
  · -- lower: (q N + 1) * E0 ≤ N * (c0 * m)
    have : c m * (N*m0) ≤ c m0 * (N*m) := hle
    simp only [c] at this ⊢
    nrm; omega
  · -- upper
    have U := Sm.2
    have i1 := Int.mul_le_mul_of_nonneg_right A (Int.le_of_lt (Int.mul_pos hN hp))
    have i2 := Int.mul_le_mul_of_nonneg_right U (Int.le_of_lt (Int.mul_pos hN hp0))
    have key : (N * (c m0 * m)) * D ≤ ((((a*m)/D)+1)*N-1) * (N*m0) * D := by
      have e1 : c m0 * D * (N*m) = (N * (c m0 * m)) * D := by ac_rfl
      have e2 : a * (N*m0) * (N*m) = N * (a*m) * (N*m0) := by ac_rfl
      have e3 : ((((a*m)/D)+1)*N-1) * D * (N*m0) = ((((a*m)/D)+1)*N-1) * (N*m0) * D := by ac_rfl
      rw [e1, e2] at i1; rw [e3] at i2; exact Int.le_trans i1 i2
    exact Int.le_of_mul_le_mul_right key hD

/-- 端点引理（具名前提，未证）：只要有任一 Accept 解，某个边界候选也通过。
    数学理由（纸面，待 Lean）：安全集是有限个闭弧的交，t=0 不安全，故非空时每个连通分量
    是真闭弧，其端点处某行恰取等 ‖v t‖ = 1/N，即 t = (kN ± 1)/(N|v|)。 -/
def EndpointLemma : Prop :=
  ∀ I : Input, (∃ a D : Nat, Accept I a D) →
    ∃ p ∈ cands I.N I.v, acceptB I.N I.v p.1 p.2 = true

/-- 条件式结论：WHY（TFN_Exists）＋ 端点引理 ⟹ F 对每个输入都给出通过验收的 (a, D)。 -/
theorem F_total (hWHY : TFN_Exists) (hEnd : EndpointLemma) (I : Input) :
    ∃ a D : Nat, F I = some (a, D) ∧ Accept I a D := by
  obtain ⟨p, hp, hacc⟩ := hEnd I (hWHY I)
  obtain ⟨⟨a, D⟩, hq⟩ := firstOK_complete I _ p hp hacc
  exact ⟨a, D, hq, F_sound I a D hq⟩


theorem endpoint : EndpointLemma := by
  intro I ⟨a, D, hA⟩
  obtain ⟨ha, haD, hrows⟩ := hA
  have hN : (0:Int) < (I.N:Int) := by have := I.hN; omega
  have hD : (0:Int) < (D:Int) := by omega
  let ms := I.v.map (fun x => (x.natAbs : Int))
  have hpos : ∀ m ∈ ms, 0 < m := by
    intro m hm; simp only [ms, List.mem_map] at hm
    obtain ⟨x, hx, rfl⟩ := hm
    have := I.hnz x hx; omega
  have hne : ms ≠ [] := by
    intro h; simp only [ms, List.map_eq_nil_iff] at h
    have := I.hlen; have := I.hN; rw [h] at *; simp at *; omega
  have hsafe : ∀ m ∈ ms, rc I.N a D m := by
    intro m hm; simp only [ms, List.mem_map] at hm
    obtain ⟨x, hx, rfl⟩ := hm
    exact (rc_abs _ _ _ x hN hD).mp (hrows x hx)
  obtain ⟨m0, hm0, hc0, hcE, hall⟩ := slide I.N a D hN hD (by omega) (by omega) ms hpos hne hsafe
  simp only [ms, List.mem_map] at hm0
  obtain ⟨x0, hx0, rfl⟩ := hm0
  have hq0 : 0 ≤ ((a:Int) * (x0.natAbs:Int)) / (D:Int) :=
    Int.ediv_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
  let k : Nat := (((a:Int) * (x0.natAbs:Int)) / (D:Int)).toNat
  have hk : (k:Int) = ((a:Int) * (x0.natAbs:Int)) / (D:Int) := Int.toNat_of_nonneg hq0
  refine ⟨(k * I.N + 1, I.N * x0.natAbs), ?_, ?_⟩
  · simp only [cands, List.mem_flatMap]
    refine ⟨x0, hx0, ?_⟩
    simp only [rowCands, List.mem_filter, List.mem_flatMap, List.mem_range, List.mem_cons,
      Bool.and_eq_true, decide_eq_true_eq]
    refine ⟨⟨k, ?_, Or.inl rfl⟩, by omega, ?_⟩
    · have : (k:Int) * I.N + 1 < I.N * x0.natAbs := by rw [hk]; exact_mod_cast hcE
      have h2 : k * I.N < I.N * x0.natAbs := by exact_mod_cast (by omega : (k:Int) * I.N < I.N * x0.natAbs)
      have h3 : k < x0.natAbs := by
        rcases Nat.lt_or_ge k x0.natAbs with h | h
        · exact h
        · exact absurd (Nat.mul_le_mul_left I.N h) (by rw [Nat.mul_comm k I.N] at h2; omega)
      omega
    · have : (k:Int) * I.N + 1 < I.N * x0.natAbs := by rw [hk]; exact_mod_cast hcE
      exact_mod_cast this
  · simp only [acceptB, Bool.and_eq_true, decide_eq_true_eq, List.all_eq_true]
    have hcE' : (k:Int) * I.N + 1 < I.N * x0.natAbs := by rw [hk]; exact_mod_cast hcE
    refine ⟨⟨by omega, by exact_mod_cast hcE'⟩, ?_⟩
    intro x hx
    have hr := hall (x.natAbs : Int) (List.mem_map_of_mem _ hx)
    rw [← hk] at hr
    have hE0 : (0:Int) < (I.N:Int) * (x0.natAbs:Int) := by
      have := I.hnz x0 hx0; exact Int.mul_pos hN (by omega)
    have := (rc_abs I.N ((k:Int) * I.N + 1) ((I.N:Int) * x0.natAbs) x hN hE0).mpr hr
    simp only [rowOK, decide_eq_true_eq]
    unfold rc at this
    push_cast
    exact this

/-- 无条件版：WHY（TFN_Exists）⟹ F 对每个输入都给出通过验收的 (a, D)。端点引理已证。 -/
theorem F_total_of_WHY (hWHY : TFN_Exists) (I : Input) :
    ∃ a D : Nat, F I = some (a, D) ∧ Accept I a D :=
  F_total hWHY endpoint I

theorem len_fm (f : Nat → List (Nat × Nat)) (hf : ∀ k, (f k).length = 2) :
    ∀ l : List Nat, (l.flatMap f).length = 2 * l.length
  | [] => rfl
  | h :: t => by
    simp only [List.flatMap_cons, List.length_append, hf, len_fm f hf t, List.length_cons]
    omega

/-- 预算（层 2）：候选个数上界，按行线性于 |v|。 -/
theorem rowCands_length (N : Nat) (x : Int) : (rowCands N x).length ≤ 2 * (x.natAbs + 1) := by
  unfold rowCands
  refine Nat.le_trans (List.length_filter_le _ _) ?_
  rw [len_fm _ (fun _ => rfl), List.length_range]
  exact Nat.le_refl _

/-! 样例：Kimi 八人表、Astra 八人残余表，F 由内核求值给出解。 -/
def kimi : Input := ⟨8, [1,11,13,45,48,56,72], by decide, by decide, by decide⟩
def neon8 : Input := ⟨8, [11,26,60,126,160,253,307], by decide, by decide, by decide⟩

/-- info: some (15, 88) -/
#guard_msgs in #eval F kimi
#eval F neon8

#print axioms F_sound
#print axioms F_total
#print axioms rowCands_length
#print axioms endpoint
#print axioms F_total_of_WHY

end Engine
end PT019Spec
