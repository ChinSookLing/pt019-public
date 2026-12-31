import Attach
namespace Free
variable {N D P R w a b : Nat}

theorem drift (sep : 2*R≤P) (e : D=P*w) (le : a≤b) :
    let C := 2*R-1
    let inc := (↑D:Int)*(↑(meter P R b) - ↑(meter P R a))
    inc ≤ ↑(C*w*(b-a)+C*D) ∧ ↑(C*w*(b-a)) ≤ inc+↑(C*D) := by
  let C := 2*R-1
  have sz : C≤P := by unfold C;omega
  have k := offset sz (a+(R-1))
  have j := offset sz (b+(R-1))
  have eq : C*(b+(R-1))=C*(a+(R-1))+C*(b-a) := by
    rw [← Nat.mul_add,show a+(R-1)+(b-a)=b+(R-1) by omega]
  rw [eq] at j
  have x := Nat.mul_le_mul_left w
    (show P*tally P C (b+(R-1))≤P*tally P C (a+(R-1))+C*(b-a)+C*P by omega)
  have y := Nat.mul_le_mul_left w
    (show P*tally P C (a+(R-1))+C*(b-a)≤P*tally P C (b+(R-1))+C*P by omega)
  simp only [Nat.mul_add w,← Nat.mul_assoc w,Nat.mul_comm w P,Nat.mul_comm w C,← e,
    Nat.mul_assoc C w P,Nat.mul_comm w P] at x y
  dsimp only
  rw [Int.mul_sub,← Int.ofNat_mul,← Int.ofNat_mul]
  unfold meter
  unfold C at x y
  omega

def allowance (N D K : Nat) (u : Line) : Int :=
  let C := 2*u.r-1
  (↑(C*u.w*K+C*D):Int) +
    (if u.t=0 then (0:Int) else (↑(C*D):Int) - (↑(C*(D/(N*u.t))*K):Int))

theorem charge_bound (pn : 2≤N) {u : Line} {us : List Line}
    (val : Valid N D (u::us)) (per : u.t=0 ∨ N*u.t∣D) (le : a≤b) :
    (↑D:Int)*(charge N u b - charge N u a) ≤ allowance N D (b-a) u := by
  have x := (drift (sep_period pn u.r) val.2.2.2.1 le).1
  unfold charge allowance
  by_cases ht : u.t=0
  · simp only [if_pos ht,Int.sub_zero,Int.add_zero]
    exact x
  have pt : 0<u.t := by omega
  have d := (val.2.2.2.2.resolve_left ht).2.1
  have sep := Nat.le_trans (sep_period pn u.r)
    (Nat.mul_le_mul_left N (Nat.le_of_dvd pt d))
  have eq : D=N*u.t*(D/(N*u.t)) := (Nat.mul_div_cancel' (per.resolve_left ht)).symm
  have y := (drift sep eq le).2
  simp only [if_neg ht,Int.mul_sub] at x y ⊢
  omega

def limit (N D K : Nat) (us : List Line) : Int :=
  (us.map (allowance N D K)).sum

theorem net (pn : 2≤N) {us : List Line} (val : Valid N D us)
    (per : ∀ u ∈ us, u.t=0 ∨ N*u.t∣D) (le : a≤b) :
    (↑D:Int)*(bill N us b - bill N us a) ≤ limit N D (b-a) us := by
  induction us with
  | nil => simp [bill,limit]
  | cons u us ih =>
    have x := charge_bound pn val (per u (by simp)) le
    have y := ih val.1 (fun v h => per v (by simp [h]))
    have eb (z) : bill N (u::us) z = charge N u z + bill N us z := by simp [bill]
    have el : limit N D (b-a) (u::us) = allowance N D (b-a) u + limit N D (b-a) us := by
      simp [limit]
    rw [eb,eb,el,Int.mul_sub,Int.mul_add,Int.mul_add]
    rw [Int.mul_sub] at x y
    omega

theorem room_net (pn : 2≤N) {us : List Line} (val : Valid N D us)
    (per : ∀ u ∈ us, u.t=0 ∨ N*u.t∣D) (le : a≤b)
    (cap : limit N D (b-a) us < ↑(D*(b-a))) : spare (bill N us) a b := by
  have x := net pn val per le
  unfold spare
  apply Classical.byContradiction
  intro bad
  have lo : (↑(b-a):Int) ≤ bill N us b-bill N us a := by omega
  have e := Int.mul_le_mul_of_nonneg_left lo (Int.ofNat_nonneg D)
  rw [← Int.ofNat_mul] at e
  omega
end Free
#print axioms Free.drift
#print axioms Free.charge_bound
#print axioms Free.net
#print axioms Free.room_net
