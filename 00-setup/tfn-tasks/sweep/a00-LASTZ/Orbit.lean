import Main
namespace Rise
variable {N t z : Nat}

inductive Pow3 : Nat → Prop where
  | one : Pow3 1
  | step {u} : Pow3 u → Pow3 (3*u)

theorem scale (pn : 30≤N) : ∃ t, Pow3 t ∧ 30*t≤N ∧ N<90*t := by
  suffices ∀ j u, N-30*u=j → Pow3 u → 0<u → 30*u≤N →
      ∃ t, Pow3 t ∧ 30*t≤N ∧ N<90*t from this _ 1 rfl .one (by decide) (by omega)
  intro j
  induction j using Nat.strongRecOn with
  | ind j ih =>
    intro u eq h pu a
    by_cases b : N<90*u
    · exact ⟨u,h,a,b⟩
    · exact ih (N-30*(3*u)) (by omega) (3*u) rfl (.step h) (by omega) (by omega)

theorem seed (pn : 30≤N) :
    ∃ t z, Pow3 t ∧ 0<z ∧ z≤38 ∧ z%2=(N+1)%2 ∧ 2*N≤5*(t*z) ∧ 2*(t*z)≤N := by
  obtain ⟨u,p,lo,hi⟩ := scale pn
  have pos : 0<5*u := by omega
  let y := 2*N/(5*u)
  have a : 5*u*y≤2*N := Nat.mul_div_le _ _
  have b : 2*N<5*u*(y+1) := by
    rw [Nat.mul_comm (5*u), ← Nat.div_lt_iff_lt_mul pos]
    unfold y; omega
  have yu : y<36 := by
    by_cases v : 36≤y
    · have := Nat.mul_le_mul_left (5*u) v
      rw [Nat.mul_comm _ 36] at this; omega
    · omega
  let v := if (y+1)%2=(N+1)%2 then y+1 else y+2
  have sides : y+1≤v ∧ v≤y+2 ∧ v%2=(N+1)%2 := by
    unfold v; split <;> omega
  have x := Nat.mul_le_mul_left (5*u) sides.1
  have r := Nat.mul_le_mul_left (5*u) sides.2.1
  rw [Nat.mul_add,Nat.mul_two] at r
  rw [Nat.mul_assoc 5 u v] at x r
  have ly := Nat.zero_le y
  exact ⟨u,v,p,by omega,by omega,sides.2.2,by omega,by omega⟩

theorem pos_pow (p : Pow3 t) : 0<t ∧ (t=1 ∨ 3≤t) := by
  induction p with
  | one => omega
  | step _ ih => omega

theorem region (p : Pow3 t) (a : 2*N≤5*(3*t*z)) (b : 2*(3*t*z)≤N) :
    6*z≤N ∧ (18*z≤N ∨ 2*N≤15*z) := by
  obtain ⟨_,h|h⟩ := pos_pow p
  · rw [h] at a b; omega
  · have v := Nat.mul_le_mul_right z (show 9≤3*t by omega)
    omega
end Rise
#print axioms Rise.scale
#print axioms Rise.seed
#print axioms Rise.pos_pow
#print axioms Rise.region
