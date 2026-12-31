def safe25 (n a d v : Nat) : Prop :=
  d ≤ n * min (a*v % d) (d - a*v % d)
instance (n a d v : Nat) : Decidable (safe25 n a d v) := by
  unfold safe25
  infer_instance
example : let f := safe25 5 550003 2500010
          f 1000000 ∧ f 1000002 ∧ f 1000004 ∧ f 10 := by decide
def whole25 (v : Nat) : Prop :=
  let d := 80621568
  let r := 14185271*v % d
  d ≤ 6*r ∧ 6*(r+v) ≤ 5*d
instance (v : Nat) : Decidable (whole25 v) := by
  unfold whole25
  dsimp
  infer_instance
example : whole25 1 ∧ whole25 559872 ∧ whole25 559874 ∧
          whole25 559876 ∧ whole25 1135297 := by decide
