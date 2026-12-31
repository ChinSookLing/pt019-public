import Barrier
namespace Boxing
open ZBridge
variable {I : Type} {V W : I → Nat} {S : I → Prop} {E : I → I → Prop}
variable {a b : Nat} {i j : I}

theorem primitive_cancel (pr : PrimitiveOn V S) (pb : 0 < b)
    (common : ∀ j, S j → b ∣ a * V j) : b ∣ a := by
  have gp := Nat.gcd_pos_of_pos_left a pb
  have gb := Nat.gcd_dvd_left b a
  obtain ⟨d,eq⟩ := gb
  have dp : 0 < d := by
    apply Classical.byContradiction
    intro h
    rw [show d=0 by omega,Nat.mul_zero] at eq
    omega
  have dv (j : I) (s : S j) : d ∣ V j := by
    have l := Nat.dvd_gcd (show b ∣ b * V j from ⟨V j,rfl⟩) (common j s)
    rw [Nat.gcd_mul_right] at l
    apply Nat.dvd_of_mul_dvd_mul_left gp
    rw [← eq]
    exact l
  have u := pr d dp dv
  rw [u,Nat.mul_one] at eq
  have h := Nat.gcd_dvd_right b a
  exact eq.symm ▸ h

theorem small_lock (con : Connected E S) (pr : PrimitiveOn V S)
    (hi : S i) (pos : 0 < W i) (cap : W i ≤ V i)
    (e : Fit (W i) V W E) :
    ∀ j, S j → W j=V j := by
  have pv : 0 < V i := by omega
  have h := proportional e con hi (Nat.mul_comm (W i) (V i))
  have dv : V i ∣ W i := primitive_cancel pr pv (fun j hj => ⟨W j, h j hj⟩)
  have u := Nat.le_of_dvd pos dv
  have l : W i = V i := by omega
  intro j s
  have p := h j s
  rw [l] at p
  exact (Nat.eq_of_mul_eq_mul_left pv p).symm

-- Every link is an actual edge of the input graph. A low cap may arrive
-- from elsewhere, so keep the outer root and its budget unchanged.
variable {G : Graph I} {f : I} {cap : Nat}
def InGraph (G : Graph I) (V : I → Nat) (E : I → I → Prop) (a : Nat) : Prop :=
  ∀ i j, E i j → ∃ A B, G i j A B ∧ Link a (V i) (V j) A B

theorem reverse_walk (real : InGraph G V E a)
    (live : ∀ x, ¬ Back G f cap x 0) (r : Walk E i j) (b : Nat)
    {t} (reach : Back G f cap j t) (init : b*t ≤ a*V j) :
    ∃ s, Back G f cap i s ∧ b*s ≤ a*V i ∧
         (b*t < a*V j → b*s < a*V i) := by
  induction r generalizing t with
  | refl => exact ⟨t,reach,init,id⟩
  | @next j k old step ih =>
    obtain ⟨A,B,edge,l⟩ := real j k step
    have pos : 0 < t := Nat.pos_of_ne_zero (fun eq => live k (eq ▸ reach))
    let u := (B*t-1)/A
    have next : Back G f cap j u := .step edge reach pos
    have ht : A*u ≤ B*t := by
      rw [Nat.mul_comm]
      exact Nat.le_trans (Nat.div_mul_le_self _ _) (Nat.sub_le _ _)
    have m := Nat.mul_le_mul_left b ht
    rw [Nat.mul_left_comm b A,Nat.mul_left_comm b B] at m
    have upper : b*u ≤ a*V j := by
      apply Nat.le_of_not_gt
      intro h
      have := crossing l m (Nat.le_of_lt h) init
      omega
    obtain ⟨s,rs,us,st⟩ := ih next upper
    refine ⟨s,rs,us,fun lt => st ?_⟩
    apply Nat.lt_of_not_ge
    intro h
    have := crossing l m h init
    omega

-- A minimum positive height on a row below its actual speed forces
-- the entire strongly connected subset to have a common divisor.
theorem burn (con : Connected E S) (pr : PrimitiveOn V S)
    (pv : ∀ i, 0 < V i) (hi : S i) {h : Nat}
    (small : h < V i) (r : Back G f cap i h)
    (real : ∀ a, 0 < a → a ≤ h → InGraph G V E a) :
    ∃ x, Back G f cap x 0 := by
  apply Classical.byContradiction
  intro fail
  have live : ∀ x, ¬ Back G f cap x 0 := fun x w => fail ⟨x,w⟩
  have descend (a : Nat) (ha : a ≤ h) (z : Back G f cap i a) : False := by
    induction a using Nat.strongRecOn with
    | ind a ih =>
      have pa : 0 < a := Nat.pos_of_ne_zero (fun eq => live i (eq ▸ z))
      have g := real a pa ha
      have dv (j : I) (hj : S j) : V i ∣ a*V j := by
        obtain ⟨u,reach,ub,_⟩ := reverse_walk g live (con j i hj hi) (V i) z
          (Nat.le_of_eq (Nat.mul_comm _ _))
        refine ⟨u,Nat.le_antisymm ?_ ub⟩
        apply Nat.le_of_not_gt
        intro st
        obtain ⟨s,rs,_,le⟩ := reverse_walk g live (con i j hi hj) (V i) reach ub
        have lt := le st
        rw [Nat.mul_comm a (V i)] at lt
        have lt' := Nat.lt_of_mul_lt_mul_left lt
        exact ih s lt' (by omega) rs
      have := Nat.le_of_dvd pa (primitive_cancel pr (pv i) dv)
      omega
  exact descend h (Nat.le_refl h) r

end Boxing
#print axioms Boxing.primitive_cancel
#print axioms Boxing.small_lock
#print axioms Boxing.reverse_walk
#print axioms Boxing.burn
