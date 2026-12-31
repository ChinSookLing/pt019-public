/-
PT-019 · T5-R6 · A02 Opus · R6_DFS.lean
抽象 DFS 的势函数与步数上界（只依赖 Lean 4 核心；不 import 任何项目文件）。
2026-12-23 (+08) · 未编译（A02 环境无 Lean），请 A03 编译。无 sorry、无 axiom。

模型：栈帧 (room, left)，栈顶在表头。room = 该节点尚可固定的坐标数（维度），
left = 该节点尚未试过的位置数。三种转移：
  skip    : 同层消耗一个位置（候选落在 [lo,hi] 外）；
  descend : 消耗父节点一个位置，压入子节点，子节点 room 比父节点少 1（固定坐标后降维）；
  pop     : 位置用尽的节点出栈（回访父节点时，父节点的下一步必再消耗一个位置或出栈）。
势 Phi 每步严格下降 1 以上，故从单根出发的步数 < (Wp+2)^(D+1)。
-/
namespace PT019Spec.R6DFS

abbrev Frame := Nat × Nat

/-- room r、剩余 p 个位置的节点的势。Wp 是每个节点位置数的上界。 -/
def phi (Wp : Nat) : Nat → Nat → Nat
  | 0, p => p + 1
  | r + 1, p => p * (1 + phi Wp r Wp) + 1

def Phi (Wp : Nat) : List Frame → Nat
  | [] => 0
  | (r, p) :: t => phi Wp r p + Phi Wp t

inductive DStep (Wp : Nat) : List Frame → List Frame → Prop
  | skip {r p : Nat} {t : List Frame} : DStep Wp ((r, p + 1) :: t) ((r, p) :: t)
  | descend {r p q : Nat} {t : List Frame} :
      q ≤ Wp → DStep Wp ((r + 1, p + 1) :: t) ((r, q) :: (r + 1, p) :: t)
  | pop {r : Nat} {t : List Frame} : DStep Wp ((r, 0) :: t) t

inductive DRun (Wp : Nat) : List Frame → List Frame → Nat → Prop
  | refl (l : List Frame) : DRun Wp l l 0
  | cons {l l' l'' : List Frame} {n : Nat} :
      DStep Wp l l' → DRun Wp l' l'' n → DRun Wp l l'' (n + 1)

theorem phi_mono (Wp r q : Nat) (h : q ≤ Wp) : phi Wp r q ≤ phi Wp r Wp := by
  cases r with
  | zero => simp only [phi]; omega
  | succ r =>
    simp only [phi]
    have := Nat.mul_le_mul h (Nat.le_refl (1 + phi Wp r Wp))
    omega

/-- 每一步势至少降 1。这里用到的正是 (1)(2)：descend 时子节点 room 降 1，父节点 left 降 1；
    skip 时 left 降 1；pop 只移走 left = 0 的节点。 -/
theorem step_dec {Wp : Nat} {l l' : List Frame} (h : DStep Wp l l') :
    Phi Wp l' + 1 ≤ Phi Wp l := by
  cases h with
  | @skip r p t =>
    cases r with
    | zero => simp only [Phi, phi]; omega
    | succ r =>
      simp only [Phi, phi]
      rw [Nat.add_mul p 1, Nat.one_mul]
      omega
  | @descend r p q t hq =>
    have hm := phi_mono Wp r q hq
    simp only [Phi, phi]
    rw [Nat.add_mul p 1, Nat.one_mul]
    omega
  | @pop r t =>
    cases r with
    | zero => simp only [Phi, phi]; omega
    | succ r => simp only [Phi, phi, Nat.zero_mul]; omega

theorem drun_bound {Wp : Nat} {l l' : List Frame} {n : Nat} (h : DRun Wp l l' n) :
    n + Phi Wp l' ≤ Phi Wp l := by
  induction h with
  | refl l => omega
  | cons hs _ ih =>
    have := step_dec hs
    omega

theorem phi_pow (Wp r : Nat) : phi Wp r Wp + 1 ≤ (Wp + 2) ^ (r + 1) := by
  induction r with
  | zero =>
    show Wp + 1 + 1 ≤ (Wp + 2) ^ (0 + 1)
    rw [Nat.zero_add, Nat.pow_one]
    omega
  | succ r ih =>
    have h1 : Wp * (1 + phi Wp r Wp) ≤ Wp * (Wp + 2) ^ (r + 1) :=
      Nat.mul_le_mul (Nat.le_refl Wp) (by omega)
    have h2 : (Wp + 2) ^ (r + 1 + 1) = (Wp + 2) ^ (r + 1) * (Wp + 2) := Nat.pow_succ _ _
    have h2' : (Wp + 2) ^ (r + 1) * (Wp + 2) = (Wp + 2) ^ (r + 1) * Wp + (Wp + 2) ^ (r + 1) * 2 :=
      Nat.mul_add _ _ _
    have h3 : Wp * (Wp + 2) ^ (r + 1) = (Wp + 2) ^ (r + 1) * Wp := Nat.mul_comm _ _
    show Wp * (1 + phi Wp r Wp) + 1 + 1 ≤ (Wp + 2) ^ (r + 1 + 1)
    omega

/-- 主结论：从单根 [(D, p0)]（p0 ≤ Wp）出发的任意一段 DFS 转移，步数 < (Wp+2)^(D+1)。 -/
theorem dfs_steps_lt {Wp D p0 n : Nat} {l : List Frame}
    (h : DRun Wp [(D, p0)] l n) (hp : p0 ≤ Wp) : n < (Wp + 2) ^ (D + 1) := by
  have h1 := drun_bound h
  have h2 := phi_mono Wp D p0 hp
  have h3 := phi_pow Wp D
  simp only [Phi] at h1
  omega

#print axioms step_dec
#print axioms drun_bound
#print axioms phi_pow
#print axioms dfs_steps_lt

end PT019Spec.R6DFS
