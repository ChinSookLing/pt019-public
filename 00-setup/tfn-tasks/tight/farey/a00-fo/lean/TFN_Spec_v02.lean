/-
PT-019 · TF-N 终端题目档 v0.2 草稿（依 A00 2026-12-23 审读修订）
A03 Hesper · 2026-12-23 (+08) · 只依赖 Lean 4 核心
修订：
 (1) 成本不再用"任意函数 G + 燃料参数"，改为固定的寄存器机解释器 run；燃料只由解释器扣减，
     程序不能忽略燃料或自报步数（堵住 A00 指出的 costAny / collapse 漏洞）。
 (2) 取时器 F 就是同一个具名程序 P 在规定初态上的输出；层 2 与层 3 绑定同一个 P。
 (3) 位长用精确值 L = Nat.log2 (max|v_i|) + 1。
 (4) 成本分级 D12a / D12b 写成对预算 B 的显式不等式。
未改：Input、Accept、TFN_Exists 与 v0.1 逐字相同。
-/
namespace PT019Spec

structure Input where
  N : Nat
  v : List Int
  hN : 2 ≤ N
  hlen : v.length = N - 1
  hnz : ∀ x ∈ v, x ≠ 0

def Accept (I : Input) (a D : Nat) : Prop :=
  0 < a ∧ a < D ∧
  ∀ x ∈ I.v,
    let r : Int := ((a : Int) * x) % (D : Int)
    (D : Int) ≤ (I.N : Int) * min r ((D : Int) - r)

def TFN_Exists : Prop :=
  ∀ I : Input, ∃ a D : Nat, Accept I a D

/-- 精确位长 L = ⌊log₂ M⌋ + 1，M = max|v_i| ≥ 1。 -/
def bitLen (I : Input) : Nat :=
  Nat.log2 (I.v.foldl (fun m x => max m x.natAbs) 0) + 1

/-! ## 计步模型：整数寄存器机 -/

/-- 指令集（固定）。寄存器与内存都存整数，地址取 natAbs。 -/
inductive Instr where
  | const (d : Nat) (k : Int)          -- R[d] := k
  | add (d a b : Nat)                  -- R[d] := R[a] + R[b]
  | sub (d a b : Nat)                  -- R[d] := R[a] - R[b]
  | mul (d a b : Nat)                  -- R[d] := R[a] * R[b]
  | divmod (q r a b : Nat)             -- R[q], R[r] := R[a] / R[b], R[a] % R[b]（R[b]=0 则停机失败）
  | load (d a : Nat)                   -- R[d] := Mem[R[a]]
  | store (a s : Nat)                  -- Mem[R[a]] := R[s]
  | jlt (a b : Nat) (tgt : Nat)        -- 若 R[a] < R[b] 跳到 tgt
  | jmp (tgt : Nat)
  | halt                               -- 输出 (R[0], R[1])
deriving Repr, DecidableEq

abbrev Prog := List Instr

structure State where
  pc : Nat
  reg : List Int
  mem : List Int
deriving Repr

def getD (l : List Int) (i : Nat) : Int := l.getD i 0

def setD : List Int → Nat → Int → List Int
  | [], 0, x => [x]
  | [], i + 1, x => 0 :: setD [] i x
  | _ :: t, 0, x => x :: t
  | h :: t, i + 1, x => h :: setD t i x

/-- 整数位长（0 记 1 位）。 -/
def ibits (x : Int) : Nat := Nat.log2 x.natAbs + 1

/-- 每条指令的费用：加减比较按位长线性，乘除按位长平方（朴素算法），访存 1 + 地址位长。 -/
def cost (s : State) : Instr → Nat
  | .const _ k => ibits k
  | .add _ a b | .sub _ a b | .jlt a b _ => ibits (getD s.reg a) + ibits (getD s.reg b)
  | .mul _ a b | .divmod _ _ a b => ibits (getD s.reg a) * ibits (getD s.reg b) + 1
  | .load _ a => 1 + ibits (getD s.reg a)
  | .store a t => 1 + ibits (getD s.reg a) + ibits (getD s.reg t)
  | .jmp _ | .halt => 1

/-- 单步：返回 none 表示故障（越界 pc 或除以零）。 -/
def step (P : Prog) (s : State) : Option State :=
  match P.get? s.pc with
  | none => none
  | some i =>
    let R := s.reg
    match i with
    | .const d k => some { s with pc := s.pc + 1, reg := setD R d k }
    | .add d a b => some { s with pc := s.pc + 1, reg := setD R d (getD R a + getD R b) }
    | .sub d a b => some { s with pc := s.pc + 1, reg := setD R d (getD R a - getD R b) }
    | .mul d a b => some { s with pc := s.pc + 1, reg := setD R d (getD R a * getD R b) }
    | .divmod q r a b =>
        if getD R b = 0 then none
        else some { s with pc := s.pc + 1, reg := setD (setD R q (getD R a / getD R b)) r (getD R a % getD R b) }
    | .load d a => some { s with pc := s.pc + 1, reg := setD R d (getD s.mem (getD R a).natAbs) }
    | .store a t => some { s with pc := s.pc + 1, mem := setD s.mem (getD R a).natAbs (getD R t) }
    | .jlt a b tgt => some { s with pc := if getD R a < getD R b then tgt else s.pc + 1 }
    | .jmp tgt => some { s with pc := tgt }
    | .halt => some s

/-- 解释器内核：g 为外层步数上限（结构递归用），fuel 为燃料；每步按 cost 扣减，燃料不足即失败。
    因每条指令费用 ≥ 1，取 g = fuel 不影响结果。 -/
def runAux (P : Prog) : Nat → State → Nat → Option (Int × Int)
  | 0, _, _ => none
  | g + 1, s, fuel =>
    match P.get? s.pc with
    | none => none
    | some .halt => if 1 ≤ fuel then some (getD s.reg 0, getD s.reg 1) else none
    | some i =>
      if cost s i ≤ fuel then
        match step P s with
        | none => none
        | some s' => runAux P g s' (fuel - cost s i)
      else none

/-- 解释器：燃料只在这里扣减；到 halt（费用 1）时输出 (R0, R1)。 -/
def run (P : Prog) (s : State) (fuel : Nat) : Option (Int × Int) := runAux P fuel s fuel

/-- 规定初态：R0 = N，R1 = 速度个数，Mem[0..] = 速度列。 -/
def init (I : Input) : State :=
  { pc := 0, reg := [(I.N : Int), (I.v.length : Int)], mem := I.v }

/-- 层 3（成本，v0.2）：同一个具名程序 P，在预算 B(N, L) 内从规定初态停机，输出 (a, D) 通过验收。 -/
def TFN_Cost (P : Prog) (B : Nat → Nat → Nat) : Prop :=
  ∀ I : Input, ∃ a D : Nat,
    run P (init I) (B I.N (bitLen I)) = some ((a : Int), (D : Int)) ∧ Accept I a D

/-- D12a：固定 N 时对 L 为多项式。 -/
def D12a (B : Nat → Nat → Nat) : Prop :=
  ∃ f k : Nat → Nat, ∀ N L, B N L ≤ f N * (1 + L) ^ (k N)

/-- D12b：对 N、L 统一多项式。 -/
def D12b (B : Nat → Nat → Nat) : Prop :=
  ∃ c k : Nat, ∀ N L, B N L ≤ c * (N + L + 1) ^ k

/-- 结项句（候选）：存在程序 P 与预算 B，满足层 3 与 D12a（D12b 另列为目标等级）。 -/
def TFN_Final : Prop :=
  ∃ (P : Prog) (B : Nat → Nat → Nat), TFN_Cost P B ∧ D12a B

theorem exists_of_cost (P : Prog) (B : Nat → Nat → Nat) (h : TFN_Cost P B) : TFN_Exists := by
  intro I
  obtain ⟨a, D, _, hA⟩ := h I
  exact ⟨a, D, hA⟩

/-! ## 健全性样例：N = 2 的取时器 t = 1/(2|v|) 写成机器程序，在小输入上用 decide 跑通 -/

/-- R2 := Mem[0]；若 R2 < 0 则取负；R1 := 2·R2；R0 := 1；halt。 -/
def P2 : Prog :=
  [ .const 3 0,          -- 0: R3 := 0
    .load 2 3,           -- 1: R2 := Mem[0]
    .jlt 3 2 4,          -- 2: 若 0 < R2 跳 4
    .sub 2 3 2,          -- 3: R2 := 0 - R2
    .add 1 2 2,          -- 4: R1 := R2 + R2
    .const 0 1,          -- 5: R0 := 1
    .halt ]              -- 6

def I2 : Input := ⟨2, [-3], by decide, by decide, by intro x hx; simp at hx; omega⟩

-- 求值检查（编译器求值，非内核证明）：燃料 40 输出 (1, 6)；燃料 8 不足即失败。
/-- info: some (1, 6) -/
#guard_msgs in #eval run P2 (init I2) 40
/-- info: none -/
#guard_msgs in #eval run P2 (init I2) 8
example : Accept I2 1 6 := by
  refine ⟨by decide, by decide, ?_⟩
  intro x hx; simp [I2] at hx; subst hx; decide
/-- 燃料为 0 一定失败：程序无法忽略燃料。 -/
example : run P2 (init I2) 0 = none := rfl

end PT019Spec
