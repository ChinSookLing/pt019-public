import Back
namespace Cross
open Direct Chain ZBridge
variable {N p q m g w a R C T : Nat}

-- A repeated representative forces the lower denominator into the first case.
theorem repeated (pp : 0<p) (pq : p<q) (qn : q≤N) (pm : 0<m)
    (dv : q ∣ m*p) : 2≤m ∧ N ≤ m*(N-p) := by
  have mq := Nat.mul_le_mul_left m (show q≤N by omega)
  have pos := Nat.mul_pos pm pp
  have z := Nat.le_of_dvd pos dv
  have d := Nat.dvd_sub (Nat.mul_le_mul_left m (Nat.le_of_lt pq))
    (Nat.dvd_mul_left q m) dv
  have s := Nat.mul_lt_mul_of_pos_left pq pm
  have l := Nat.le_of_dvd (by omega : 0<m*q-m*p) d
  have mm : 2≤m := by
    by_cases u : m=1
    · rw [u,Nat.one_mul] at z; omega
    · omega
  have h := Nat.mul_le_mul_right (N-q) (show 1≤m by omega)
  rw [Nat.one_mul,Nat.mul_sub_left_distrib] at h
  rw [Nat.mul_sub_left_distrib]
  omega

theorem expensive {k : Nat} (nw : ¬Low N w k) (pw : 0<w) : N<w := by
  exact Nat.lt_of_not_ge (fun le => nw ⟨w,k,1,pw,le,by decide,by simp,by simp⟩)

theorem as_speed (pw : 0<w) (sc : C=w*R)
    (pay : N*R*g<T+p*R) : N*C*g < T*w+p*C := by
  · have l := Nat.mul_lt_mul_of_pos_right pay pw
    rw [Nat.add_mul] at l
    rw [sc]
    simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm] at l ⊢
    exact l

theorem owner_limit (pp : 0<p) (_pn : p≤N) (pm : 0<m) (qn : q≤N)
    (_pc : 0<C) (cap : T*N + 2*(p*C) ≤ 2*(N*C))
    (pay : N*C*Nat.gcd p (m*q) < T*(m*q)+p*C) :
    Nat.gcd p q < 2*m := by
  have div : Nat.gcd p q ∣ Nat.gcd p (m*q) := Nat.dvd_gcd
    (Nat.gcd_dvd_left p q) (Nat.dvd_trans (Nat.gcd_dvd_right p q) (Nat.dvd_mul_left _ _))
  have h := Nat.le_of_dvd (Nat.gcd_pos_of_pos_left (m*q) pp) div
  have t := Nat.mul_le_mul_left T qn
  have u := Nat.mul_le_mul_right m (show T*q+2*(p*C)≤2*(N*C) by omega)
  rw [Nat.add_mul,Nat.mul_right_comm 2 (N*C),Nat.mul_comm (2*m)] at u
  have b := Nat.mul_le_mul_left (2*(p*C)) (show 1≤m by omega)
  rw [Nat.mul_one] at b
  rw [show T*(m*q)=T*q*m by rw [Nat.mul_comm m q, Nat.mul_assoc]] at pay
  have z : N*C*Nat.gcd p (m*q)<N*C*(2*m) := by omega
  exact Nat.lt_of_le_of_lt h (Nat.lt_of_mul_lt_mul_left z)

theorem joint (hq : Nat.gcd p q < 2*m) (bound : m*(N-q)*a ≤ g*q) :
    (N-q)*Nat.gcd p q*a ≤ (2*g)*q := by
  have z := Nat.mul_le_mul_right a (Nat.mul_le_mul_left (N-q) (Nat.le_of_lt hq))
  have u := Nat.mul_le_mul_left 2 bound
  apply Nat.le_trans z
  simp only [Nat.mul_left_comm,Nat.mul_comm,Nat.mul_assoc] at u ⊢
  exact u

end Cross
#print axioms Cross.repeated
#print axioms Cross.expensive
#print axioms Cross.as_speed
#print axioms Cross.owner_limit
#print axioms Cross.joint
