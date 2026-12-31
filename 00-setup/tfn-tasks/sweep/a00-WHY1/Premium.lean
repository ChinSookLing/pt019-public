import Middle
namespace WhyOne
open Chain Direct Cross ZBridge Rise
variable {N q d a j w l m : Nat} {V : Fin m → Nat}

-- The small labels.  This also works at d=1, j=0.
theorem small_label (_pd : 0<d) (dn : d≤N) (pw : 0<w) (wq : w<q)
    (sm : q+d≤2*N) (inv : a*d=q*j+1)
    (h : Arc N w l (2*N*j+1) (2*N*d)) : w=d := by
  have e : N*l*(2*N*d)=N*(2*N*(d*l)) := by
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  have f : N*(2*N*j+1)*w=N*(2*N*(j*w)+w) := by
    rw [Nat.mul_assoc N (2*N*j+1),Nat.add_mul,Nat.one_mul,Nat.mul_assoc]
  have c : 2*N*d=N*(2*d) := by rw [Nat.mul_comm 2 N,Nat.mul_assoc]
  unfold Arc at h
  rw [e,f,c,← Nat.mul_add,← Nat.mul_add] at h
  have u := Nat.lt_of_mul_lt_mul_left h.1
  have v := Nat.lt_of_mul_lt_mul_left h.2
  have s : j*w≤d*l := by
    by_cases t : d*l<j*w
    · have r := Nat.mul_le_mul_left (2*N) (show d*l+1≤j*w by omega)
      rw [Nat.mul_add,Nat.mul_one] at r
      omega
    · omega
  have t : d*l≤j*w+1 := by
    by_cases r : j*w+2≤d*l
    · have z := Nat.mul_le_mul_left (2*N) r
      rw [Nat.mul_add,Nat.mul_two] at z; omega
    · omega
  have eq : d*l=j*w := by
    by_cases t1 : d*l=j*w+1
    · rw [t1,Nat.mul_add,Nat.mul_one] at u
      have e1 : d*(q*l)+w=d*(a*w)+q := by
        rw [Nat.mul_left_comm d q,t1,Nat.mul_add,Nat.mul_one,
            ← Nat.mul_assoc d a,Nat.mul_comm d a,inv,Nat.add_mul,Nat.one_mul,Nat.mul_assoc q]
        omega
      have lt : a*w<q*l := Nat.lt_of_mul_lt_mul_left (show d*(a*w)<d*(q*l) by omega)
      have z := Nat.mul_le_mul_left d (show a*w+1≤q*l by omega)
      rw [Nat.mul_add,Nat.mul_one] at z; omega
    · omega
  rw [eq] at v
  have dv : d ∣ w := by
    have eg : d*(a*w)=d*(q*l)+w := by
      rw [← Nat.mul_assoc d a,Nat.mul_comm d a,inv,Nat.add_mul,Nat.one_mul,
          Nat.mul_assoc q,← eq,Nat.mul_left_comm q]
    exact (Nat.dvd_add_iff_right (Nat.dvd_mul_right d (q*l))).mpr
      (eg ▸ Nat.dvd_mul_right d (a*w) : d ∣ d*(q*l)+w)
  obtain ⟨k,rfl⟩ := dv
  by_cases m2 : 2≤k
  · have y := Nat.mul_le_mul_left d m2
    rw [Nat.mul_two] at y; omega
  · have h1 : k=0 ∨ k=1 := by omega
    rcases h1 with rfl|rfl <;> simp_all

def Charge (N q d w : Nat) : Prop :=
  1≤d ∧ d≤N ∧ (w=d ∨ (2*N<q+d ∧ N+d<q ∧ w+d=q) ∨
     (q≤N+d ∧ w=2*d))

theorem distinct {e : Nat} (big : 3*N<2*q) (h : Charge N q d w) (g : Charge N q e w) :
    d=e := by
  unfold Charge at h g
  omega

theorem need (pn : 2≤N) (pq : Prime q) (big : 3*N<2*q) (lim : q≤2*N)
    (pos : Pos V) (cut : ∀ i, V i<q) (bad : ¬Win N V) (hd : 1≤d) (dn : d≤N) :
    ∃ i, Charge N q d (V i) := by
  obtain ⟨a,j,aq,inv,jd⟩ := inverse pq hd (by omega : d<q)
  by_cases sm : q+d≤2*N
  · have e := Nat.mul_le_mul_left (2*N) (show j+1≤d by omega)
    rw [Nat.mul_add,Nat.mul_one] at e
    apply Classical.byContradiction
    intro no
    apply bad
    refine ⟨2*N*j+1,2*N*d,by omega,by omega,fun i => (ok_iff_outside (by omega)).mpr ?_⟩
    intro l
    by_cases hit : Arc N (V i) l (2*N*j+1) (2*N*d)
    · exact False.elim (no ⟨i,hd,dn,Or.inl (small_label hd dn (pos i) (cut i) sm inv hit)⟩)
    · unfold Arc at hit
      rw [Nat.add_mul,Nat.one_mul]
      omega
  by_cases hi : q≤N+d
  · by_cases mem : Has V d
    · obtain ⟨i,h⟩ := mem
      exact ⟨i,hd,dn,Or.inl h⟩
    · have cap : ∀ i, V i<3*d := fun i => by have := cut i; omega
      obtain ⟨i,h⟩ := even_step dn (by omega) (fun z => bad (found_win z)) pos cap mem
      exact ⟨i,hd,dn,Or.inr (Or.inr ⟨hi,h⟩)⟩
  · have pa : 0<a := by by_cases h : a=0; simp [h] at inv; omega
    apply Classical.byContradiction
    intro no
    apply bad
    apply middle pa aq (by omega) hd inv lim
    intro i
    rw [Nat.mod_eq_of_lt (cut i)]
    have p := pos i
    have ne : ¬Charge N q d (V i) := fun z => no ⟨i,z⟩
    unfold Charge at ne; omega

theorem below_prime (pn : 2≤N) (pq : Prime q) (big : 3*N<2*q) (lim : q≤2*N)
    (len : m<N) (pos : Pos V) (cut : ∀ i, V i<q) : Win N V := by
  apply Classical.byContradiction
  intro bad
  have l : (List.range' 1 N).length ≤ (List.finRange m).length := by
    apply tickets (List.nodup_range' _ _) (fun d i => Charge N q d (V i))
    · intro d hd
      obtain ⟨x,hx,rfl⟩ := List.mem_range'.mp hd
      obtain ⟨i,h⟩ := need (d:=1+1*x) pn pq big lim pos cut bad (by omega) (by omega)
      exact ⟨i,fin_mem i,h⟩
    · intro a b i ha hb
      exact distinct big ha hb
  rw [List.length_range',List.length_finRange] at l
  omega
end WhyOne
#print axioms WhyOne.small_label
#print axioms WhyOne.distinct
#print axioms WhyOne.need
#print axioms WhyOne.below_prime
