import Transfer
namespace MatrixCut
open ZBridge Chain
variable {I : Type} {N : Nat}
def Weak (N : Nat) (v : I → Nat) (R : Rule I) : Prop :=
  ∀ i j k s, R i j k s → (N*(s+1)-1)*v i ≤ (N*k+1)*v j

private theorem cancelPos {a b c : Nat} (h : a*c ≤ b*c) (pos : 0 < c) : a ≤ b :=
  Nat.le_of_not_gt (fun g => (Nat.not_le_of_gt (Nat.mul_lt_mul_of_pos_right g pos)) h)

theorem weak_table (N : Nat) (v : I → Nat) (p q : I → I → Nat)
    (den : ∀ i j, 0 < q i j)
    (fit : ∀ i j, i ≠ j → p i j * v i ≤ q i j * v j) :
    Weak N v (Table N p q) := by
  rintro i j k s ⟨ne,e⟩
  have u := Nat.mul_le_mul_right (v i) e
  have l := Nat.mul_le_mul_left (N*k+1) (fit i j ne)
  rw [← Nat.mul_assoc, ← Nat.mul_assoc] at l
  have r := Nat.le_trans u l
  rw [Nat.mul_right_comm (N*(s+1)-1),Nat.mul_right_comm (N*k+1) (q i j)] at r
  exact cancelPos r (den i j)

def Touch (N : Nat) (v : I → Nat) (R : Rule I) (a d : Nat) : Prop :=
  ∃ i j k s, R i j k s ∧ Hit R i k ∧ (N*k+1)*d = N*a*v i ∧
      (N*(s+1)-1)*d = N*a*v j

theorem weak_contact {v : I → Nat} {R : Rule I} {a d : Nat}
    (pv : Pos v) (weak : Weak N v R) (f : Finish v R)
    (pa : 0 < a) (hd : 2*a ≤ d) (safe : ∀ i, Outside N (v i) a d) :
    Touch N v R a d := by
  apply Classical.byContradiction
  intro bad
  have pd : 0 < d := by omega
  have e : ∀ i k, Hit R i k → (N*k+1)*d ≤ N*a*v i := by
    intro i k p
    induction p with
    | init i =>
      have z := safe i 0
      simp at z
      omega
    | @step i j k l h g ih =>
      rcases safe j (l+1) with z | z
      · exact z
      exfalso
      have h' : N*a*v j ≤ (N*(l+1)-1)*d := by
        rw [Nat.sub_one_mul]
        exact Nat.le_sub_of_add_le z
      have m := Nat.mul_le_mul_right (v i) h'
      have t := Nat.mul_le_mul_right (v j) ih
      have u := Nat.mul_le_mul_right d (weak _ _ _ _ h)
      rw [Nat.mul_right_comm (N*(l+1)-1), Nat.mul_right_comm (N*k+1)] at u
      rw [Nat.mul_right_comm (N*a) (v j)] at m
      have le := cancelPos (Nat.le_trans m u) (pv j)
      have le' : (N*(l+1)-1)*d ≤ N*a*v j := by
        have y := Nat.le_trans u t
        rw [Nat.mul_right_comm (N*a) (v i)] at y
        exact cancelPos y (pv i)
      exact bad ⟨_,_,_,_,h,g,Nat.le_antisymm ih le,Nat.le_antisymm le' h'⟩
  obtain ⟨i,k,g,z⟩ := f
  have t := e i k g
  rw [Nat.add_mul,Nat.one_mul] at t
  have b := Nat.mul_le_mul_left (N*a) z
  have r := Nat.mul_le_mul_left (N*k) hd
  have y : N*a*(2*k) = N*k*(2*a) := by
    simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
  omega

theorem weak_no_smaller {v : I → Nat} {R : Rule I} {M : Nat}
    (pv : Pos v) (weak : Weak N v R) (f : Finish v R) (mn : M < N) : ¬ Win M v := by
  intro w
  obtain ⟨a,d,ha,hd,safe⟩ := half w
  have pd : 0 < d := by omega
  have strict (i : I) (k : Nat) :
      (N*k+1)*d < N*a*v i ∨ N*a*v i + d < N*k*d := by
    have pos := pv i
    have e : N*a*v i = N*(a*v i) := Nat.mul_assoc _ _ _
    have g : N*k*d = N*(k*d) := Nat.mul_assoc _ _ _
    have h := safe i k
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc M k, Nat.mul_assoc M a] at h
    rw [Nat.add_mul, Nat.one_mul,e,g]
    rcases h with h|h
    · left
      have l : k*d < a*v i := by
        apply Nat.lt_of_not_ge
        intro p
        have := Nat.mul_le_mul_left M p
        omega
      have h1 := Nat.mul_lt_mul_of_pos_left l (show 0 < N-M by omega)
      rw [show N = M + (N-M) by omega,Nat.add_mul,Nat.add_mul]
      omega
    · right
      have l : a*v i < k*d := by
        apply Nat.lt_of_not_ge
        intro p
        have := Nat.mul_le_mul_left M p
        omega
      have h1 := Nat.mul_lt_mul_of_pos_left l (show 0 < N-M by omega)
      rw [show N = M + (N-M) by omega,Nat.add_mul,Nat.add_mul]
      omega
  have sw : ∀ i, Outside N (v i) a d := by
    intro i k
    rcases strict i k with h | h
    · exact Or.inl (Nat.le_of_lt h)
    · exact Or.inr (Nat.le_of_lt h)
  obtain ⟨i,_,k,_,_,_,p,_⟩ := weak_contact pv weak f ha hd sw
  have h := strict i k
  rw [Nat.add_mul,Nat.one_mul] at p h
  omega

theorem no_compression {v : I → Nat} {R : Rule I} {M r : Nat}
    (pv : Pos v) (weak : Weak N v R) (f : Finish v R) (mn : M < N)
    (smaller : AllWin M r) (w : Fin r → Nat) (pw : Pos w)
    (covers : ∀ i, ∃ j, v i = w j) : False := by
  obtain ⟨a,d,ha,hd,s⟩ := smaller w pw
  apply weak_no_smaller pv weak f mn
  refine ⟨a,d,ha,hd,?_⟩
  intro i
  obtain ⟨j,h⟩ := covers i
  rw [h]
  exact s j

end MatrixCut
#print axioms MatrixCut.weak_table
#print axioms MatrixCut.weak_contact
#print axioms MatrixCut.weak_no_smaller
#print axioms MatrixCut.no_compression
