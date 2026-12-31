import Cluster
namespace Last
open Free ZBridge

def six : List Nat := [1,3,4,5,9]
def scores (d : Nat) (us : List Nat) : List (Nat × Nat × Nat × Nat) :=
  match us with
  | [] => [(0,d,0,d)]
  | w::ws => (scores d ws).flatMap fun (l,h,a,b) =>
    (List.range w).map fun j =>
      let n := d/1080
      let base := j*(d/w)
      let top := (j+1)*(d/w)
      (max l (base+d/(n*w)),min h (top-d/(n*w)),
       max a (base+d/(6*w)),min b (top-d/(6*w)))

def charge6 (D w a b : Nat) :=
  meter (D/w) (D/(6*w)) (b+1) - meter (D/w) (D/(6*w)) a

def rebate6 (D w u a b : Nat) :=
  meter (D/Nat.gcd w u) (D/(6*w)) (b+1) -
    meter (D/Nat.gcd w u) (D/(6*w)) a

def table6 (k : Nat) : List (Nat × Nat × Nat × Nat × Nat × Nat) :=
  let d := 1080*(k+1)
  let ws := six.drop k
  ((scores d (six.take k)).filter fun (l,h,_,_) => decide (l≤h)).map fun (l,h,a,b) =>
    let raw := (ws.map fun w => charge6 d w a b).sum
    let refunds := (ws.map fun w =>
      ((ws.filter fun u => decide (u<w)).map fun u => rebate6 d w u a b).foldl max 0).sum
    (l,h,a,b,raw,refunds)

def shut6 (k : Nat) : Bool :=
  (table6 k).all fun (_,_,a,b,t,u) => decide (a≤b ∧ b+1-a+u≤t)

set_option maxRecDepth 8000
set_option maxHeartbeats 4000000
theorem six_all : (List.range' 1 4).all shut6 = true := by decide
theorem six_lengths : ([1,2,3,4].map fun k => (table6 k).length)=[1,1,2,2] := by decide

theorem six_exit : (∀ w ∈ six, ok 6 w 1 6) ∧
    (∀ w ∈ [1,3,4,9], ok 5 w 1 5) := by
  exact ⟨to_ok (by decide),to_ok (by decide)⟩
end Last
#print axioms Last.six_all
#print axioms Last.six_lengths
#print axioms Last.six_exit
