import Extend
namespace Direct
open ZBridge Chain
variable {I : Type} {N B v r : Nat}

def ResidueOK (N B v : Nat) :=
  ∃ r q, v*(B+1)=r+q*(N*B) ∧ B ≤ r ∧ r+B ≤ N*B

theorem residue_ok (pb : 0<B) (h : ResidueOK N B v) :
    ok N v (B+1) (N*B) := by
  obtain ⟨r,q,a,b,c⟩ := h
  have e : ((B+1)*v)%(N*B)=r := by
    rw [Nat.mul_comm (B+1),a,Nat.mul_comm q,Nat.add_mul_mod_self_left,
      Nat.mod_eq_of_lt (by omega : r<N*B)]
  unfold ok
  rw [e]
  exact Nat.mul_le_mul_left N (Nat.le_min.mpr ⟨b,by omega⟩)

theorem lower_run (_pn : 3≤N) (bn : N≤B) (pv : 0<v) (small : v+2≤N) :
    ResidueOK N B v := by
  have u := Nat.mul_le_mul_right B (show 1≤v by omega)
  rw [Nat.one_mul] at u
  have a := Nat.mul_le_mul_right B small
  rw [Nat.add_mul] at a
  refine ⟨v*(B+1),0,by simp,?_,?_⟩ <;> rw [Nat.mul_add,Nat.mul_one] <;> omega

theorem jump_multiple
    (h : ∃ r q, v=r+q*(N*B) ∧ B≤r ∧ r+B≤N*B ∧ N ∣ v) :
    ResidueOK N B v := by
  obtain ⟨r,q,z,b,e,d⟩ := h
  obtain ⟨k,k1⟩ := d
  refine ⟨r,k+q,?_,b,e⟩
  have m : v*B=k*(N*B) := by rw [k1, Nat.mul_comm N k, Nat.mul_assoc]
  rw [Nat.mul_add,Nat.mul_one,m,Nat.add_mul]
  omega

theorem endpoint_family {V : I → Nat} (pn : 3≤N) (pb : 0<B) (dvd : N ∣ B) (pv : Pos V)
    (shape : ∀ i, V i + 2 ≤ N ∨ (∃ r q, V i=r+q*(N*B) ∧ B≤r ∧ r+B≤N*B ∧ N ∣ V i)) :
    Win N V := by
  have bn := Nat.le_of_dvd pb dvd
  have e := Nat.mul_le_mul_right B pn
  refine ⟨B+1,N*B,by omega,by omega,?_⟩
  intro i
  apply residue_ok pb
  rcases shape i with a|b
  · exact lower_run pn bn (pv i) a
  · exact jump_multiple b

theorem exit_return {i : I} {k P E} (word : Word N i k P E) (pn : 3≤N)
    (pb : 0<B) (dvd : N ∣ B)
    (shape : ∀ v, Pos v → LeastReach E i (2*k) v →
      ∀ j, v j+2≤N ∨ (∃ r q, v j=r+q*(N*B) ∧ B≤r ∧ r+B≤N*B ∧ N ∣ v j)) :
    ∃ x, Back E i (2*k) x 0 := by
  apply Classical.byContradiction
  intro no
  obtain ⟨v,sol,reach⟩ := assemble (by omega) word (fun x h => no ⟨x,h⟩)
  exact sol_no_win word sol (endpoint_family pn pb dvd sol.1 (shape v sol.1 reach))

-- The single exceptional row can be any positive multiple of N.
theorem outlier {V : I → Nat} (pn : 3≤N) (pb : 0<B) (dvd : N ∣ B) (pv : Pos V)
    (shape : ∀ i, V i+2≤N ∨ V i=B) : Win N V := by
  apply endpoint_family pn pb dvd pv
  intro i
  rcases shape i with a|e
  · exact Or.inl a
  · rw [e]
    have := Nat.mul_le_mul_right B pn
    exact Or.inr ⟨B,0,by simp,by omega,by omega,dvd⟩
end Direct
#print axioms Direct.residue_ok
#print axioms Direct.lower_run
#print axioms Direct.jump_multiple
#print axioms Direct.endpoint_family
#print axioms Direct.exit_return
#print axioms Direct.outlier
