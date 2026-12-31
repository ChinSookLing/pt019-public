import Meter
namespace Free
open ZBridge
variable {N D x P Q R S : Nat}

def hit (P R x : Nat) := min (x%P) (P-x%P) < R

theorem contained (pp : 0<P) (pq : 0<Q) (d : P∣Q) (rs : R≤S)
    (h : hit Q R x) : hit P S x := by
  unfold hit at *
  have b := Nat.mod_lt x pq
  have m := Nat.mod_mod_of_dvd x d
  have e := Nat.mod_le (x%Q) P
  rw [m] at e
  let z := Q-x%Q
  have a : (x+z)%Q=0 := by
    rw [← Nat.mod_add_mod,show x%Q+z=Q from Nat.add_sub_of_le (by omega),Nat.mod_self]
  have c : (x%P+z)%P=0 := by rw [Nat.mod_add_mod,← Nat.mod_mod_of_dvd (x+z) d,a,Nat.zero_mod]
  by_cases l : x%P+z<P
  · rw [Nat.mod_eq_of_lt l] at c
    omega
  · unfold z at l
    omega

structure Line where
  w : Nat
  r : Nat
  t : Nat

def Valid (N D : Nat) : List Line → Prop
  | [] => True
  | u::us => Valid N D us ∧ 0<u.w ∧ 0<u.r ∧ D=N*u.r*u.w ∧
    (u.t=0 ∨ (0<u.t ∧ u.r∣u.t ∧ ∃ v ∈ us, v.r∣u.t ∧ u.r≤v.r))

def charge (N : Nat) (u : Line) (x : Nat) : Int :=
  (meter (N*u.r) u.r x : Int) -
    (if u.t=0 then (0:Int) else ↑(meter (N*u.t) u.r x))

def bill (N : Nat) (us : List Line) (x : Nat) : Int :=
  (us.map fun u => charge N u x).sum

def Good (N D : Nat) (us : List Line) (x : Nat) :=
  ∀ u ∈ us, ok N u.w x D

theorem cancel (pn : 2≤N) {u : Line} {us : List Line} (h : Valid N D (u::us))
    (x : Nat) : charge N u x ≤ charge N u (x+1) ∧
    (Good N D us x → (charge N u (x+1) = charge N u x ↔ ok N u.w x D)) := by
  obtain ⟨val,pw,pr,eq,cr⟩ := h
  have z := speed_tick pn pw pr eq x
  unfold charge
  rcases cr with none|⟨pt,d,v,mem,e,hv⟩
  · simp only [if_pos none]
    exact ⟨by omega, fun _ => by rw [← z.2]; omega⟩
  have pp : 0<N*u.r := Nat.mul_pos (by omega) pr
  have pq : 0<N*u.t := Nat.mul_pos (by omega) pt
  have sep : 2*u.r≤N*u.t :=
    Nat.le_trans (sep_period pn _) (Nat.mul_le_mul_left N (Nat.le_of_dvd pt d))
  simp only [if_neg (show u.t ≠ 0 by omega),pulse pr sep]
  by_cases hitq : hit (N*u.t) u.r x
  · have m := contained pp pq (Nat.mul_dvd_mul_left N d) (Nat.le_refl _) hitq
    have n : ¬ok N u.w x D := by
      rw [scaled (by omega) pw eq]
      exact Nat.not_le_of_gt m
    have hh := hitq
    unfold hit at hh
    rw [if_pos hh]
    constructor
    · have ne := mt z.2.mp n
      omega
    intro good
    have a : ∀ v ∈ us, 0<v.r ∧ 0<v.w ∧ D=N*v.r*v.w := by
      clear good mem
      induction us with
      | nil => simp
      | cons l ls ih =>
        obtain ⟨vl,w,r,b,_⟩ := val
        intro y hy
        rcases List.mem_cons.mp hy with rfl|hy
        · exact ⟨r,w,b⟩
        · exact ih vl _ hy
    obtain ⟨r,w,b⟩ := a _ mem
    have t := contained (Nat.mul_pos (by omega : 0<N) r) pq (Nat.mul_dvd_mul_left N e) hv hitq
    exact False.elim ((Nat.not_le_of_gt t) ((scaled (by omega) w b x).mp (good v mem)))
  · unfold hit at hitq
    rw [if_neg hitq,Nat.add_zero]
    exact ⟨by omega, fun _ => by rw [← z.2]; omega⟩

theorem account (pn : 2≤N) {us : List Line} (h : Valid N D us) (x : Nat) :
    bill N us x ≤ bill N us (x+1) ∧ (bill N us (x+1) = bill N us x ↔ Good N D us x) := by
  induction us with
  | nil => simp [bill,Good]
  | cons u us ih =>
    have a := cancel pn h x
    have k := ih h.1
    have eg : Good N D (u::us) x ↔ ok N u.w x D ∧ Good N D us x := by simp [Good]
    have eb (y) : bill N (u::us) y = charge N u y + bill N us y := by simp [bill]
    rw [eb,eb,eg]
    refine ⟨by omega, ?_, ?_⟩
    · intro eq
      have b := k.2.mp (by omega)
      exact ⟨(a.2 b).mp (by omega),b⟩
    · rintro ⟨l,r⟩
      rw [k.2.mpr r,(a.2 r).mpr l]
end Free
#print axioms Free.contained
#print axioms Free.cancel
#print axioms Free.account
