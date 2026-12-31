/-
PT-019 · T5-R6 · A02 Opus · R6_Run.lean
冻结解释器上的通用引理：执行段 Seg、段到 run 的接线、段费用 ≤ 步数×单步上界、
由寄存器位长界推出单步费用界（§6.1 位长界接 run 的接口）。只用 Lean 4 核心。
2026-12-23 (+08) · 未编译，请 A03 编译。无 sorry、无 axiom。
-/
import A00_Offer

namespace PT019Spec.R6Run
open PT019Spec.A00V02

/-! ## 执行段 -/

/-- 不经过 halt 的执行段：从 s 走 n 步到 t，合计费用 c（逐步按冻结 cost 计）。 -/
inductive Seg (Pr : Prog) : State → State → Nat → Nat → Prop
  | refl (s : State) : Seg Pr s s 0 0
  | cons {s s' t : State} {i : Instr} {n c : Nat} :
      Pr.get? s.pc = some i → i ≠ .halt → step Pr s = some s' →
      Seg Pr s' t n c → Seg Pr s t (n + 1) (cost s i + c)

theorem seg_len_le {Pr : Prog} {s t : State} {n c : Nat} (h : Seg Pr s t n c) : n ≤ c := by
  induction h with
  | refl _ => exact Nat.le_refl 0
  | @cons s s' t i n c _ _ _ _ ih =>
    have := charge_positive s i
    omega

theorem seg_trans {Pr : Prog} {s t u : State} {n c m d : Nat} :
    Seg Pr s t n c → Seg Pr t u m d → Seg Pr s u (n + m) (c + d) := by
  intro h1
  induction h1 with
  | refl s =>
    intro h2
    rw [Nat.zero_add, Nat.zero_add]
    exact h2
  | @cons s s' t i n c hi hn hs _ ih =>
    intro h2
    have := Seg.cons hi hn hs (ih h2)
    rw [show n + 1 + m = n + m + 1 by omega, show cost s i + c + d = cost s i + (c + d) by omega]
    exact this

theorem seg_snoc {Pr : Prog} {s0 s s' : State} {i : Instr} {n c : Nat}
    (h : Seg Pr s0 s n c) (hi : Pr.get? s.pc = some i) (hn : i ≠ .halt)
    (hs : step Pr s = some s') : Seg Pr s0 s' (n + 1) (c + cost s i) := by
  have := seg_trans h (Seg.cons hi hn hs (Seg.refl s'))
  rw [Nat.zero_add, Nat.add_zero] at this
  exact this

/-- 段 + 末态为 halt ⇒ runAux 给出末态的 (R0, R1)。 -/
theorem runAux_of_seg {Pr : Prog} {s t : State} {n c : Nat} :
    Seg Pr s t n c → Pr.get? t.pc = some .halt →
      ∀ g fuel, n < g → c + 1 ≤ fuel →
        runAux Pr g s fuel = some (getD t.reg 0, getD t.reg 1) := by
  intro h
  induction h with
  | refl s =>
    intro ht g fuel hg hf
    cases g with
    | zero => omega
    | succ g =>
      rw [runAux, ht]
      show (if 1 ≤ fuel then some (getD s.reg 0, getD s.reg 1) else none) = _
      rw [if_pos (show 1 ≤ fuel by omega)]
  | @cons s s' t i n c hi hn hs _ ih =>
    intro ht g fuel hg hf
    cases g with
    | zero => omega
    | succ g =>
      have he := ih ht g (fuel - cost s i) (by omega) (by omega)
      have hpay : cost s i ≤ fuel := by omega
      rw [runAux, hi]
      cases i <;> first | contradiction | simp only [hpay, if_true, hs, he]

/-- 段 + halt + 燃料 ≥ 费用+1 ⇒ run 给出末态输出。 -/
theorem run_of_seg {Pr : Prog} {s t : State} {n c F : Nat} (h : Seg Pr s t n c)
    (ht : Pr.get? t.pc = some .halt) (hF : c + 1 ≤ F) :
    run Pr s F = some (getD t.reg 0, getD t.reg 1) := by
  have hn := seg_len_le h
  exact runAux_of_seg h ht F F (by omega) hF

/-! ## 段费用 ≤ 步数 × 单步上界 -/

theorem seg_cost_le {Pr : Prog} {K : Nat} {Inv : State → Prop}
    (hK : ∀ s i, Inv s → Pr.get? s.pc = some i → cost s i ≤ K)
    (hI : ∀ s s' i, Inv s → Pr.get? s.pc = some i → i ≠ .halt → step Pr s = some s' → Inv s') :
    ∀ {s t : State} {n c : Nat}, Seg Pr s t n c → Inv s → c ≤ n * K := by
  intro s t n c h
  induction h with
  | refl _ => intro _; simp
  | @cons s s' t i n c hi hn hs _ ih =>
    intro hv
    have h1 := hK s i hv hi
    have h2 := ih (hI s s' i hv hi hn hs)
    rw [Nat.add_mul, Nat.one_mul]
    omega

/-! ## 位长界 ⇒ 单步费用界 -/

def RegBits (s : State) (B : Nat) : Prop := ∀ r, ibits (getD s.reg r) ≤ B

theorem cost_le_of_bits {s : State} {i : Instr} {B : Nat} (hB : 2 ≤ B) (hr : RegBits s B)
    (hc : ∀ d k, i = .const d k → ibits k ≤ B) : cost s i ≤ B * B + 1 := by
  have h2 : 2 * B ≤ B * B := Nat.mul_le_mul hB (Nat.le_refl B)
  cases i with
  | const d k => have := hc d k rfl; simp only [cost]; omega
  | add d a b => have := hr a; have := hr b; simp only [cost]; omega
  | sub d a b => have := hr a; have := hr b; simp only [cost]; omega
  | mul d a b => have := Nat.mul_le_mul (hr a) (hr b); simp only [cost]; omega
  | divmod q m a b => have := Nat.mul_le_mul (hr a) (hr b); simp only [cost]; omega
  | load d a => have := hr a; simp only [cost]; omega
  | store a b => have := hr a; have := hr b; simp only [cost]; omega
  | jlt a b tgt => have := hr a; have := hr b; simp only [cost]; omega
  | jmp tgt => simp only [cost]; omega
  | halt => simp only [cost]; omega

/-- 小常数的位长：|k| ≤ 5 ⇒ ibits k ≤ 6（只用 Nat.log2_le_self）。 -/
theorem ibits_le_of_small (k : Int) (h : k.natAbs ≤ 5) : ibits k ≤ 6 := by
  have := Nat.log2_le_self k.natAbs
  unfold ibits
  omega

/-! ## 寄存器读写 -/

theorem getD_nil' (j : Nat) : getD [] j = 0 := by cases j <;> rfl
theorem getD_cons_zero' (a : Int) (t : List Int) : getD (a :: t) 0 = a := rfl
theorem getD_cons_succ' (a : Int) (t : List Int) (j : Nat) : getD (a :: t) (j + 1) = getD t j := rfl

theorem getD_setD (x : Int) : ∀ (l : List Int) (i j : Nat),
    getD (setD l i x) j = if j = i then x else getD l j
  | [], 0, 0 => rfl
  | [], 0, j + 1 => by
      rw [show setD [] 0 x = [x] from rfl, getD_cons_succ', if_neg (show ¬(j + 1 = 0) by omega),
        getD_nil', getD_nil']
  | [], i + 1, 0 => by
      rw [show setD [] (i + 1) x = 0 :: setD [] i x from rfl, getD_cons_zero',
        if_neg (show ¬((0 : Nat) = i + 1) by omega), getD_nil']
  | [], i + 1, j + 1 => by
      rw [show setD [] (i + 1) x = 0 :: setD [] i x from rfl, getD_cons_succ', getD_setD x [] i j]
      by_cases hji : j = i
      · rw [if_pos hji, if_pos (show j + 1 = i + 1 by omega)]
      · rw [if_neg hji, if_neg (show ¬(j + 1 = i + 1) by omega), getD_nil', getD_nil']
  | _ :: _, 0, 0 => rfl
  | h :: t, 0, j + 1 => by
      rw [show setD (h :: t) 0 x = x :: t from rfl, getD_cons_succ', if_neg (show ¬(j + 1 = 0) by omega),
        getD_cons_succ']
  | h :: t, i + 1, 0 => by
      rw [show setD (h :: t) (i + 1) x = h :: setD t i x from rfl, getD_cons_zero',
        if_neg (show ¬((0 : Nat) = i + 1) by omega), getD_cons_zero']
  | h :: t, i + 1, j + 1 => by
      rw [show setD (h :: t) (i + 1) x = h :: setD t i x from rfl, getD_cons_succ', getD_setD x t i j,
        getD_cons_succ']
      by_cases hji : j = i
      · rw [if_pos hji, if_pos (show j + 1 = i + 1 by omega)]
      · rw [if_neg hji, if_neg (show ¬(j + 1 = i + 1) by omega)]

#print axioms runAux_of_seg
#print axioms run_of_seg
#print axioms seg_cost_le
#print axioms cost_le_of_bits
#print axioms getD_setD

end PT019Spec.R6Run
