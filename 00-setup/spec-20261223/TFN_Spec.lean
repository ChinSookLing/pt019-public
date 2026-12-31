/-
PT-019 · TF-N 终端题目档（Terminal Specification）· v0.1 草稿
A03 Hesper · 2026-12-23 (+08) · 只依赖 Lean 4 核心，不引 Mathlib
用途：冻结"TF-N 证完"在形式上指的是哪一句话。之后只审这几行的含义，不再争论"有没有漏情况"。
-/
namespace PT019Spec

/-- 合法输入：人数 N ≥ 2（含参考者），N−1 个非零整数相对速度；允许负号与重复。 -/
structure Input where
  N : Nat
  v : List Int
  hN : 2 ≤ N
  hlen : v.length = N - 1
  hnz : ∀ x ∈ v, x ≠ 0

/-- 整数验收（D3）：0 < a < D，且每个速度 x 的余数 r = a·x mod D 满足 N·min(r, D−r) ≥ D。取等合法。 -/
def Accept (I : Input) (a D : Nat) : Prop :=
  0 < a ∧ a < D ∧
  ∀ x ∈ I.v,
    let r : Int := ((a : Int) * x) % (D : Int)
    (D : Int) ≤ (I.N : Int) * min r ((D : Int) - r)

/-- 层 1（存在性）：每一个合法输入都有一个安全时间 a/D。 -/
def TFN_Exists : Prop :=
  ∀ I : Input, ∃ a D : Nat, Accept I a D

/-- 层 2（终端公式）：一个具体可计算的取时器 F，对每一个合法输入都通过验收。
    F 是 Lean 定义（全函数，终止由 Lean 检查），量词 ∀ I 覆盖全部输入。 -/
def TFN_Formula (F : Input → Nat × Nat) : Prop :=
  ∀ I : Input, Accept I (F I).1 (F I).2

/-- 速度位长 L = ⌈log₂(1 + max|v_i|)⌉（以 Nat.log2 近似，正式版可替换）。 -/
def bitLen (I : Input) : Nat :=
  Nat.log2 (1 + I.v.foldl (fun m x => max m x.natAbs) 0) + 1

/-- 层 3（成本，D12）：带燃料的取时器 G I fuel（每消耗一步燃料做一次有界整数运算）。
    要求：燃料取 B(N, L) 时一定给出答案，且答案通过验收。B 由构造方给出并写明多项式形状。 -/
def TFN_Cost (G : Input → Nat → Option (Nat × Nat)) (B : Nat → Nat → Nat) : Prop :=
  ∀ I : Input, ∃ a D : Nat, G I (B I.N (bitLen I)) = some (a, D) ∧ Accept I a D

/-- 层 3 推出层 1（显然方向，作为本档自检）。 -/
theorem exists_of_cost (G : Input → Nat → Option (Nat × Nat)) (B : Nat → Nat → Nat)
    (h : TFN_Cost G B) : TFN_Exists := by
  intro I
  obtain ⟨a, D, _, hA⟩ := h I
  exact ⟨a, D, hA⟩

/-- 层 2 推出层 1。 -/
theorem exists_of_formula (F : Input → Nat × Nat) (h : TFN_Formula F) : TFN_Exists :=
  fun I => ⟨(F I).1, (F I).2, h I⟩

/-- 健全性样例：N = 2、v = [3]，a/D = 1/6 通过验收（检查定义没写反）。 -/
example : Accept ⟨2, [3], by decide, by decide, by intro x hx; simp at hx; omega⟩ 1 6 := by
  refine ⟨by decide, by decide, ?_⟩
  intro x hx
  simp at hx
  subst hx
  decide

end PT019Spec
