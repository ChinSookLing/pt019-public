import DistanceB
namespace GateB
set_option maxHeartbeats 3000000
variable {M d a v Q m Y F D : Nat} {b U P R c k s : Int}

def numer (M a d : Nat) (b P R : Int) :=
  rnd ((M:Int)*a*P) d*b*d-(M:Int)*a*R

theorem error_id (e : b*v=U+(M:Int)*s) :
    (c*b*d-(M:Int)*a*R)*v-k*((M*d:Nat):Int) =
      (M:Int)*((a:Int)*(P*U-R*v)-(k-c*s)*d)+(c*d-(M:Int)*a*P)*U := by
  rw [Int.ofNat_mul, Int.sub_mul, Int.mul_right_comm (c*b) (d:Int) (v:Int), Int.mul_assoc c b, e, Int.mul_add,Int.add_mul]
  simp only [Int.mul_sub,Int.sub_mul]
  rw [show (M:Int)*(a*(P*U))=(M:Int)*a*P*U by ac_rfl,
      show (M:Int)*(a*(R*v))=(M:Int)*a*R*v by ac_rfl,
      show (M:Int)*(k*d)=k*((M:Int)*d) by ac_rfl,
      show (M:Int)*(c*s*d)=c*((M:Int)*s)*d by ac_rfl,
      show c*d*U=c*U*d by ac_rfl]
  omega

-- Multiply the whole modular equation by d BEFORE dropping the integer.
theorem deviation (pM : 0<M) (pd : 0<d) (tiny : Q*U.natAbs<M)
    (e : b*v=U+(M:Int)*s) :
    let T:=numer M a d b P R
    2*Q*(M*fold (a*(P*U-R*v).natAbs) d) <
      2*Q*fold (residue T (M*d)*v) (M*d)+M*d := by
  let c:=rnd ((M:Int)*a*P) d
  let T:=numer M a d b P R
  let E:=c*d-(M:Int)*a*P
  have sm : 2*Q*(E*U).natAbs<M*d := by
    rw [Int.natAbs_mul,show 2*Q*(E.natAbs*U.natAbs)=Q*U.natAbs*(2*E.natAbs) by ac_rfl]
    exact Nat.mul_lt_mul_of_lt_of_le tiny (rnd_error _ pd) pd
  obtain ⟨k,h⟩:=read_nearest T (Nat.mul_pos pM pd) v
  let J:=(a:Int)*(P*U-R*v)-(k-c*s)*d
  have eq:(M:Int)*J=T*v-k*((M*d:Nat):Int)-E*U:=by
    have f:=error_id (P:=P) (R:=R) (a:=a) (c:=c) (k:=k) (d:=d) e
    change T*v-k*((M*d:Nat):Int)=(M:Int)*J+E*U at f
    omega
  have f:=Int.natAbs_sub_le (T*v-k*((M*d:Nat):Int)) (E*U)
  rw [←eq,Int.natAbs_mul,Int.natAbs_ofNat,h] at f
  have g:=Nat.mul_le_mul_left M (signed_lower a pd (P*U-R*v) (k-c*s))
  have z:=Nat.mul_le_mul_left (2*Q) (Nat.le_trans g f)
  rw [Nat.mul_add] at z
  exact Nat.lt_of_le_of_lt z (Nat.add_lt_add_left sm _)

theorem transfer (pm : 0<m) (child : D≤m*Y) (near : 2*Q*Y<2*Q*F+D) :
    2*Q*D < m*(2*Q*F+D) := by
  have e:=Nat.mul_le_mul_left (2*Q) child
  rw [Nat.mul_left_comm] at e
  exact Nat.lt_of_le_of_lt e (Nat.mul_lt_mul_of_pos_left near pm)

theorem strict (pq : m*(m+1)≤2*Q) (gap : 2*Q*D<m*(2*Q*F+D)) :
    D<(m+1)*F := by
  by_cases h:D<(m+1)*F
  · exact h
  have b:=Nat.mul_le_mul_left (2*Q) (Nat.le_of_not_gt h)
  have f:=Nat.mul_le_mul_right D pq
  have t:=Nat.mul_lt_mul_of_pos_left gap (Nat.succ_pos m)
  rw [show (m+1)*(2*Q*D)=2*Q*D+m*(2*Q*D) by
        rw [Nat.add_mul,Nat.one_mul,Nat.add_comm]] at t
  have g:=Nat.mul_le_mul_left m b
  rw [Nat.mul_add m,Nat.mul_add (m+1),
      show (m+1)*(m*(2*Q*F))=m*(2*Q*((m+1)*F)) by ac_rfl,
      show (m+1)*(m*D)=m*(m+1)*D by ac_rfl] at t
  omega

theorem fullMargin (child : D≤m*Y)
    (near : 2*(m*(m+1))*Y<2*(m*(m+1))*F+D) :
    (2*m+1)*D < 2*(m*(m+1))*F := by
  have e:=Nat.mul_le_mul_left (2*(m+1)) child
  rw [show 2*(m+1)*(m*Y)=2*(m*(m+1))*Y by ac_rfl,
      Nat.mul_add 2 m 1,Nat.add_mul,Nat.mul_one] at e
  rw [Nat.add_mul, Nat.one_mul]
  omega

#print axioms GateB.error_id
#print axioms GateB.deviation
#print axioms GateB.transfer
#print axioms GateB.strict
#print axioms GateB.fullMargin
end GateB
