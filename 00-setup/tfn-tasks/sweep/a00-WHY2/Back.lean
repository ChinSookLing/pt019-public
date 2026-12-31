import Ledger
namespace Cross
open ZBridge Chain
variable {I : Type} {N : Nat}
theorem on_path {v : I → Nat} {i k P E a d} (p : Word N i k P E)
    (edges : Edges E v) (_pv : Pos v) (pd : 0 < d)
    (safe : ∀ x b, P x b → (N*b+1)*d ≤ N*a*v x ∨ N*a*v x + d ≤ N*b*d) :
    (N*k+1)*d ≤ N*a*v i := by
  induction p with
  | start i =>
    have z := safe i 0 ⟨rfl,rfl⟩
    simp at z
    omega
  | @more i k P E j l _ _ _ _ ih =>
    have old : Edges E v := fun _ _ _ _ e => edges _ _ _ _ (Or.inl e)
    have b := ih old (fun _ _ z => safe _ _ (Or.inl z))
    have e := edges i j (N*l-1) (N*k+1) (Or.inr ⟨rfl,rfl,rfl,rfl⟩)
    rcases safe j l (Or.inr ⟨rfl,rfl⟩) with h | h
    · exact h
    · have h' : N*a*v j ≤ (N*l-1)*d := by
        rw [Nat.sub_one_mul]
        exact Nat.le_sub_of_add_le h
      have e' := Nat.mul_lt_mul_of_pos_right e pd
      rw [Nat.mul_right_comm (N*l-1), Nat.mul_right_comm (N*k+1)] at e'
      have l1 := Nat.mul_le_mul_right (v i) h'
      have r1 := Nat.mul_le_mul_right (v j) b
      rw [Nat.mul_right_comm (N*a) (v j)] at l1
      omega

theorem first_half {i : I} {k P G} {v : I → Nat} {x d : Nat}
    (word : Word N i k P G) (sol : Sol G i (2*k) v) (pd : 0<d) (hd : 2*x≤d) :
    ∃ a b, P a b ∧ Arc N (v a) b x d := by
  apply Classical.byContradiction
  intro no
  have t := on_path (a:=x) word sol.2.1 sol.1 pd (by
    intro a b seen
    have h : ¬Arc N (v a) b x d := fun e => no ⟨a,b,seen,e⟩
    unfold Arc at h
    rw [Nat.add_mul,Nat.one_mul]
    omega)
  rw [Nat.add_mul,Nat.one_mul] at t
  have g := Nat.mul_le_mul_left (N*x) sol.2.2
  have h := Nat.mul_le_mul_left (N*k) hd
  have b : N*x*(2*k) = N*k*(2*x) := by
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  omega

theorem arc_mirror {w b x d : Nat} (hn : 0<N) (xd : x≤d)
    (arc : Arc N w b (d-x) d) : b≤w ∧ Arc N w (w-b) x d := by
  have eq : N*(d-x)*w + N*x*w = N*w*d := by
    rw [← Nat.add_mul,← Nat.mul_add,Nat.sub_add_cancel xd,Nat.mul_right_comm]
  unfold Arc at *
  have le : b≤w := by
    by_cases z : w<b
    · have u := Nat.mul_le_mul_right d (Nat.mul_le_mul_left N (show w+1≤b by omega))
      rw [Nat.mul_add,Nat.mul_one,Nat.add_mul] at u
      have y := Nat.mul_le_mul_right d (show 1≤N by omega)
      rw [Nat.one_mul] at y
      omega
    · omega
  have q : N*(w-b)*d+N*b*d=N*w*d := by
    rw [← Nat.add_mul,← Nat.mul_add,Nat.sub_add_cancel le]
  exact ⟨le,by omega⟩

def Seen (P : I → Nat → Prop) (V : I → Nat) (i : I) (k : Nat) : Prop :=
  P i k ∨ ∃ b, P i b ∧ b+k=V i

theorem word_full {i : I} {k P G} {v : I → Nat}
    (hn : 0<N) (word : Word N i k P G) (sol : Sol G i (2*k) v) :
    Full N v (Seen P v) := by
  intro x d _ xd
  by_cases sm : 2*x≤d
  · obtain ⟨a,b,h,g⟩ := first_half word sol (by omega : 0<d) sm
    exact ⟨a,b,Or.inl h,g⟩
  · obtain ⟨a,b,h,g⟩ := first_half word sol (by omega : 0<d) (by omega : 2*(d-x)≤d)
    obtain ⟨bw,r⟩ := arc_mirror hn (by omega : x≤d) g
    exact ⟨a,v a-b,Or.inr ⟨b,h,by omega⟩,r⟩

def Small (N : Nat) (P : I → Nat → Prop) (V : I → Nat) : Prop :=
  ∃ p C T L R J E U, ∃ active : List I,
    Data N p C T L V R J E U ∧
    (∀ i, Needed N p C L V (Seen P V) J U i →
      N*R i*Nat.gcd p (V i)<T+p*R i → i∈active) ∧
    active.length * (2*p*T / N) < (bands J L U).length

theorem word_zero {i : I} {k P G} (hn : 2≤N) (word : Word N i k P G)
    (cut : ∀ v, Sol G i (2*k) v →
      (∀ j, (∃ b, Back G i (2*k) j b) →
        Back G i (2*k) j (v j) ∧ ∀ b, Back G i (2*k) j b → v j ≤ b) → Small N P v) :
    ∃ x, Back G i (2*k) x 0 := by
  apply Classical.byContradiction
  intro no
  obtain ⟨v,sol,reach⟩ := assemble hn word (fun x h => no ⟨x,h⟩)
  obtain ⟨_,_,_,_,_,_,_,_,_,a,keep,small⟩ := cut v sol reach
  exact Nat.not_lt_of_le (count a (word_full (by omega) word sol) keep) small
end Cross
#print axioms Cross.on_path
#print axioms Cross.first_half
#print axioms Cross.arc_mirror
#print axioms Cross.word_full
#print axioms Cross.word_zero
