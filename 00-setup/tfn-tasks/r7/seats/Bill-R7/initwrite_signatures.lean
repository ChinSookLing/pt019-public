theorem store34_writes_abs (s : State) (i : Nat) (v : Int)
    (hpc : s.pc = 32) (h55 : getD s.reg 55 = 0)
    (h10 : getD s.reg 10 = (i : Int)) (hv : getD s.mem i = v) (hn : v < 0) :
    ∃ s1 s2 s3, step P s = some s1 ∧ step P s1 = some s2 ∧ step P s2 = some s3 ∧
      s3.pc = 35 ∧ getD s3.mem i = (v.natAbs : Int)

theorem store76_writes_pivotU (s : State) (n i : Nat) (v : Int)
    (hpc : s.pc = 73) (h12 : getD s.reg 12 = v)
    (h2 : getD s.reg 2 = (n : Int)) (h10 : getD s.reg 10 = (i : Int)) :
    ∃ s1 s2 s3 s4, … ∧ s4.pc = 77 ∧ getD s4.mem (n + i) = v - 1

theorem store100_writes_rowU (s : State) (n i : Nat) (v : Int)
    (hn : 2 ≤ n) (hpc : s.pc = 96)
    (h0 : getD s.reg 0 = (n : Int)) (h12 : getD s.reg 12 = v)
    (h2 : getD s.reg 2 = (n : Int)) (h10 : getD s.reg 10 = (i : Int)) :
    ∃ s1 s2 s3 s4 s5, … ∧ s5.pc = 101 ∧
      getD s5.mem (n + i) = ((n - 2 : Nat) : Int) * v
