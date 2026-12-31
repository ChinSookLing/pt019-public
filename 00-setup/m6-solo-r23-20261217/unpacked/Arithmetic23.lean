def safe23 (n a d v : Nat) : Prop :=
  d ≤ n * min (a*v % d) (d - a*v % d)
instance (n a d v : Nat) : Decidable (safe23 n a d v) := by
  unfold safe23
  infer_instance
example : let f := safe23 8 612076196658169 4890787200000000
          f 1 ∧ f 840 ∧ f 654998400 ∧ f 46623860000 ∧ f 72017630000 ∧
          f 8629073000000 ∧ f 611348400000000 := by decide
