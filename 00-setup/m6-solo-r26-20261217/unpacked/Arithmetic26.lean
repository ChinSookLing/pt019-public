def pass26 (n a d v : Nat) : Prop :=
  d ≤ n * min (a*v % d) (d-a*v % d)
instance (n a d v : Nat) : Decidable (pass26 n a d v) := by
  unfold pass26
  infer_instance
example : pass26 4 1 4 1 ∧ pass26 4 1 4 3 ∧ pass26 4 1 4 7 := by decide
example : let f := pass26 5 20001 100000
          f 1 ∧ f 2 ∧ f 20000 ∧ f 20001 := by decide
example : (22:Int) - 13 - 10 + 6 = 5 := by decide
