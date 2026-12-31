import Slot
namespace Direct
open ZBridge
variable {N p w t r j R C : Nat}

-- At t=0 a row dividing the given phase might still be inside its initial arc.
-- Eliminate exactly that arc and no later one.
theorem bad_tick (hp : 0<p) (hn : 2*p≤N) (pw : 0<w) (pr : 0<R)
    (scale : C=N*w*R) (outside0 : p ∣ j*w → p*R ≤ t)
    (bad : ¬ok N w (j*C+t) (p*C)) :
    ∃ r, Hit N p w R j t r ∧ N*R*Nat.gcd p w < t+p*R := by
  have pn : 0<N := by omega
  have pc : 0<C := scale.symm ▸ Nat.mul_pos (Nat.mul_pos pn pw) pr
  have fail : ∃ k, ¬ ((N*k+1)*(p*C) ≤ N*(j*C+t)*w ∨
      N*(j*C+t)*w + p*C ≤ N*k*(p*C)) := by
    apply Classical.byContradiction
    intro none
    apply bad
    apply (ok_iff_outside (Nat.mul_pos hp pc)).mpr
    intro k
    apply Classical.byContradiction
    intro neg
    exact none ⟨k,neg⟩
  obtain ⟨k,neg⟩ := fail
  rw [Nat.add_mul,Nat.one_mul] at neg
  have a : N*k*(p*C) = (N*w)*(N*R*(p*k)) := by
    rw [scale]; simp only [Nat.mul_comm,Nat.mul_assoc,Nat.mul_left_comm]
  have b : N*(j*C+t)*w = (N*w)*(N*R*(j*w)+t) := by
    rw [scale,Nat.mul_add (N*w),Nat.mul_add,Nat.add_mul]
    simp only [Nat.mul_comm,Nat.mul_assoc,Nat.mul_left_comm]
  have c : p*C = (N*w)*(p*R) := by
    rw [scale]; simp only [Nat.mul_comm,Nat.mul_assoc,Nat.mul_left_comm]
  rw [a,b,c,← Nat.mul_add,← Nat.mul_add] at neg
  have u := Nat.lt_of_mul_lt_mul_left (Nat.lt_of_not_ge (fun h => neg (Or.inl h)))
  have v := Nat.lt_of_mul_lt_mul_left (Nat.lt_of_not_ge (fun h => neg (Or.inr h)))
  have less : j*w<p*k := by
    rcases Nat.lt_trichotomy (j*w) (p*k) with lt|eq|gt
    · exact lt
    · have d : p ∣ j*w := by rw [eq]; exact Nat.dvd_mul_right _ _
      rw [eq] at u
      have := outside0 d
      omega
    · have z := Nat.mul_le_mul_left (N*R) (show p*k+1 ≤ j*w by omega)
      rw [Nat.mul_add,Nat.mul_one] at z
      have := Nat.mul_le_mul_right R (show p≤N by omega)
      omega
  let r := p*k-j*w
  have pos : 0<r := by unfold r; omega
  have eq : r+j*w=p*k := Nat.sub_add_cancel (by omega)
  have d : p ∣ r+j*w := by rw [eq]; exact Nat.dvd_mul_right _ _
  have e := congrArg (fun x => N*R*x) eq
  dsimp at e
  rw [Nat.mul_add] at e
  have gr := Nat.le_of_dvd pos (step_dvd d)
  have z := Nat.mul_le_mul_left (N*R) gr
  refine ⟨r,⟨pos,d,?_,?_⟩,by omega⟩
  · unfold right
    rw [Nat.add_mul,Nat.mul_right_comm N r R]
    omega
  · unfold right width
    rw [Nat.add_mul,Nat.mul_right_comm N r R,Nat.mul_assoc 2 p R]
    omega
end Direct
#print axioms Direct.bad_tick
