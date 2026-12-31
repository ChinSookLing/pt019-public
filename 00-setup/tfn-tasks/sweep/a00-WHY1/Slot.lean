import Rank
namespace Direct
variable {N p w t r j R : Nat}

def D (N p : Nat) := N*(p-1)+p
def A (p : Nat) := 2*p*(p-1)
def right (N p R r : Nat) := (N*r+p)*R
def width (p R : Nat) := 2*p*R
def Hit (N p w R j t r : Nat) : Prop :=
  0<r ∧ p ∣ r+j*w ∧ t<right N p R r ∧ right N p R r < t+width p R
def slot (N p w R j t r : Nat) :=
  width p R * rank p w r j + t - right N p R r

theorem maxrank (hp : 0<p) (hn : p≤N) :
    D N p * rank p w r j ≤ (p-1)*(N*r+p) := by
  have a := Nat.div_add_mod r p
  have b := Nat.mod_lt r hp
  have div := Nat.div_le_self r p
  have m : r-r/p ≤ (p-1)*(r/p+1) := by
    rw [Nat.mul_sub_right_distrib,Nat.one_mul,Nat.mul_add,Nat.mul_one]
    omega
  have x := Nat.mul_le_mul_left p m
  rw [Nat.mul_left_comm p,Nat.mul_add,Nat.mul_one,Nat.mul_add] at x
  have h := Nat.mul_le_mul_right (r/p) hn
  have e := Nat.mul_le_mul_left (p-1) h
  have z : D N p * (r-r/p) ≤ (p-1)*(N*r+p) := by
    unfold D
    rw [Nat.add_mul,Nat.mul_comm N (p-1),Nat.mul_assoc (p-1),Nat.mul_sub_left_distrib N,
      Nat.mul_sub_left_distrib (p-1), Nat.mul_add (p-1) (N*r)]
    have l := Nat.mul_le_mul_left (p-1) (Nat.mul_le_mul_left N div)
    omega
  exact Nat.le_trans (Nat.mul_le_mul_left _ (Nat.sub_le _ _)) z

theorem pay (hp : 0<p) (hn : 2*p ≤ N) (h : Hit N p w R j t r) :
    D N p * slot N p w R j t r ≤ A p*t := by
  have la : A p ≤ D N p := by
    have := Nat.mul_le_mul_right (p-1) hn
    unfold A D
    omega
  have z : D N p * (width p R * rank p w r j) ≤ A p * right N p R r := by
    rw [Nat.mul_left_comm]
    apply Nat.le_trans (Nat.mul_le_mul_left (width p R) (maxrank hp (by omega)))
    unfold width A right
    apply Nat.le_of_eq
    simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
  have u := Nat.mul_le_mul_right (right N p R r - t) la
  rw [Nat.mul_sub_left_distrib, Nat.mul_sub_left_distrib] at u
  have h1 := h.2.2.1
  have h2 := Nat.mul_le_mul_left (A p) (Nat.le_of_lt h1)
  have h3 := Nat.mul_le_mul_left (D N p) (Nat.le_of_lt h1)
  unfold slot
  rw [Nat.mul_sub_left_distrib, Nat.mul_add]
  omega

theorem slot_range (hp : 0<p) (pj : 0<j) (jp : j<p) (h : Hit N p w R j t r) :
    width p R*(rank p w r j-1) < slot N p w R j t r ∧
    slot N p w R j t r < width p R*rank p w r j := by
  obtain ⟨r0,d,z,l⟩ := h
  have a := rank_sep hp pj jp d (Nat.dvd_zero _) r0
  have b := Nat.mul_le_mul_left (width p R) (show 1≤rank p w r j by omega)
  rw [Nat.mul_one] at b
  unfold slot
  rw [Nat.mul_sub_left_distrib,Nat.mul_one]
  omega

theorem slot_inj {s k u : Nat} (hp : 0<p) (pj : 0<j) (jp : j<p) (pk : 0<k) (kp : k<p)
    (h : Hit N p w R j t r) (f : Hit N p w R k u s)
    (eq : slot N p w R j t r=slot N p w R k u s) : j=k ∧ t=u := by
  obtain ⟨a,b⟩ := slot_range hp pj jp h
  obtain ⟨c,d⟩ := slot_range hp pk kp f
  have same : rank p w r j=rank p w s k := by
    rcases Nat.lt_trichotomy (rank p w r j) (rank p w s k) with z|z|z
    · have := Nat.mul_le_mul_left (width p R) (show rank p w r j ≤ rank p w s k-1 by omega)
      omega
    · exact z
    · have := Nat.mul_le_mul_left (width p R) (show rank p w s k ≤ rank p w r j-1 by omega)
      omega
  obtain ⟨rfl,rfl⟩ := rank_inj h.1 hp pj jp pk kp h.2.1 f.2.1 same
  unfold slot at a c eq
  exact ⟨rfl, by omega⟩
end Direct
#print axioms Direct.maxrank
#print axioms Direct.pay
#print axioms Direct.slot_range
#print axioms Direct.slot_inj
