import Combine
namespace Free
open ZBridge
variable {H N A w a b k : Nat}

theorem near (ph : 0<H) (fail : ¬ok N w a (2*H)) :
    ∃ j, N*a*w < N*H*(2*j)+2*H ∧ N*H*(2*j)<N*a*w+2*H := by
  have no : ¬ Outside N w a (2*H) := mt (ok_iff_outside (by omega)).mpr fail
  apply Classical.byContradiction
  intro bad
  apply no
  intro j
  have q : N*j*(2*H)=N*H*(2*j) := by
    rw [Nat.mul_assoc N j,Nat.mul_assoc N H,Nat.mul_left_comm j,Nat.mul_left_comm H,Nat.mul_comm j]
  rw [Nat.add_mul,Nat.one_mul,q]
  have h : ¬(N*a*w<N*H*(2*j)+2*H ∧ N*H*(2*j)<N*a*w+2*H) :=
    fun z => bad ⟨j,z⟩
  omega

theorem once (ph : 0<H) (odd : w%2=1) (pk : 0<k) (ev : k%2=0)
    (cap : 2*k+2≤N) (eq : b+k*H=k*a+H) (fa : ¬ok N w a (2*H)) :
    ok N w b (2*H) := by
  apply Classical.byContradiction
  intro fb
  obtain ⟨i,l,r⟩ := near ph fa
  obtain ⟨j,s,t⟩ := near ph fb
  have e : N*b*w + N*H*(k*w) = k*(N*a*w) + N*H*w := by
    have z := congrArg (fun v => N*v*w) eq
    dsimp only at z
    rw [Nat.mul_add,Nat.mul_add,Nat.add_mul,Nat.add_mul,
      Nat.mul_comm k H,← Nat.mul_assoc N H, Nat.mul_assoc (N*H),Nat.mul_left_comm N k,
      Nat.mul_assoc k] at z
    exact z
  have x := Nat.mul_lt_mul_of_pos_left l pk
  have y := Nat.mul_lt_mul_of_pos_left r pk
  rw [Nat.mul_add,Nat.mul_left_comm k (N*H),Nat.mul_left_comm k 2 H] at x
  rw [Nat.mul_add,Nat.mul_left_comm k (N*H),Nat.mul_left_comm k 2 H] at y
  have z := Nat.mul_le_mul_right H cap
  rw [Nat.add_mul,Nat.mul_assoc] at z
  have diff : N*H*(2*j+k*w)<N*H*(k*(2*i)+w)+N*H ∧
      N*H*(k*(2*i)+w)<N*H*(2*j+k*w)+N*H := by
    rw [Nat.mul_add,Nat.mul_add (N*H) (k*(2*i))];omega
  have neq : 2*j+k*w≠k*(2*i)+w := by
    intro he
    have m := congrArg (fun v => v%2) he
    dsimp at m
    rw [Nat.mul_add_mod_self_left,Nat.add_mod,Nat.mul_mod k w,Nat.mul_mod k (2*i),ev,odd] at m
    simp at m
  rcases Nat.lt_or_gt_of_ne neq with m|m
  · have u := Nat.mul_le_mul_left (N*H) (show 2*j+k*w+1≤k*(2*i)+w by omega)
    rw [Nat.mul_succ] at u;omega
  · have u := Nat.mul_le_mul_left (N*H) (show k*(2*i)+w+1≤2*j+k*w by omega)
    rw [Nat.mul_succ] at u;omega
end Free
#print axioms Free.near
#print axioms Free.once
