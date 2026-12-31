import Density
namespace Free
open ZBridge
variable {a b x n N w d g L D : Nat}

theorem tilt (pn : 0<n) (_pN : 0<N) (pd : 0<d) (pg : 0<g)
    (orig : ok n w a d) (budget : n*(d*g+N*(L*w))≤N*(d*g))
    (l : a*g≤x+L) (r : x≤a*g+L) : ok N w x (d*g) := by
  apply (ok_iff_outside (Nat.mul_pos pd pg)).mpr
  intro j
  have t := (ok_iff_outside pd).mp orig j
  rw [Nat.add_mul,Nat.one_mul] at t ⊢
  have al : (a*w)*g ≤ x*w + L*w := by
    rw [Nat.mul_right_comm,← Nat.add_mul]
    exact Nat.mul_le_mul_right _ l
  have ar : x*w ≤ (a*w)*g + L*w := by
    rw [Nat.mul_right_comm,← Nat.add_mul]
    exact Nat.mul_le_mul_right _ r
  have left1 := Nat.mul_le_mul_left n (Nat.mul_le_mul_left N al)
  have right1 := Nat.mul_le_mul_left n (Nat.mul_le_mul_left N ar)
  rw [Nat.mul_add,Nat.mul_add n,Nat.mul_assoc a w g] at left1 right1
  rw [Nat.mul_add n] at budget
  rw [Nat.mul_assoc N j,Nat.mul_assoc N x]
  rcases t with h|h
  · left
    have z := Nat.mul_le_mul_left N (Nat.mul_le_mul_right g h)
    rw [Nat.add_mul,Nat.mul_add,Nat.mul_assoc (n*j),Nat.mul_assoc n j,Nat.mul_assoc (n*a),
      Nat.mul_assoc n a,Nat.mul_left_comm N n,Nat.mul_left_comm N n] at z
    apply Nat.le_of_mul_le_mul_left _ pn
    rw [Nat.mul_add n];omega
  · right
    have z := Nat.mul_le_mul_left N (Nat.mul_le_mul_right g h)
    rw [Nat.add_mul,Nat.mul_add,Nat.mul_assoc (n*j),Nat.mul_assoc n j,Nat.mul_assoc (n*a),
      Nat.mul_assoc n a,Nat.mul_left_comm N n,Nat.mul_left_comm N n] at z
    apply Nat.le_of_mul_le_mul_left _ pn
    rw [Nat.mul_add n];omega

def collect {I : Type} (V : I → Nat) (us : List Line) (w : Nat) :=
  (∃ i, V i=w) ∨ (∃ u ∈ us, u.w=w)

theorem extend {I J : Type} {V : I → Nat} {W : J → Nat} {us : List Line}
    (pn : 0<n) (pN : 2≤N) (pa : 0<a) (ad : a<d) (pg : 0<g)
    (core : ∀ i, ok n (V i) a d)
    (sizes : ∀ i, n*(d*g+N*(L*V i))≤N*(d*g))
    (lo : L<a*g) (hi : a*g+L<d*g)
    (valid : Valid N (d*g) us) (room : spare (bill N us) (a*g-L) (a*g+L+1))
    (all : ∀ j, collect V us (W j)) : Win N W := by
  apply close pN
  refine ⟨d*g,a*g-L,a*g+L+1,us,by omega,by omega,by omega,valid,room,?_⟩
  intro j
  rcases all j with ⟨i,e⟩|z
  · left
    intro y hy yr
    rw [← e]
    exact tilt pn (by omega) (by omega) pg (core i) (sizes i) (by omega) (by omega)
  · right; exact z

theorem widen {I J : Type} {V : I → Nat} {W : J → Nat} {us : List Line}
    (pn : 0<n) (pN : 2≤N) (pa : 0<a) (ad : a<d) (pg : 0<g)
    (core : ∀ i, ok n (V i) a d)
    (sizes : ∀ i, n*(d*g+N*(L*V i))≤N*(d*g))
    (lo : L<a*g) (hi : a*g+L<d*g)
    (valid : Valid N (d*g) us)
    (density : 2*(2*L+1)*us.length + 2*(N*load us) < N*(2*L+1))
    (all : ∀ j, collect V us (W j)) : Win N W := by
  apply extend pn pN pa ad pg core sizes lo hi valid _ all
  apply room_density pN valid (by omega)
  rw [show a*g+L+1-(a*g-L)=2*L+1 by omega]
  exact density
end Free
#print axioms Free.tilt
#print axioms Free.extend
#print axioms Free.widen
