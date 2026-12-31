/-
PT-019 · T5-R6 · A02 Opus · R6_PFacts.lean
原始 P（Box.lean，冻结，未改）的句法事实，全部由 decide 在整张指令表上核对：
  · r13（DFS 当前维度）只在 pc 47、1241、1264、1335、1342 被写；
  · r15（新节点标记）只在 pc 106、119、1337 被写；
  · r55 只在 pc 0 被写（全程为 0 的常数寄存器）；
  · 所有常数 |k| ≤ 5。
这些是 (1)(2) 在机器层的骨架：维度寄存器的改动点是封闭的五处。
2026-12-23 (+08) · 未编译，请 A03 编译。无 sorry、无 axiom、无 native_decide。
-/
import Box
import R6_Run

namespace PT019Spec.R6PFacts
open PT019Spec.T5R3Box PT019Spec.R6Run
set_option maxRecDepth 65536
set_option maxHeartbeats 12000000

/-- 指令 i 是否写寄存器 r。 -/
def writesReg : Instr → Nat → Bool
  | .const d _, r => d == r
  | .add d _ _, r => d == r
  | .sub d _ _, r => d == r
  | .mul d _ _, r => d == r
  | .load d _, r => d == r
  | .divmod q m _ _, r => q == r || m == r
  | _, _ => false

/-- 带下标的逐条检查。 -/
def allIdx (f : Nat → Instr → Bool) : Nat → List Instr → Bool
  | _, [] => true
  | n, i :: t => f n i && allIdx f (n + 1) t

theorem allIdx_spec (f : Nat → Instr → Bool) : ∀ (l : List Instr) (n : Nat),
    allIdx f n l = true → ∀ pc i, l.get? pc = some i → f (n + pc) i = true := by
  intro l
  induction l with
  | nil => intro n _ pc i h; cases pc <;> cases h
  | cons a t ih =>
    intro n h pc i hi
    simp only [allIdx, Bool.and_eq_true] at h
    cases pc with
    | zero =>
      have hi' : some a = some i := hi
      cases Option.some.inj hi'
      rw [Nat.add_zero]
      exact h.1
    | succ pc =>
      have hi' : t.get? pc = some i := hi
      have := ih (n + 1) h.2 pc i hi'
      rw [show n + (pc + 1) = n + 1 + pc by omega]
      exact this

def ok13 (pc : Nat) (i : Instr) : Bool :=
  !writesReg i 13 || pc == 47 || pc == 1241 || pc == 1264 || pc == 1335 || pc == 1342
def ok15 (pc : Nat) (i : Instr) : Bool :=
  !writesReg i 15 || pc == 106 || pc == 119 || pc == 1337
def ok55 (pc : Nat) (i : Instr) : Bool :=
  !writesReg i 55 || pc == 0
def okConst (_ : Nat) : Instr → Bool
  | .const _ k => decide (k.natAbs ≤ 5)
  | _ => true

theorem r13_sites : allIdx ok13 0 P = true := by decide
theorem r15_sites : allIdx ok15 0 P = true := by decide
theorem r55_sites : allIdx ok55 0 P = true := by decide
theorem const_sites : allIdx okConst 0 P = true := by decide

/-- (1) 的机器层骨架：凡写 r13 的指令只在五个位置。 -/
theorem r13_only {pc : Nat} {i : Instr} (h : P.get? pc = some i) (hw : writesReg i 13 = true) :
    pc = 47 ∨ pc = 1241 ∨ pc = 1264 ∨ pc = 1335 ∨ pc = 1342 := by
  have := allIdx_spec ok13 P 0 r13_sites pc i h
  simp only [ok13, Nat.zero_add, hw, Bool.not_true, Bool.false_or, Bool.or_eq_true,
    beq_iff_eq] at this
  omega

theorem r55_only {pc : Nat} {i : Instr} (h : P.get? pc = some i) (hw : writesReg i 55 = true) :
    pc = 0 := by
  have := allIdx_spec ok55 P 0 r55_sites pc i h
  simp only [ok55, Nat.zero_add, hw, Bool.not_true, Bool.false_or, beq_iff_eq] at this
  exact this

/-- 程序常数的位长 ≤ 6，供 cost_le_of_bits 的 const 分支使用。 -/
theorem const_bits_le (pc d : Nat) (k : Int) (h : P.get? pc = some (.const d k)) : ibits k ≤ 6 := by
  have := allIdx_spec okConst P 0 const_sites pc _ h
  simp only [okConst, decide_eq_true_eq] at this
  exact ibits_le_of_small k this

/-- 五个改维度的位置上的确切指令（pop：+1；descend：−1；越过根：置 −1）。 -/
theorem dim_sites :
    P.get? 1239 = some (.const 57 1) ∧ P.get? 1240 = some (.add 56 13 57) ∧
    P.get? 1241 = some (.add 13 56 55) ∧
    P.get? 1262 = some (.const 57 1) ∧ P.get? 1263 = some (.add 56 13 57) ∧
    P.get? 1264 = some (.add 13 56 55) ∧
    P.get? 1333 = some (.const 57 1) ∧ P.get? 1334 = some (.sub 56 13 57) ∧
    P.get? 1335 = some (.add 13 56 55) ∧
    P.get? 1270 = some (.store 57 56) := by decide

#print axioms r13_only
#print axioms r55_only
#print axioms const_bits_le
#print axioms dim_sites

end PT019Spec.R6PFacts
