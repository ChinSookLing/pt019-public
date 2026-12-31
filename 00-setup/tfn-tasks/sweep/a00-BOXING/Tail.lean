import Barrier
namespace Boxing
variable {u v A B : Nat}

-- Cross the two possible extremal maps, including the weaker ones.
theorem exact_step (pA : 0 < A) (pB : 0 < B)
    (e : Link 1 u v A B) (real : A*u < B*v) :
    (B*v-1)/A = u ∧ B*v/A = u ∧ A*u/B+1 = v ∧ (A*u+B-1)/B = v := by
  obtain ⟨l,r⟩ := e
  rw [Nat.one_mul, Nat.one_mul] at l r
  have a : A*(u+1) = A*u+A := Nat.mul_succ _ _
  have t : B*(v+1) = B*v+B := Nat.mul_succ _ _
  have U1 : u ≤ (B*v-1)/A := by
    rw [Nat.le_div_iff_mul_le pA, Nat.mul_comm u]
    omega
  have U2 : B*v/A < u+1 := by
    rw [Nat.div_lt_iff_lt_mul pA, Nat.mul_comm (u+1)]
    omega
  have U3 : (B*v-1)/A < u+1 := by
    rw [Nat.div_lt_iff_lt_mul pA, Nat.mul_comm (u+1)]
    omega
  have U4 : u ≤ B*v/A := by
    rw [Nat.le_div_iff_mul_le pA, Nat.mul_comm u]
    omega
  have V1 : A*u/B < v := by
    rw [Nat.div_lt_iff_lt_mul pB, Nat.mul_comm v]
    omega
  have V2 : v-1 ≤ A*u/B := by
    rw [Nat.le_div_iff_mul_le pB, Nat.sub_one_mul, Nat.mul_comm v B]
    omega
  have V3 : v ≤ (A*u+B-1)/B := by
    rw [Nat.le_div_iff_mul_le pB, Nat.mul_comm v]
    omega
  have V4 : (A*u+B-1)/B < v+1 := by
    rw [Nat.div_lt_iff_lt_mul pB, Nat.mul_comm (v+1)]
    omega
  omega

-- When the centre of the new turn is at least 1/N the backward
-- uncertainty is at most one; no claim that both candidates occur.
theorem two_step (pA : 0 < A) (bound : B*v ≤ A*u+2*A)
    (real : A*u < B*v) : u ≤ (B*v-1)/A ∧ (B*v-1)/A ≤ u+1 := by
  have t : (B*v-1)/A < u+2 := by
    rw [Nat.div_lt_iff_lt_mul pA, Nat.mul_comm (u+2), Nat.mul_add]
    rw [Nat.mul_comm A 2]
    omega
  rw [Nat.le_div_iff_mul_le pA, Nat.mul_comm u]
  omega

theorem exact_back (pA : 0 < A) (small : B*v ≤ A*u + A)
    (real : A*u < B*v) : (B*v-1)/A=u := by
  have t : (B*v-1)/A < u+1 := by
    rw [Nat.div_lt_iff_lt_mul pA, Nat.mul_comm (u+1), Nat.mul_succ]
    omega
  apply Nat.le_antisymm (by omega)
  rw [Nat.le_div_iff_mul_le pA, Nat.mul_comm u]
  omega

-- Use the arrival centre only. For N*l >= 2*v the slack is at most
-- 2*v-1 <= N*l-1. The analogous 1/N step needs strict N*l > v.
theorem arrive {N l : Nat} (pv : 0 < v) (late : 2*v ≤ N*l)
    (left : B*v < (N*l-1)*u+2*v) (real : (N*l-1)*u < B*v) :
    (B*v-1)/(N*l-1)=u :=
  exact_back (by omega) (by omega) real

theorem arrive_two {N l : Nat} (pv : 0 < v) (mid : v < N*l)
    (left : B*v < (N*l-1)*u+2*v) (real : (N*l-1)*u < B*v) :
    u ≤ (B*v-1)/(N*l-1) ∧ (B*v-1)/(N*l-1) ≤ u+1 :=
  two_step (by omega) (by omega) real

end Boxing
#print axioms Boxing.exact_step
#print axioms Boxing.two_step
#print axioms Boxing.exact_back
#print axioms Boxing.arrive
#print axioms Boxing.arrive_two
