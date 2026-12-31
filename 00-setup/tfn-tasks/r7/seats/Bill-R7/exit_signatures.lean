theorem readout_180 … (hpc : s.pc = 170) … (h55 : getD s.reg 55 = 0)
    (hmem : getD s.mem (A + pivot * n + d) = cell) :
    ∃ s' : State, s'.pc = 180 ∧ s'.mem = s.mem ∧
      getD s'.reg 0 = (n : Int) * cell + 1 ∧ getD s'.reg 1 = (n : Int) * v

theorem readout_1128 … (hpc : s.pc = 1122) (h52 : getD s.reg 52 = ans) … :
    ∃ s' : State, s'.pc = 1128 ∧ s'.mem = s.mem ∧
      getD s'.reg 0 = (n : Int) * ans + 1 ∧ getD s'.reg 1 = (n : Int) * v

theorem answer_of_box … (hB : Box I p x) :
    (outA I p x : Int) = (I.N : Int) * x p + 1 ∧
    (outD I p : Int) = (I.N : Int) * speed I p

theorem exit_pc180 … (hpc : s.pc = 180) :
    ∃ p x, Box I p x ∧ getD s.reg 0 = (outA I p x : Int) ∧
      getD s.reg 1 = (outD I p : Int) := sorry
-- exit_pc1128 同形，sorry
