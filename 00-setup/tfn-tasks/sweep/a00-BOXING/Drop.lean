import Slots
namespace Boxing.Example
def rows : List Nat := [5,6,7,8,9,11,14]
def slots (a d : Nat) : List Nat :=
  [1,2,3,4].filter fun v => decide (9 * min (a*v%d) (d-a*v%d) < d)
def good (a d : Nat) (ws : List Nat) :=
  ws.all (fun v => decide (d ≤ 9 * min (a*v%d) (d-a*v%d)))
theorem left1 : slots 1 18=[1] ∧ good 1 18 (13::rows)=true := by decide
theorem left2 : slots 46 99=[2] ∧ good 46 99 rows=true := by decide
theorem left3 : slots 19 63=[3] ∧ good 19 63 rows=true := by decide
theorem left4 : slots 19 81=[4] ∧ good 19 81 rows=true := by decide
theorem right2 : slots 55 117=[2] ∧ good 55 117 (13::rows)=true := by decide

def inside : List (Nat × Nat) :=
  [(9,1),(8,1),(7,1),(6,1),(5,1),(9,2),(13,3),(8,2),(11,3),
   (7,2),(13,4),(6,2),(14,5),(8,3),(5,2),(7,3),(9,4),(2,1)]
def passes (x : Nat × Nat) : List (Nat × Nat) → Bool
| [] => decide (x.1 ≤ 2*x.2)
| y::ys => (1::2::13::rows).contains y.1 &&
    decide ((9*y.2-1)*x.1 < (9*x.2+1)*y.1) && passes y ys
theorem cover : passes (1,0) inside=true := by decide
end Boxing.Example
#print axioms Boxing.Example.left1
#print axioms Boxing.Example.left2
#print axioms Boxing.Example.left3
#print axioms Boxing.Example.left4
#print axioms Boxing.Example.right2
#print axioms Boxing.Example.cover
