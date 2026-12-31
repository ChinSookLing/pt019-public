import Quota
namespace WhyTwo
open ZBridge Direct Rise Last
variable {N g D a j h p u w x y c : Nat}

theorem factor (pg : 0<g) :
    let h := Nat.gcd g w
    0<h ∧ 0<g/h ∧ g=h*(g/h) ∧ w=h*(w/h) ∧ Nat.gcd (g/h) (w/h)=1 := by
  let h := Nat.gcd g w
  have hg := Nat.gcd_dvd_left g w
  have hw := Nat.gcd_dvd_right g w
  have ph : 0<h := by
    by_cases z : h=0
    · change h ∣ g at hg
      rw [z] at hg; simp at hg;omega
    · omega
  have eq : g=h*(g/h) := (Nat.mul_div_cancel' hg).symm
  have pp : 0<g/h := by
    apply Nat.pos_of_ne_zero
    intro z
    rw [z,Nat.mul_zero] at eq; omega
  refine ⟨ph,pp,eq,(Nat.mul_div_cancel' hw).symm,?_⟩
  rw [Nat.gcd_div hg hw,Nat.div_self ph]

theorem scale (ph : 0<h) :
    ok N (h*u) x (D*(h*p)) ↔ ok N u x (D*p) := by
  unfold ok
  rw [Nat.mul_left_comm D h,Nat.mul_left_comm x h,Nat.mul_mod_mul_left,
      ← Nat.mul_sub_left_distrib]
  have e (a b : Nat) : min (h*a) (h*b)=h*(min a b) := by
    by_cases l : a≤b
    · rw [Nat.min_eq_left (Nat.mul_le_mul_left h l),Nat.min_eq_left l]
    · have b' : b≤a := by omega
      rw [Nat.min_eq_right (Nat.mul_le_mul_left h b'),Nat.min_eq_right b']
  rw [e,Nat.mul_left_comm N h]
  exact ⟨fun H => Nat.le_of_mul_le_mul_left H ph,Nat.mul_le_mul_left h⟩

theorem shifted {X M : Nat} (_pn : 2≤N) (pm : 0<M)
    (miss : ¬ok N u X M) :
    (N*(X*u)+(M-1))%(N*M)<2*M-1 := by
  let r := (X*u)%M
  have pr : r<M := Nat.mod_lt _ pm
  have eq : (N*(X*u)+(M-1))%(N*M)=(N*r+(M-1))%(N*M) := by
    unfold r
    rw [← Nat.mul_mod_mul_left,Nat.mod_add_mod]
  rw [eq]
  have f : N*r<M ∨ N*(M-r)<M := by
    by_cases b : r≤M-r
    · left; unfold ok at miss; change ¬ M ≤ N*min r (M-r) at miss
      rw [Nat.min_eq_left b] at miss; omega
    · right; unfold ok at miss; change ¬ M ≤ N*min r (M-r) at miss
      rw [Nat.min_eq_right (by omega)] at miss; omega
  rcases f with k|k
  · exact Nat.lt_of_le_of_lt (Nat.mod_le _ _) (by omega)
  · rw [Nat.mul_sub_left_distrib] at k
    have t := Nat.mul_le_mul_left N (Nat.le_of_lt pr)
    rw [Nat.mod_eq_sub_mod (by omega)]
    exact Nat.lt_of_le_of_lt (Nat.mod_le _ _) (by omega)

def shift (N D a p u : Nat) := N*(a*u)+(D*p-1)
def ix (N D a p u j : Nat) := (j*u+shift N D a p u/(N*D))%p

theorem split (pn : 2≤N) (pd : 0<D) (pp : 0<p) :
    (N*((D*j+a)*u)+(D*p-1))%(N*(D*p)) =
       (N*D)*ix N D a p u j+shift N D a p u%(N*D) := by
  have e := readphase p (N*D) (shift N D a p u) 1 (j*u) pp (Nat.mul_pos (by omega) pd)
  simp only [Last.slot,Nat.mul_one] at e
  rw [← Nat.mul_assoc N D p]
  have f : N*((D*j+a)*u)+(D*p-1)=(N*D)*(j*u)+shift N D a p u := by
    unfold shift
    rw [Nat.add_mul,Nat.mul_add,Nat.mul_assoc D j u,Nat.mul_assoc N D,Nat.add_assoc]
  rw [f]; exact e

theorem unique (pp : 0<p) (unit : Nat.gcd p u=1)
    (e : ix N D a p u x=ix N D a p u y) (quot : x/p=y/p) : x=y := by
  let b := shift N D a p u/(N*D)
  have cancel (k : Nat) : ((k+b)%p+(p-b%p))%p=k%p := by
    rw [← Nat.add_mod_mod k b p,Nat.mod_add_mod,Nat.add_assoc,
      Nat.add_sub_of_le (Nat.le_of_lt (Nat.mod_lt b pp)),Nat.add_mod_right]
  have xy : x*u%p=y*u%p := by
    rw [← cancel (x*u),← cancel (y*u)]
    change ((x*u+b)%p+(p-b%p))%p=((y*u+b)%p+(p-b%p))%p
    rw [show (x*u+b)%p=(y*u+b)%p from e]
  have r : x%p=y%p := perm_sep unit (Nat.mod_lt x pp) (Nat.mod_lt y pp)
    (by rw [Nat.mod_mul_mod,Nat.mod_mul_mod,xy])
  have hx := Nat.div_add_mod x p
  rw [quot,r,Nat.div_add_mod] at hx
  exact hx.symm

def width (N D a p u : Nat) :=
  ((2*(D*p)-1-shift N D a p u%(N*D))+(N*D-1))/(N*D)
def charge (N D a g w : Nat) :=
  let h := Nat.gcd g w
  h*width N D a (g/h) (w/h)
def code (N D a g w j : Nat) :=
  let h := Nat.gcd g w
  h*ix N D a (g/h) (w/h) j+j/(g/h)

theorem paid (pn : 2≤N) (pd : 0<D) (pg : 0<g) (jg : j<g)
    (miss : ¬ok N w (D*j+a) (D*g)) :
    code N D a g w j < charge N D a g w := by
  let h := Nat.gcd g w
  let p := g/h
  let u := w/h
  obtain ⟨ph,pp,eg,ew,_⟩ := factor (w:=w) pg
  have m : ¬ok N u (D*j+a) (D*p) := by
    intro good
    have r := (scale ph).mpr good
    apply miss
    change ok N (h*u) (D*j+a) (D*(h*p)) at r
    rw [show h*u=w from ew.symm,show h*p=g from eg.symm] at r
    exact r
  have r := shifted pn (Nat.mul_pos pd pp) m
  rw [split pn pd pp] at r
  have t := Nat.mul_pos (show 0<N by omega) pd
  have lo : ix N D a p u j < width N D a p u := by
    unfold width
    apply Nat.lt_of_mul_lt_mul_left (a:=N*D)
    have z := Nat.div_add_mod ((2*(D*p)-1-shift N D a p u%(N*D))+(N*D-1)) (N*D)
    have b := Nat.mod_lt ((2*(D*p)-1-shift N D a p u%(N*D))+(N*D-1)) t
    change N*D*ix N D a p u j+shift N D a p u%(N*D)<2*(D*p)-1 at r
    omega
  have jh : j/p<h := (Nat.div_lt_iff_lt_mul pp).mpr (by rw [← eg];exact jg)
  have b := Nat.mul_le_mul_left h (show ix N D a p u j+1≤width N D a p u by omega)
  rw [Nat.mul_add,Nat.mul_one] at b
  change h*ix N D a p u j+j/p<h*width N D a p u
  omega

theorem ticket_unique (pg : 0<g) (xg : x<g) (yg : y<g)
    (e : code N D a g w x=code N D a g w y) : x=y := by
  let h := Nat.gcd g w
  let p := g/h
  let u := w/h
  obtain ⟨ph,pp,eg,_,gu⟩ := factor (w:=w) pg
  have lo : x/p<h := (Nat.div_lt_iff_lt_mul pp).mpr (by rw [← eg]; exact xg)
  have hi : y/p<h := (Nat.div_lt_iff_lt_mul pp).mpr (by rw [← eg]; exact yg)
  change h*ix N D a p u x+x/p=h*ix N D a p u y+y/p at e
  have z := congrArg (fun k => k%h) e
  simp only [Nat.mul_add_mod_self_left,Nat.mod_eq_of_lt lo,Nat.mod_eq_of_lt hi] at z
  have r := Nat.mul_left_cancel ph (show h*ix N D a p u x=h*ix N D a p u y by omega)
  exact unique pp gu r z

variable {m : Nat}
def cost (N D a g : Nat) (W : Fin m → Nat) :=
  ((List.finRange m).map fun i => charge N D a g (W i)).sum

theorem spare {W : Fin m → Nat} (pn : 2≤N) (pd : 0<D) (pg : 0<g)
    (lt : cost N D a g W < g) :
    ∃ j, j<g ∧ ∀ i, ok N (W i) (D*j+a) (D*g) := by
  apply Classical.byContradiction
  intro no
  let f := fun i => List.range (charge N D a g (W i))
  have bound : (List.range g).length ≤ (rows (List.finRange m) f).length := by
    apply tickets (List.nodup_range _) (fun j v => j<g ∧ code N D a g (W v.1) j=v.2)
    · intro j hj
      have jg := List.mem_range.mp hj
      have bad : ∃ i, ¬ok N (W i) (D*j+a) (D*g) := by
        apply Classical.byContradiction
        intro hn
        exact no ⟨j,jg,fun i => Classical.byContradiction (fun b => hn ⟨i,b⟩)⟩
      obtain ⟨i,mis⟩ := bad
      exact ⟨(i,_),mem_rows.mpr ⟨fin_mem i,List.mem_range.mpr (paid pn pd pg jg mis)⟩,jg,rfl⟩
    · rintro x y ⟨i,r⟩ ⟨sx,ex⟩ ⟨sy,ey⟩
      exact ticket_unique pg sx sy (ex.trans ey.symm)
  rw [List.length_range,ticket_sum] at bound
  simp only [f,List.length_range] at bound
  exact Nat.not_lt_of_ge bound lt

theorem preserve (pg : 0<g) (base : ok N u a D) :
    ok N (g*u) (D*j+a) (D*g) := by
  rw [show D*g=D*(g*1) by simp,scale pg,Nat.mul_one]
  unfold ok at *
  rw [Nat.add_mul,Nat.mul_assoc,Nat.mul_add_mod_self_left]
  exact base

theorem lift_time {I J : Type} {U : I → Nat} {W : Fin m → Nat} {V : J → Nat}
    (pn : 2≤N) (pg : 0<g) (pa : 0<a) (ad : a<D) (base : ∀ i, ok N (U i) a D)
    (cover : ∀ i, (∃ k, V i=g*U k) ∨ (∃ k, V i=W k))
    (pay : cost N D a g W < g) :
    ∃ j, j<g ∧ 0<D*j+a ∧ D*j+a<D*g ∧ ∀ i, ok N (V i) (D*j+a) (D*g) := by
  obtain ⟨j,jg,safe⟩ := spare pn (by omega) pg pay
  have t := Nat.mul_le_mul_left D (show j+1≤g by omega)
  rw [Nat.mul_add,Nat.mul_one] at t
  refine ⟨j,jg,by omega,by omega,?_⟩
  intro i
  rcases cover i with ⟨k,e⟩|⟨k,e⟩
  · rw [e]; exact preserve pg (base k)
  · rw [e]; exact safe k

theorem ceiling (pn : 2≤N) (pd : 0<D) (cap : 2*p≤N*c) :
    width N D a p u ≤ c := by
  have z := Nat.mul_pos (show 0<N by omega) pd
  have k := Nat.mul_le_mul_left D cap
  rw [Nat.mul_left_comm D 2 p,Nat.mul_left_comm D N c,← Nat.mul_assoc N D] at k
  apply Nat.le_of_lt_succ
  unfold width
  rw [Nat.div_lt_iff_lt_mul z,Nat.succ_mul c,Nat.mul_comm c]
  omega
end WhyTwo
#print axioms WhyTwo.factor
#print axioms WhyTwo.scale
#print axioms WhyTwo.shifted
#print axioms WhyTwo.split
#print axioms WhyTwo.unique
#print axioms WhyTwo.paid
#print axioms WhyTwo.ticket_unique
#print axioms WhyTwo.spare
#print axioms WhyTwo.preserve
#print axioms WhyTwo.lift_time
#print axioms WhyTwo.ceiling
