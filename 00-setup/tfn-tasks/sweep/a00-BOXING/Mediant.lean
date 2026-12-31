import Slots
namespace Boxing
variable {a b d e N v : Nat}
-- Farey neighbours have d+e>N.  The weights a,b are positive.
theorem contain (tot : N < d+e) (vsum : v=a*d+b*e) (lt : b<a) :
    N*b+d ≤ v := by
  have l := Nat.mul_le_mul_right b (Nat.le_of_lt tot)
  rw [Nat.add_mul,Nat.mul_comm d b,Nat.mul_comm e b] at l
  have r := Nat.mul_le_mul_right d (show b+1≤a from lt)
  rw [Nat.succ_mul] at r
  omega

theorem equal_weights (tot : N < d+e) (vsum : v=a*d+b*e)
    (l : v<N*b+d) (r : v<N*a+e) :
    a=b ∧ a*(d+e)=v ∧ a*(d+e-N)<min d e := by
  have x : ¬ b<a := fun h => Nat.not_lt_of_ge (contain tot vsum h) l
  have y : ¬ a<b := fun h => Nat.not_lt_of_ge
    (contain (show N<e+d by omega) (show v=b*e+a*d by omega) h) r
  have z : b=a := by omega
  subst b
  have t : a*(d+e)=v := by rw [Nat.mul_add,← vsum]
  have h := congrArg (fun i => a*i) (Nat.sub_add_cancel (Nat.le_of_lt tot))
  dsimp at h
  rw [Nat.mul_add a (d+e-N),Nat.mul_comm a N] at h
  exact ⟨rfl,t,by omega⟩

theorem singleton_sum (tot : N < d+e) (vsum : v=a*d+b*e)
    (l : v<N*b+d) (r : v<N*a+e)
    (primitive : a=b → a=1) :
    v=d+e ∧ d<N ∧ e<N := by
  obtain ⟨same,t,_⟩ := equal_weights tot vsum l r
  have z := primitive same
  subst b
  subst a
  rw [Nat.one_mul] at t
  rw [Nat.mul_one] at l r
  omega
end Boxing
#print axioms Boxing.contain
#print axioms Boxing.equal_weights
#print axioms Boxing.singleton_sum
