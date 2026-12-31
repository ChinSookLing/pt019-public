import High
namespace Direct
open ZBridge Chain
variable {m N p c : Nat}

-- A large written turn cannot help when a different occurrence already lowered its cap.
def Needed (N p c : Nat) (P : Fin m → Nat → Prop) (E : Graph (Fin m))
    (i : Fin m) (k : Nat) (x : Fin m) :=
  (∃ b, P x b ∧ N < p*c*b+p+c) ∧ (∀ u, Back E i (2*k) x u → N < c*u+p)
theorem forced_count {i : Fin m} {k P E}
    (word : Word N i k P E) (hp : 2≤p) (hn : 2*p≤N) (fp : Free p)
    (pc : 2≤c) (hc : c<N)
    (active : List (Fin m))
    (all : ∀ z, Needed N p c P E i k z → z∈active)
    (no : ¬ ∃ x, Back E i (2*k) x 0) :
    (c-1)*D N p < active.length*(2*p*c) := by
  obtain ⟨v,sol,_⟩ := assemble (by omega) word (fun z h => no ⟨z,h⟩)
  have ps : p<p*c := by have := Nat.mul_lt_mul_of_pos_left (show 1<c by omega) (show 0<p by omega); omega
  have sn : p*c<N*p := by rw [Nat.mul_comm p c]; exact Nat.mul_lt_mul_of_pos_right hc (by omega)
  have z := force_labels word sol hp hn (M:=p) (by omega) ps sn
    (fun x j a b d => fp j (v x) a b (sol.1 x) d) active (by
      rintro x ⟨b,hb,late⟩ fast
      apply all x
      refine ⟨⟨b,hb,high_turn hp hn hc late fast⟩,?_⟩
      intro u path
      have upper := exact_bound (by omega) word sol path
      have h := Nat.mul_le_mul_left (N*p) (gcd_pos (u:=v x) (show 0<p by omega))
      rw [Nat.mul_one] at h
      have q := Nat.lt_of_le_of_lt h fast
      rw [Nat.mul_comm N p,Nat.mul_assoc p c (v x), ← Nat.mul_add] at q
      exact Nat.lt_of_lt_of_le (Nat.lt_of_mul_lt_mul_left q)
        (Nat.add_le_add_right (Nat.mul_le_mul_left c upper) _))

  have l : (p-1)*(p*c-p)*D N p = ((p-1)*p)*((c-1)*D N p) := by
    rw [← Nat.mul_assoc ((p-1)*p),Nat.mul_assoc (p-1) p,Nat.mul_sub_left_distrib p c 1,Nat.mul_one]
  have r : active.length*(A p*(p*c)) = ((p-1)*p)*(active.length*(2*p*c)) := by
    unfold A
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  rw [l,r] at z
  exact Nat.lt_of_mul_lt_mul_left z

-- Every denominator d forces a specific drop in the turn numbers on an actual edge.
def Landing (N d : Nat) (E : Graph (Fin m)) (v : Fin m → Nat) :=
  ∃ x y a b, E x y (N*b-1) (N*a+1) ∧ 0<b ∧ v y=d*b ∧ d*a<v x ∧ N*b≤d*(a+b)

theorem land {v : Fin m → Nat} {i k P E d}
    (_hn : 2≤N) (dp : 2≤d) (dn : d≤N)
    (word : Word N i k P E) (pv : Pos v) (edges : Edges E v)
    (final : v i≤d*k) : Landing N d E v := by
  induction word with
  | start i =>
    have := pv i
    rw [Nat.mul_zero] at final
    omega
  | @more i a G E j b word ne pb lt ih =>
    by_cases old : v i≤d*a
    · obtain ⟨x,y,u,w,e,h⟩ := ih (fun _ _ _ _ z => edges _ _ _ _ (.inl z)) old
      exact ⟨x,y,u,w,.inl e,h⟩
    have high : d*a+1≤v i := by omega
    have nb := Nat.mul_le_mul_left N (show 1≤b by omega)
    rw [Nat.mul_one] at nb
    have e := edges _ _ _ _ (Or.inr ⟨rfl,rfl,rfl,rfl⟩)
    have first := Nat.lt_of_le_of_lt (Nat.mul_le_mul_left (N*b-1) high) e
    have eq : N*b*(d*a) = N*a*(d*b) := by
      simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
    have z : (N*b-1)*(d*a+1) + (d*a) = N*a*(d*b)+(N*b-1) := by
      rw [Nat.mul_add,Nat.mul_one,Nat.add_right_comm,← eq]
      have sw : (N*b-1)*(d*a)+(d*a)=N*b*(d*a) := by
        rw [← Nat.succ_mul,show (N*b-1).succ=N*b by omega]
      rw [sw]
    have vj : v j=d*b := by
      apply Nat.le_antisymm final
      apply Nat.le_of_not_gt
      intro dec
      have u := Nat.mul_le_mul_left (N*a+1) (show v j+1≤d*b by omega)
      rw [Nat.mul_add, Nat.mul_one, Nat.add_mul (N*a) 1 (d*b),Nat.one_mul] at u
      have h := Nat.mul_le_mul_right a dn
      have h' := Nat.mul_le_mul_right b dn
      omega
    rw [vj,Nat.add_mul (N*a),Nat.one_mul] at first
    exact ⟨i,j,a,b,.inr ⟨rfl,rfl,rfl,rfl⟩,pb,vj,by omega,by rw [Nat.mul_add]; omega⟩

theorem missing_landing {i : Fin m} {k P E d}
    (hn : 2≤N) (dp : 2≤d) (dn : d≤N)
    (word : Word N i k P E)
    (absent : ∀ x y a b, E x y (N*b-1) (N*a+1) → 0<b → d*(a+b)<N*b) :
    ∃ x, Back E i (2*k) x 0 := by
  apply (fixed_word hn word).mpr
  rintro ⟨v,pv,edges,finish⟩
  obtain ⟨x,y,a,b,e,pb,_,_,h⟩ := land hn dp dn word pv edges
    (Nat.le_trans finish (Nat.mul_le_mul_right k dp))
  exact Nat.not_lt_of_le h (absent x y a b e pb)

theorem ninety_word {i : Fin m} {k P E}
    (word : Word 90 i k P E) (active : List (Fin m))
    (keep : ∀ z, (∃ b, P z b ∧ 15≤b) →
      (∀ u, Back E i (2*k) z u → 44≤u) → z∈active)
    (small : active.length ≤ 15) : ∃ x, Back E i (2*k) x 0 := by
  apply Classical.byContradiction
  intro no
  have z := forced_count (c:=2) word (by decide) (by decide) free_three (by decide)
    (by decide) active (by
      rintro x ⟨⟨b,h,f⟩,q⟩
      exact keep x ⟨b,h,by omega⟩ (fun u t => by have := q u t; omega)) no
  unfold D at z
  omega

theorem ninety_speed {v : Fin m → Nat} (pv : Pos v)
    (low : ∀ i, v i ≠ 3 ∧ v i ≠ 6)
    (large : List (Fin m))
    (keep : ∀ i, 131≤v i → i∈large)
    (small : large.length ≤ 15) : Win 90 v := by
  apply win_profile (active:=large) (p:=3) (M:=9) (s:=6)
    (by decide) (by decide) (by decide) (by decide) (by decide) pv
  · intro i j a b d
    have := low i
    have h := pv i
    rcases show j=1 ∨ j=2 by omega with z|z <;> rw [z] at d <;> omega
  · intro i h
    have := gcd_pos (u:=v i) (by decide : 0<3)
    apply keep; omega
  · unfold D A
    omega
end Direct
#print axioms Direct.forced_count
#print axioms Direct.land
#print axioms Direct.missing_landing
#print axioms Direct.ninety_word
#print axioms Direct.ninety_speed
