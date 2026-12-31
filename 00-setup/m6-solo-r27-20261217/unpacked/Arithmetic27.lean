def safe27 (n a d v : Nat) : Prop :=
  d ≤ n * min (a*v % d) (d-a*v % d)
instance (n a d v : Nat) : Decidable (safe27 n a d v) := by
  unfold safe27
  infer_instance
example : let f := safe27 8 1 8
          f 1 ∧ f 2 ∧ f 3 ∧ f 4 ∧ f 5 ∧ f 7 ∧ f 12 := by decide
example : let f := safe27 9 47 84
          f 1 ∧ f 2 ∧ f 3 ∧ f 4 ∧ f 5 ∧ f 6 ∧ f 8 ∧ f 14 := by decide
example : let f := safe27 4 25 92
          f 1 ∧ f 12 ∧ f 23 := by decide
