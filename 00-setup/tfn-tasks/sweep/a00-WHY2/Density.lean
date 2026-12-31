import Band
namespace Free
variable {P C N R a b D : Nat}

theorem offset (h : C≤P) (x : Nat) :
    C*x ≤ P*tally P C x ∧ P*tally P C x ≤ C*x + C*P := by
  have e : C*x=C*(x%P)+P*(C*(x/P)) := by
    rw [Nat.mul_left_comm P C,← Nat.mul_add,Nat.mod_add_div]
  unfold tally
  rw [e,Nat.mul_add P]
  have m : C*(x%P) ≤ P*min C (x%P) := by
    by_cases p : 0<P
    · by_cases l : C≤x%P
      · rw [Nat.min_eq_left l,Nat.mul_comm P]
        exact Nat.mul_le_mul_left _ (Nat.le_of_lt (Nat.mod_lt x p))
      · rw [Nat.min_eq_right (by omega)]
        exact Nat.mul_le_mul_right _ h
    · rw [show C=0 by omega,Nat.zero_mul]; omega
  have t := Nat.mul_le_mul_left P (Nat.min_le_left C (x%P))
  rw [Nat.mul_comm P C] at t
  omega

theorem upper (pn : 2≤N) (pr : 0<R) (le : a≤b) :
    N*meter (N*R) R b ≤ N*meter (N*R) R a + 2*(b-a) + 2*(N*R) := by
  have sz := sep_period pn R
  let P := N*R
  let C := 2*R-1
  have small : C≤P := by unfold C P;omega
  have l := (offset small (a+(R-1))).1
  have h := (offset small (b+(R-1))).2
  have e : C*(b+(R-1))=C*(a+(R-1))+C*(b-a) := by
    rw [← Nat.mul_add,show a+(R-1)+(b-a)=b+(R-1) by omega]
  rw [e] at h
  have k : C≤R*2 := by unfold C;omega
  have v := Nat.mul_le_mul_right (b-a) k
  have u := Nat.mul_le_mul_right P k
  rw [Nat.mul_assoc] at v u
  apply Nat.le_of_mul_le_mul_left _ pr
  unfold meter
  rw [Nat.mul_add R,Nat.mul_add R,← Nat.mul_assoc R N,← Nat.mul_assoc R N,Nat.mul_comm R N]
  unfold P C at *
  omega

def load (us : List Line) : Nat := (us.map fun u => u.r).sum

theorem plain_bound (pn : 2≤N) {us : List Line} (h : Valid N D us) (le : a≤b) :
    (↑N:Int)*bill N us b ≤ (↑N:Int)*bill N us a +
      ↑(2*(b-a)*us.length + 2*(N*load us)) := by
  induction us with
  | nil => simp [bill,load]
  | cons u us ih =>
    have z := ih h.1
    have up := upper pn h.2.2.1 le
    have cost : charge N u b - charge N u a ≤
        (meter (N*u.r) u.r b : Int) - ↑(meter (N*u.r) u.r a) := by
      unfold charge
      by_cases ht : u.t=0
      · simp [ht]
      have pr := h.2.2.1
      have d := (h.2.2.2.2.resolve_left ht).2.1
      have sep := Nat.le_trans (sep_period pn u.r)
        (Nat.mul_le_mul_left N (Nat.le_of_dvd (by omega : 0<u.t) d))
      have mono : meter (N*u.t) u.r a ≤ meter (N*u.t) u.r b := by
        clear z up ih
        induction le with
        | refl => exact Nat.le_refl _
        | @step y l rec =>
          rw [pulse pr sep];omega
      simp only [if_neg ht]
      omega
    have c := Int.mul_le_mul_of_nonneg_left cost (Int.ofNat_nonneg N)
    rw [Int.mul_sub,Int.mul_sub,← Int.ofNat_mul,← Int.ofNat_mul] at c
    have eb (y) : bill N (u::us) y = charge N u y + bill N us y := by simp [bill]
    rw [eb,eb,Int.mul_add,Int.mul_add,List.length_cons,Nat.mul_succ,
      show load (u::us)=u.r+load us by simp [load],Nat.mul_add N,Nat.mul_add 2]
    omega

theorem room_density (pn : 2≤N) {us : List Line} (h : Valid N D us) (le : a≤b)
    (budget : 2*(b-a)*us.length + 2*(N*load us) < N*(b-a)) :
    spare (bill N us) a b := by
  have e := plain_bound pn h le
  unfold spare
  apply Classical.byContradiction
  intro bad
  have c := Int.mul_le_mul_of_nonneg_left (show bill N us a + (b:Int) ≤ bill N us b + (a:Int) by omega) (Int.ofNat_nonneg N)
  rw [Int.mul_add,Int.mul_add,← Int.ofNat_mul,← Int.ofNat_mul] at c
  have eq : N*(b-a)+N*a=N*b := by rw [← Nat.mul_add,Nat.sub_add_cancel le]
  omega
end Free
#print axioms Free.offset
#print axioms Free.upper
#print axioms Free.plain_bound
#print axioms Free.room_density
