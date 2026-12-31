import Packing
namespace Boxing
-- Fractions x/y and k/u, l/v.  Hit uses strict open arcs.
def BadArc (N x y k u : Nat) : Prop :=
  N*x*u < N*k*y+y ∧ N*k*y < N*x*u+y

theorem det_bound {N x y k u l v : Nat} (_yp : 0 < y) (up : 0 < u) (vp : 0 < v)
    (a : BadArc N x y k u) (b : BadArc N x y l v) :
    N*(l*u)<N*(k*v)+(u+v) := by
  have d := Nat.mul_lt_mul_of_pos_right a.1 vp
  have e := Nat.mul_lt_mul_of_pos_right b.2 up
  rw [Nat.add_mul] at d e
  rw [Nat.mul_right_comm (N*x) v u] at e
  rw [Nat.mul_right_comm (N*k) y v, Nat.mul_assoc N k v,Nat.mul_comm y v] at d
  rw [Nat.mul_right_comm (N*l) y u, Nat.mul_assoc N l u,Nat.mul_comm y u] at e
  apply Nat.lt_of_mul_lt_mul_right (a:=y)
  rw [Nat.add_mul,Nat.add_mul]
  omega

theorem det_one {N x y k u l v : Nat} (_yp : 0 < y) (up : 0 < u) (vp : 0 < v)
    (un : u ≤ N) (vn : v ≤ N) (a : BadArc N x y k u) (b : BadArc N x y l v)
    (ord : k*v < l*u) : l*u=k*v+1 ∧ N < u+v := by
  have z := det_bound _yp up vp a b
  have h := Nat.mul_le_mul_left N (show k*v+1 ≤ l*u from ord)
  rw [Nat.mul_succ] at h
  have t : l*u < k*v+2 := by
    apply Nat.lt_of_mul_lt_mul_left (a:=N)
    rw [Nat.mul_add, Nat.mul_comm N 2]
    omega
  omega

theorem no_three {N u v w i j k : Nat} (_wn : w ≤ N) (vn : v ≤ N)
    (d1 : j*u=i*v+1) (d2 : k*v=j*w+1)
    (d3 : k*u=i*w+1) (s : N<u+w) : False := by
  have x := congrArg (fun a => a*w) d1
  have y := congrArg (fun a => a*u) d2
  have z := congrArg (fun a => a*v) d3
  dsimp at x y z
  rw [Nat.add_mul,Nat.one_mul] at x y z
  rw [Nat.mul_right_comm j u w] at x
  rw [Nat.mul_right_comm k u v, Nat.mul_right_comm i w v] at z
  omega

end Boxing
#print axioms Boxing.det_bound
#print axioms Boxing.det_one
#print axioms Boxing.no_three
