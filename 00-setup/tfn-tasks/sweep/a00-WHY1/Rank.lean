import Z
namespace Direct
variable {p w j r k s : Nat}

def off (p w j : Nat) := ((j-1) * Nat.gcd p w) / p
def rank (p w r j : Nat) := r - r/p - off p w j

theorem cancel_to_gcd {x : Nat} (d : p ∣ x*w) : p ∣ x*Nat.gcd p w := by
  rw [← Nat.gcd_mul_left]
  exact Nat.dvd_gcd (Nat.dvd_mul_left _ _) d

theorem step_dvd (d : p ∣ r+j*w) : Nat.gcd p w ∣ r := by
  have a := Nat.dvd_trans (Nat.gcd_dvd_left p w) d
  exact (Nat.dvd_add_iff_left (Nat.dvd_trans (Nat.gcd_dvd_right p w)
    (Nat.dvd_mul_left w j))).mpr a

private theorem gap {a b g : Nat} (h : a < b) (x : g ∣ a) (y : g ∣ b) :
    a+g ≤ b := by
  have z := Nat.le_of_dvd (by omega : 0<b-a) (Nat.dvd_sub (by omega) y x)
  omega

private theorem monotone (hp : 0<p) {u v : Nat} (le : u≤v) :
    u-u/p ≤ v-v/p := by
  have s := Nat.mul_le_mul_left (v-u) (show 1 ≤ p by omega)
  rw [Nat.mul_one] at s
  have t : v/p < u/p+(v-u)+1 := by
    rw [Nat.div_lt_iff_lt_mul hp, Nat.add_mul, Nat.add_mul, Nat.one_mul]
    have b := Nat.mod_lt u hp
    have a := Nat.div_add_mod u p
    rw [Nat.mul_comm p] at a
    omega
  omega

theorem rank_sep (hp : 0<p) (pj : 0<j) (jp : j<p)
    (d : p ∣ r+j*w) (ds : Nat.gcd p w ∣ s) (sr : s<r) :
    s-s/p < rank p w r j := by
  let g := Nat.gcd p w
  have gp : 0<g := by
    have m := Nat.gcd_dvd_left p w
    change g ∣ p at m
    by_cases z : g=0
    · rw [z] at m; simp at m; omega
    · omega
  have dr : g ∣ r := step_dvd d
  have wide := gap sr ds dr
  have mo := monotone hp (show s≤r-g by omega)
  have o : off p w j < g := by
    unfold off
    rw [Nat.div_lt_iff_lt_mul hp, Nat.mul_comm g p]
    exact Nat.mul_lt_mul_of_pos_right (by omega) gp
  have q := Nat.div_add_mod r p
  have re := Nat.mod_lt r hp
  have u := Nat.div_add_mod (r-g) p
  have ur := Nat.mod_lt (r-g) hp
  have z : g ∣ r%p := by
    have t : g ∣ p*(r/p) := Nat.dvd_trans (Nat.gcd_dvd_left p w) (Nat.dvd_mul_right _ _)
    exact (Nat.dvd_add_iff_right t).mpr (q.symm ▸ dr : g ∣ p*(r/p)+r%p)
  have divle := Nat.div_le_self (r-g) p
  change s+g ≤ r at wide
  unfold rank
  by_cases zero : r%p=0
  · have dp := Nat.dvd_of_mod_eq_zero zero
    have dj := cancel_to_gcd ((Nat.dvd_add_iff_right dp).mpr d)
    have jg := Nat.mul_lt_mul_of_pos_right jp gp
    have up := gap jg dj (Nat.dvd_mul_right p g)
    have j1 : (j-1)*g+g=j*g := by
      rw [← Nat.succ_mul, show (j-1).succ = j by omega]
    have o2 : off p w j < g-1 := by
      unfold off
      rw [Nat.div_lt_iff_lt_mul hp,Nat.mul_sub_right_distrib g 1 p, Nat.one_mul,Nat.mul_comm g p]
      change (j-1)*g < _
      change j*g+p ≤ p*g at up
      omega
    have t := Nat.mul_le_mul_left p (show r/p ≤ (r-g)/p+1 by
      rw [← Nat.lt_succ_iff, Nat.div_lt_iff_lt_mul hp, Nat.succ_mul, Nat.succ_mul]
      have g1 : g ≤ p := Nat.le_of_dvd hp (Nat.gcd_dvd_left p w)
      rw [Nat.mul_comm ((r-g)/p)]
      omega)
    rw [Nat.mul_add, Nat.mul_one] at t
    have aux : r/p ≤ (r-g)/p+1 := Nat.le_of_mul_le_mul_left (by rw [Nat.mul_add,Nat.mul_one]; exact t) hp
    omega
  · have aux := Nat.le_of_dvd (by omega : 0<r%p) z
    have m := (Nat.le_div_iff_mul_le hp).mpr (show (r/p)*p≤r-g by rw [Nat.mul_comm]; omega)
    omega

theorem rank_inj (rr : 0<r) (hp : 0<p) (pj : 0<j) (jp : j<p) (pk : 0<k) (kp : k<p)
    (d : p ∣ r+j*w) (e : p ∣ s+k*w)
    (same : rank p w r j=rank p w s k) : r=s ∧ j=k := by
  have eq : r=s := by
    rcases Nat.lt_trichotomy r s with m|m|m
    · have a := rank_sep hp pk kp e (step_dvd d) m
      unfold rank at same a
      omega
    · exact m
    · have a := rank_sep hp pj jp d (step_dvd e) m
      unfold rank at same a
      omega
  subst s
  · have a := rank_sep hp pj jp d (Nat.dvd_zero _) rr
    unfold rank at a same
    have offeq : off p w j=off p w k := by omega
    have ord : ∀ x y, 0<x → x<y → p ∣ r+x*w → p ∣ r+y*w → off p w x < off p w y := by
      intro x y x0 xy xh yh
      have sum : r+x*w+(y-x)*w=r+y*w := by
        rw [Nat.add_assoc, ← Nat.add_mul, Nat.add_sub_of_le (by omega)]
      have z := cancel_to_gcd ((Nat.dvd_add_iff_right xh).mpr (sum.symm ▸ yh : p ∣ r+x*w+(y-x)*w))
      let g := Nat.gcd p w
      have gp : 0<g := by
        have m : g ∣ p := Nat.gcd_dvd_left p w
        by_cases u : g=0
        · rw [u] at m; simp at m; omega
        · omega
      have le := Nat.le_of_dvd (Nat.mul_pos (by omega : 0<y-x) gp) z
      have o : (y-1)*g=(x-1)*g+(y-x)*g := by rw [← Nat.add_mul]; congr 1; omega
      unfold off
      apply Nat.lt_of_succ_le
      apply (Nat.le_div_iff_mul_le hp).mpr
      rw [Nat.succ_mul]
      have h := Nat.div_mul_le_self ((x-1)*g) p
      change ((x-1)*g/p)*p+p ≤ (y-1)*g
      omega
    exact ⟨rfl,by
      rcases Nat.lt_trichotomy j k with h|h|h
      · have := ord j k pj h d e; omega
      · exact h
      · have := ord k j pk h e d; omega⟩
end Direct
#print axioms Direct.cancel_to_gcd
#print axioms Direct.step_dvd
#print axioms Direct.rank_sep
#print axioms Direct.rank_inj
