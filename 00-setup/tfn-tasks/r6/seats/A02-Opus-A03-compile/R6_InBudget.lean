/-
PT-019 · T5-R6 · A02 Opus · R6_InBudget.lean
InBudget（T2）的总装：把“§6.1 位长界”与“步数界”接到冻结解释器 run，推出 Handoff.InBudget。
2026-12-23 (+08) · 未编译，请 A03 编译。无 sorry、无 axiom。
未证的部分一律写成命名的 Prop，作为 inBudget_of 的显式前提：
  StepBound a  —— 从初态到 halt 的执行段步数 ≤ a(N)·(1+L)，且两个输出非负；
  BitBound b   —— 沿该执行的每个可达状态，所有寄存器位长 ≤ b(N)·(1+L)；
  CoeffFit a b —— 6 ≤ b(N)，且 a(N)·(b(N)²+1)+1 ≤ f(N) = 2^(512(N+1)²)。
StepBound 的来源（另见文末 DFSRefines，待证）：外层 p 至多 N−1 轮 × 每轮 DFS 步数 < (Wp+2)^N
（R6_DFS.dfs_steps_lt，已证）× 每步机器指令数 ≤ T(N)·(1+L)。
-/
import Handoff
import R6_Run
import R6_PFacts
import R6_DFS

namespace PT019Spec.R6InBudget
open PT019Spec.A00V02 PT019Spec.T5R3Box PT019Spec.R3Handoff PT019Spec.R6Run PT019Spec.R6PFacts

/-! ## 开口（命名 Prop） -/

def StepBound (a : Nat → Nat) : Prop :=
  ∀ I : Input, ∃ t n c, Seg P (init I) t n c ∧ P.get? t.pc = some .halt ∧
    0 ≤ getD t.reg 0 ∧ 0 ≤ getD t.reg 1 ∧ n ≤ a I.N * (1 + bitLen I)

def BitBound (b : Nat → Nat) : Prop :=
  ∀ (I : Input) (s : State) (n c : Nat), Seg P (init I) s n c →
    RegBits s (b I.N * (1 + bitLen I))

def CoeffFit (a b : Nat → Nat) : Prop :=
  ∀ N, 6 ≤ b N ∧ a N * (b N * b N + 1) + 1 ≤ f N

/-! ## 算术 -/

theorem arith (a b u n K F : Nat) (hu : 1 ≤ u) (hn : n ≤ a * u)
    (hK : K ≤ (b * u) * (b * u) + 1) (hF : a * (b * b + 1) + 1 ≤ F) :
    n * K + 1 ≤ F * u ^ 3 := by
  have hu2 : 1 * 1 ≤ u * u := Nat.mul_le_mul hu hu
  have e1 : (b * u) * (b * u) = (b * b) * (u * u) := by ac_rfl
  have e2 : (b * b + 1) * (u * u) = (b * b) * (u * u) + u * u := by
    rw [Nat.add_mul, Nat.one_mul]
  have hK' : K ≤ (b * b + 1) * (u * u) := by omega
  have h1 : n * K ≤ (a * u) * ((b * b + 1) * (u * u)) := Nat.mul_le_mul hn hK'
  have e3 : (a * u) * ((b * b + 1) * (u * u)) = (a * (b * b + 1)) * (u * u * u) := by ac_rfl
  have e4 : u ^ 3 = u * u * u := by
    show u ^ (0 + 1 + 1 + 1) = u * u * u
    rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
  have hu3 : 1 * 1 * 1 ≤ u * u * u := Nat.mul_le_mul hu2 hu
  have h3 : (a * (b * b + 1) + 1) * (u * u * u) ≤ F * (u * u * u) :=
    Nat.mul_le_mul hF (Nat.le_refl _)
  have e5 : (a * (b * b + 1) + 1) * (u * u * u) = a * (b * b + 1) * (u * u * u) + u * u * u := by
    rw [Nat.add_mul, Nat.one_mul]
  rw [e4]
  omega

/-! ## 总装 -/

/-- 位长界 + 步数界 + 系数落在冻结预算内 ⇒ InBudget（同一具名 P、冻结预算 poly f k）。 -/
theorem inBudget_of (a b : Nat → Nat) (hS : StepBound a) (hB : BitBound b)
    (hC : CoeffFit a b) : InBudget := by
  intro I
  obtain ⟨t, n, c, hseg, hh, h0, h1, hn⟩ := hS I
  obtain ⟨hb6, hfit⟩ := hC I.N
  have hB6 : 6 ≤ b I.N * (1 + bitLen I) := by
    have := Nat.mul_le_mul hb6 (show 1 ≤ 1 + bitLen I by omega)
    omega
  have hc : c ≤ n * ((b I.N * (1 + bitLen I)) * (b I.N * (1 + bitLen I)) + 1) := by
    refine seg_cost_le (Inv := fun s => ∃ m d, Seg P (init I) s m d) ?_ ?_ hseg ⟨0, 0, Seg.refl _⟩
    · rintro s i ⟨m, d, hs⟩ hi
      refine cost_le_of_bits (by omega) (hB I s m d hs) ?_
      intro d' k' he
      subst he
      exact Nat.le_trans (const_bits_le _ _ _ hi) hB6
    · rintro s s' i ⟨m, d, hs⟩ hi hni hst
      exact ⟨m + 1, d + cost s i, seg_snoc hs hi hni hst⟩
  have hfuel : c + 1 ≤ poly f k I.N (bitLen I) := by
    have := arith (a I.N) (b I.N) (1 + bitLen I) n _ (f I.N) (by omega) hn (Nat.le_refl _) hfit
    show c + 1 ≤ f I.N * (1 + bitLen I) ^ 3
    omega
  refine ⟨(getD t.reg 0).toNat, (getD t.reg 1).toNat, ?_⟩
  show run P (init I) (poly f k I.N (bitLen I)) =
    some (((getD t.reg 0).toNat : Int), ((getD t.reg 1).toNat : Int))
  rw [Int.toNat_of_nonneg h0, Int.toNat_of_nonneg h1]
  exact run_of_seg hseg hh hfuel

#print axioms arith
#print axioms inBudget_of

/-! ## 待证：把机器执行对到抽象 DFS（(1)(2) 的机器层完整形式）

记 pc 1231 为“节点访问点”。在该点：r13 = 当前维度 d，帧头在 r8 + d·r9 + N² 处
（lo, hi, c, j 四格）。对每个可达的访问点状态 s，读出抽象栈（栈顶在前，第 d 层
room = d，left = 剩余位置数）：
-/

/-- 第 d 层帧头地址。 -/
def hdr (s : State) (d : Int) : Nat :=
  (getD s.reg 8 + d * getD s.reg 9 + getD s.reg 0 * getD s.reg 0).natAbs

/-- 第 d 层剩余位置数：区间空则 0，否则 2(hi−lo)+1−j（下截到 0）。 -/
def leftAt (s : State) (d : Int) : Nat :=
  if getD s.mem (hdr s d + 1) < getD s.mem (hdr s d) then 0
  else (2 * (getD s.mem (hdr s d + 1) - getD s.mem (hdr s d)) + 1 - getD s.mem (hdr s d + 3)).toNat

/-- 访问点上的抽象栈：从 d = r13 到 d = r1。 -/
def absFrames (s : State) : List (Nat × Nat) :=
  (List.range ((getD s.reg 1 - getD s.reg 13).toNat + 1)).map fun (i : Nat) =>
    ((getD s.reg 13 + (i : Int)).toNat, leftAt s (getD s.reg 13 + (i : Int)))

/-- 开口 (1)(2) 的机器层陈述：同一个 p（r11 不变）内，相邻两次访问之间恰好是一个抽象
    DStep（宽度上界 Wp）。证明路线：pc 1231–1337 为无环直线段加两处已知循环，
    用 getD_setD 逐条符号执行；第一份交件已给出 r13 的五个改写点与其确切指令（R6_PFacts）。 -/
def DFSRefines (Wp : Nat) : Prop :=
  ∀ (I : Input) (s s' : State) (m d n c : Nat),
    Seg P (init I) s m d → s.pc = 1231 → Seg P s s' n c → 0 < n → s'.pc = 1231 →
    getD s'.reg 11 = getD s.reg 11 →
    (∀ (u : State) (n1 c1 : Nat), Seg P s u n1 c1 → 0 < n1 → n1 < n → u.pc ≠ 1231) →
    PT019Spec.R6DFS.DStep Wp (absFrames s) (absFrames s')

end PT019Spec.R6InBudget
