import Profile
namespace Direct
open ZBridge Chain
variable {I : Type} {N m p M s : Nat}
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

theorem actual {i : I} {k P E} {v : I → Nat} {x d : Nat} (word : Word N i k P E)
    (sol : Sol E i (2*k) v) (pd : 0<d) (hd : 2*x≤d) :
    ∃ a b, P a b ∧ N*x*v a < (N*b+1)*d ∧ ¬ok N (v a) x d := by
  apply Classical.byContradiction
  intro no
  have t := on_path (a:=x) word sol.2.1 sol.1 pd (by
    intro a b seen
    by_cases h : (N*b+1)*d ≤ N*x*v a
    · exact Or.inl h
    have okk : ok N (v a) x d :=
      Classical.byContradiction (fun bad => no ⟨a,b,seen,by omega,bad⟩)
    exact (ok_iff_outside pd).mp okk b)
  rw [Nat.add_mul,Nat.one_mul] at t
  have g := Nat.mul_le_mul_left (N*x) sol.2.2
  have h := Nat.mul_le_mul_left (N*k) hd
  have b : N*x*(2*k) = N*k*(2*x) := by
    rw [Nat.mul_comm 2 k, ← Nat.mul_assoc, Nat.mul_right_comm N x k,
        Nat.mul_assoc (N*k), Nat.mul_comm x 2]
  omega

theorem from_windows {i : I} {k P E} {v : I → Nat} {C T a d : Nat}
    (word : Word N i k P E) (sol : Sol E i (2*k) v)
    (pd : 0<d) (ca : C≤a+T) (da : a+C≤d+T) (ad : a<d) :
    ∃ z b, P z b ∧ N*(C-T)*v z < (N*b+1)*d ∧ ¬ok N (v z) a d := by
  by_cases sm : 2*a≤d
  · obtain ⟨z,b,seen,lt,h⟩ := actual word sol pd sm
    exact ⟨z,b,seen,Nat.lt_of_le_of_lt
      (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left N (show C-T≤a by omega))) lt,h⟩
  · obtain ⟨z,b,seen,lt,h⟩ := actual word sol pd (show 2*(d-a)≤d by omega)
    exact ⟨z,b,seen,Nat.lt_of_le_of_lt
      (Nat.mul_le_mul_right _ (Nat.mul_le_mul_left N (show C-T≤d-a by omega))) lt,
      fun h1 => h (mirror (by omega) pd h1)⟩

def Late (P : Fin m → Nat → Prop) (v : Fin m → Nat) (N p M s : Nat) (i : Fin m) :=
  ∃ b, P i b ∧ (N*M-s)*v i < (N*b+1)*(p*M)

theorem force_labels {i : Fin m} {k P E} {v : Fin m → Nat}
    (word : Word N i k P E) (sol : Sol E i (2*k) v)
    (hp : 2≤p) (hn : 2*p≤N) (pm : 0<M) (ps : p<s) (sn : s<N*M)
    (initial : ∀ i j, 0<j → j<p → p ∣ j*v i → M≤v i)
    (active : List (Fin m))
    (keep : ∀ z, Late P v N p M s z → N*M*Nat.gcd p (v z)<s*v z+p*M → z∈active) :
    (p-1)*(s-p)*D N p < active.length*(A p*s) := by
  apply Nat.lt_of_not_ge
  intro small
  obtain ⟨Q,R,pq,pr,sc,tc,lo,hi,price⟩ := data hp hn pm ps sn sol.1 initial keep small
  apply Nat.not_le_of_lt price
  apply count_bound (L:=fun _ => p*Q) hp hn sol.1 pr sc tc lo hi
  intro j t h
  obtain ⟨pj,jp,_,top⟩ := in_window.mp h
  let C := N*M*Q
  have cp : 0<C := Nat.lt_of_le_of_lt (Nat.zero_le _) tc
  have b := Nat.mul_le_mul_right C (show j+1≤p by omega)
  rw [Nat.succ_mul] at b
  have u := Nat.mul_le_mul_right C (show 1≤j by omega)
  rw [Nat.one_mul] at u
  have pd := Nat.mul_pos (by omega : 0<p) cp
  change s*Q < C at tc
  obtain ⟨z,l,seen,less,bad⟩ := from_windows (C:=C) (T:=s*Q) (a:=j*C+t) word sol pd
    (by omega) (by omega) (by omega)
  refine ⟨z,⟨l,seen,?_⟩,bad⟩
  have a : N*(C-s*Q)*v z = (N*Q)*((N*M-s)*v z) := by
    unfold C
    rw [← Nat.mul_sub_right_distrib]
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  have e : (N*l+1)*(p*C)=(N*Q)*((N*l+1)*(p*M)) := by
    unfold C
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  rw [a,e] at less
  exact Nat.lt_of_mul_lt_mul_left less
end Direct
#print axioms Direct.on_path
#print axioms Direct.actual
#print axioms Direct.from_windows
#print axioms Direct.force_labels
