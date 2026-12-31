import Limits
namespace Free
open ZBridge
variable {N D R P C w : Nat}

def tally (P C y : Nat) := C * (y / P) + min C (y % P)
def meter (P R x : Nat) := tally P (2*R-1) (x+(R-1))

theorem tick (pc : C<P) (y : Nat) :
    tally P C (y+1) = tally P C y + (if y%P < C then 1 else 0) := by
  have pp : 0<P := by omega
  have m := Nat.mod_lt y pp
  have e : y+1=y%P+1+P*(y/P) := by have := Nat.mod_add_div y P; omega
  unfold tally
  rw [e,Nat.add_mul_div_left _ _ pp,Nat.add_mul_mod_self_left]
  by_cases h : y%P+1<P
  · rw [Nat.div_eq_of_lt h,Nat.zero_add,Nat.mod_eq_of_lt h]
    split <;> omega
  · rw [show y%P+1=P by omega,Nat.mod_self,Nat.div_self pp,Nat.mul_add,Nat.mul_one]
    split <;> omega

theorem turn (pr : 0<R) (sep : 2*R≤P) (x : Nat) :
    (x+(R-1))%P < 2*R-1 ↔ min (x%P) (P-x%P) < R := by
  rw [← Nat.mod_add_mod]
  have h := Nat.mod_lt x (show 0<P by omega)
  by_cases a : x%P+(R-1)<P
  · rw [Nat.mod_eq_of_lt a]; omega
  · rw [Nat.mod_eq_sub_mod (by omega : x%P+(R-1)≥P),Nat.mod_eq_of_lt (by omega)]
    omega

theorem pulse (pr : 0<R) (sep : 2*R≤P) (x : Nat) :
    meter P R (x+1) = meter P R x +
      (if min (x%P) (P-x%P) < R then 1 else 0) := by
  unfold meter
  rw [show x+1+(R-1)=x+(R-1)+1 by omega,tick (by omega : 2*R-1<P)]
  simp only [turn pr sep]

theorem scaled (pn : 0<N) (pw : 0<w) (eq : D=N*R*w) (x : Nat) :
    ok N w x D ↔ R ≤ min (x%(N*R)) (N*R-x%(N*R)) := by
  subst D
  unfold ok
  rw [Nat.mul_mod_mul_right,← Nat.mul_sub_right_distrib]
  have e (a b : Nat) : min (a*w) (b*w) = min a b * w := by
    by_cases l : a≤b
    · rw [Nat.min_eq_left (Nat.mul_le_mul_right w l),Nat.min_eq_left l]
    · have k : b≤a := by omega
      rw [Nat.min_eq_right (Nat.mul_le_mul_right w k),Nat.min_eq_right k]
  rw [e,Nat.mul_assoc]
  constructor
  · intro h
    have z := Nat.le_of_mul_le_mul_left h pn
    rw [Nat.mul_comm R w,Nat.mul_comm _ w] at z
    exact Nat.le_of_mul_le_mul_left z pw
  · intro h
    exact Nat.mul_le_mul_left N (Nat.mul_le_mul_right w h)

theorem sep_period (pn : 2≤N) (R : Nat) : 2*R≤N*R :=
  Nat.mul_le_mul_right R pn

theorem speed_tick (pn : 2≤N) (pw : 0<w) (pr : 0<R) (eq : D=N*R*w) (x : Nat) :
    meter (N*R) R x ≤ meter (N*R) R (x+1) ∧
    (meter (N*R) R (x+1) = meter (N*R) R x ↔ ok N w x D) := by
  rw [pulse pr (sep_period pn R),scaled (by omega) pw eq]
  split <;> omega
end Free
#print axioms Free.tick
#print axioms Free.turn
#print axioms Free.pulse
#print axioms Free.scaled
#print axioms Free.sep_period
#print axioms Free.speed_tick
