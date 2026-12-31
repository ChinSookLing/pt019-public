def safe24 (n a d v : Nat) : Prop :=
  d ≤ n * min (a*v % d) (d - a*v % d)
instance (n a d v : Nat) : Decidable (safe24 n a d v) := by
  unfold safe24
  infer_instance
example : let f := safe24 5 1166671 5000000
          f 1 ∧ f 999994 ∧ f 999997 ∧ f 1000000 := by decide
example : let f := safe24 9 157179183505553 1414600200000000
          f 1 ∧ f 227483 ∧ f 769056 ∧ f 76922000 ∧ f 702460000 ∧
          f 8059150000 ∧ f 51960000000 ∧ f 785889000000000 := by decide
