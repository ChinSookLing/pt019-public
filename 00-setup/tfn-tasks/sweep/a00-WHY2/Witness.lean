import Shift
namespace Free
open ZBridge
def base46 : Nat := 8441686143189578283575929487232373670400
def chain46 : List Nat :=
  [1,2,3,4,5] ++ ((List.range 23).map fun i => base46*2^i) ++
  ((List.range 5).map fun i => (base46+1)*2^i) ++
  ([3,5,7].flatMap fun j => (List.range 4).map fun i => (base46+j)*2^i)
def p46 : Nat := 5469373668173721935847133753563554329187282443
def q46 : Nat := 39724924537261769849837076736408973548820889600
def passed (n p q : Nat) (L : List Nat) : Bool :=
  L.all fun v => decide (q ≤ n*min ((p*v)%q) (q-(p*v)%q))

theorem to_ok {n p q : Nat} {L : List Nat} (h : passed n p q L = true) :
    ∀ w ∈ L, ok n w p q := by
  simp [passed,ok] at h ⊢
  exact h

set_option maxRecDepth 8000
set_option maxHeartbeats 4000000
theorem checked46 : chain46.length=45 ∧ 0<p46 ∧ p46<q46 ∧
    ∀ w ∈ chain46, ok 46 w p46 q46 := by
  exact ⟨by decide,by decide,by decide,to_ok (by decide)⟩

theorem checked6 : 0<3 ∧ 3<13 ∧
    ∀ w ∈ [1,1995840,4989605,8981281,9979200], ok 6 w 3 13 := by
  exact ⟨by decide,by decide,to_ok (by decide)⟩
end Free
#print axioms Free.to_ok
#print axioms Free.checked46
#print axioms Free.checked6
