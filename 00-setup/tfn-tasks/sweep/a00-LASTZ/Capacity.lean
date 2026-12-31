import Count
namespace Cross
open Direct
variable {N p w j r k s R t : Nat}
def pos (p w j : Nat) := (j * Nat.gcd p w) / p
def idx (p w r j : Nat) := r - pos p w j
def code (N p w R j t r : Nat) :=
  width p R * idx p w r j + t - right N p R r

theorem sep (hp : 0<p) (jp : j<p)
    (d : p ∣ r+j*w) (ds : Nat.gcd p w ∣ s) (sr : s<r) :
    s < idx p w r j := by
  let g := Nat.gcd p w
  have gp : 0<g := Nat.gcd_pos_of_pos_left _ hp
  have dr : g ∣ r := step_dvd d
  have wide := Nat.le_of_dvd (by omega : 0<r-s) (Nat.dvd_sub (by omega) dr ds)
  have o : pos p w j < g := by
    unfold pos
    rw [Nat.div_lt_iff_lt_mul hp, Nat.mul_comm g p]
    exact Nat.mul_lt_mul_of_pos_right jp gp
  unfold idx
  omega

theorem idx_inj (rr : 0<r) (hp : 0<p) (jp : j<p) (kp : k<p)
    (d : p ∣ r+j*w) (e : p ∣ s+k*w)
    (same : idx p w r j=idx p w s k) : r=s ∧ j=k := by
  have eq : r=s := by
    rcases Nat.lt_trichotomy r s with m|m|m
    · have a := sep hp kp e (step_dvd d) m
      unfold idx at same a
      omega
    · exact m
    · have a := sep hp jp d (step_dvd e) m
      unfold idx at same a
      omega
  subst s
  have a := sep hp jp d (Nat.dvd_zero _) rr
  unfold idx at a same
  have offeq : pos p w j=pos p w k := by omega
  have ord : ∀ x y, x<y → p ∣ r+x*w → p ∣ r+y*w → pos p w x < pos p w y := by
    intro x y xy xh yh
    have sum : r+x*w+(y-x)*w=r+y*w := by
      rw [Nat.add_assoc, ← Nat.add_mul, Nat.add_sub_of_le (by omega)]
    have z := cancel_to_gcd ((Nat.dvd_add_iff_right xh).mpr (sum.symm ▸ yh : p ∣ r+x*w+(y-x)*w))
    let g := Nat.gcd p w
    have gp : 0<g := Nat.gcd_pos_of_pos_left _ hp
    have le := Nat.le_of_dvd (Nat.mul_pos (by omega : 0<y-x) gp) z
    have o : y*g=x*g+(y-x)*g := by rw [← Nat.add_mul, Nat.add_sub_of_le (by omega)]
    unfold pos
    apply Nat.lt_of_succ_le
    apply (Nat.le_div_iff_mul_le hp).mpr
    rw [Nat.succ_mul]
    have h := Nat.div_mul_le_self (x*g) p
    change (x*g/p)*p+p ≤ y*g
    omega
  exact ⟨rfl,by
    rcases Nat.lt_trichotomy j k with h|h|h
    · have := ord j k h d e; omega
    · exact h
    · have := ord k j h e d; omega⟩

theorem linear {m b a : Nat} (lim : a≤2*N) (l : m≤t+b) (u : t≤m+b) :
    a*m + N*t ≤ a*t + N*(m+b) := by
  rw [Nat.mul_add]
  by_cases c : a≤N
  · have h := Nat.mul_le_mul_left (N-a) u
    rw [Nat.mul_add,Nat.mul_sub_right_distrib,Nat.mul_sub_right_distrib,
      Nat.mul_sub_right_distrib] at h
    have := Nat.mul_le_mul_right t c
    have := Nat.mul_le_mul_right m c
    omega
  · have h := Nat.mul_le_mul_left (a-N) l
    rw [Nat.mul_add] at h
    have z := Nat.mul_le_mul_right b (show a-N≤N by omega)
    rw [Nat.mul_sub_right_distrib,Nat.mul_sub_right_distrib] at h
    have := Nat.mul_le_mul_right m (show N≤a by omega)
    have := Nat.mul_le_mul_right t (show N≤a by omega)
    omega

theorem pay (hn : p≤N) (h : Hit N p w R j t r) :
    N * code N p w R j t r ≤ 2*p*t := by
  have u := h.2.2.1
  have l := h.2.2.2
  unfold right at u l
  unfold width at l
  rw [Nat.add_mul] at u l
  rw [Nat.mul_assoc 2 p R] at l
  have a := linear (N:=N) (a:=2*p) (m:=N*r*R) (b:=p*R) (t:=t)
    (by omega) (by omega) (by omega)
  have z := Nat.mul_le_mul_left N (Nat.mul_le_mul_left (width p R)
    (show idx p w r j≤r by unfold idx; omega))
  have b : N * (width p R*r) = 2*p*(N*r*R) := by
    unfold width
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  rw [b] at z
  unfold code right
  rw [Nat.mul_sub_left_distrib,Nat.mul_add,Nat.add_mul]
  omega

theorem code_range (hp : 0<p) (jp : j<p) (h : Hit N p w R j t r) :
    width p R*(idx p w r j-1) < code N p w R j t r ∧
    code N p w R j t r < width p R*idx p w r j := by
  obtain ⟨r0,d,z,l⟩ := h
  have a := sep hp jp d (Nat.dvd_zero _) r0
  have b := Nat.mul_le_mul_left (width p R) (show 1≤idx p w r j by omega)
  rw [Nat.mul_one] at b
  unfold code
  rw [Nat.mul_sub_left_distrib,Nat.mul_one]
  omega

theorem code_inj {s k u : Nat} (hp : 0<p) (jp : j<p) (kp : k<p)
    (h : Hit N p w R j t r) (f : Hit N p w R k u s)
    (eq : code N p w R j t r=code N p w R k u s) : j=k ∧ t=u := by
  obtain ⟨a,b⟩ := code_range hp jp h
  obtain ⟨c,d⟩ := code_range hp kp f
  have same : idx p w r j=idx p w s k := by
    rcases Nat.lt_trichotomy (idx p w r j) (idx p w s k) with z|z|z
    · have := Nat.mul_le_mul_left (width p R) (show idx p w r j ≤ idx p w s k-1 by omega)
      omega
    · exact z
    · have := Nat.mul_le_mul_left (width p R) (show idx p w s k ≤ idx p w r j-1 by omega)
      omega
  obtain ⟨rfl,rfl⟩ := idx_inj h.1 hp jp kp h.2.1 f.2.1 same
  unfold code at a c eq
  exact ⟨rfl, by omega⟩
end Cross
#print axioms Cross.sep
#print axioms Cross.idx_inj
#print axioms Cross.linear
#print axioms Cross.pay
#print axioms Cross.code_range
#print axioms Cross.code_inj
