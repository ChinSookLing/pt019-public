import Barrier
namespace Boxing
open ZBridge Chain
variable {I : Type} {N Q a D g : Nat} {V W : I → Nat} {S : I → Prop}

-- Mid: returns a labelled blocker somewhere among S, with the original threshold.
def Mid (N Q : Nat) (V : I → Nat) (S : I → Prop) : Prop :=
  ∀ x d, 0 < d → d ≤ 9*x → 2*Q*x+d ≤ Q*d → ∃ i, S i ∧ ¬ ok N (V i) x d

theorem lower_threshold {u a d : Nat} (h : Q ≤ N) (f : ok Q u a d) :
    ok N u a d := Nat.le_trans f (Nat.mul_le_mul_right _ h)

theorem pull {x d : Nat} (_gpos : 0 < g) (dpos : 0 < d)
    (r : x%d=a) {w : Nat} (s : ok N w a d) :
    ok N (g*w) x (g*d) := by
  have hx : (x*(g*w))%(g*d) = g*((a*w)%d) := by
    rw [Nat.mul_left_comm x g, Nat.mul_mod_mul_left]
    have e : (x*w)%d=(a*w)%d := by
      rw [Nat.mul_mod x, Nat.mul_mod a, ← r, Nat.mod_mod]
    rw [e]
  have t := Nat.le_of_lt (Nat.mod_lt (a*w) dpos)
  have sub : g*d-g*((a*w)%d)=g*(d-(a*w)%d) := by
    have f := congrArg (fun r => g*r) (Nat.sub_add_cancel t)
    dsimp at f
    rw [Nat.mul_add] at f
    omega
  unfold ok
  rw [hx,sub]
  have h := Nat.mul_le_mul_left g s
  unfold ok at h
  rw [Nat.mul_left_comm g N] at h
  apply Nat.le_trans h
  apply Nat.mul_le_mul_left
  exact Nat.le_min.mpr ⟨(Nat.mul_le_mul_left _ (Nat.min_le_left _ _)),
    (Nat.mul_le_mul_left _ (Nat.min_le_right _ _))⟩

-- Among the g equally spaced lifts one lies in [1/9,4/9] if g >= 3.
theorem lift_three (p : 3 ≤ g) (pd : 0 < D) (ha : a < D) :
    ∃ x, x%D=a ∧ g*D ≤ 9*x ∧ 9*x ≤ 4*(g*D) := by
  have e : 3*D ≤ g*D := Nat.mul_le_mul_right D p
  have er : ∃ x, x%D=a ∧ g*D ≤ 9*x := by
    refine ⟨g*D+a,?_,by omega⟩
    rw [Nat.add_mod, Nat.mul_mod_left, Nat.zero_add, Nat.mod_mod, Nat.mod_eq_of_lt ha]
  have aux : ∀ x, x%D=a → g*D ≤ 9*x →
      ∃ y, y%D=a ∧ g*D ≤ 9*y ∧ 9*y ≤ 4*(g*D) := by
    intro x
    induction x using Nat.strongRecOn with
    | ind x ih =>
      intro r l
      by_cases sm : 9*x ≤ 4*(g*D)
      · exact ⟨x,r,l,sm⟩
      · apply ih (x-D) (by omega)
        · rw [← r, Nat.mod_eq_sub_mod (show D ≤ x by omega)]
        · omega
  obtain ⟨x,h,j⟩ := er
  exact aux x h j

theorem three_forbidden (q : 9 ≤ Q) (p : 3 ≤ g) (block : Mid N Q V S)
    (dvd : ∀ i, S i → V i = g * W i)
    (pd : 0 < D) (ha : a < D) (good : ∀ i, S i → ok N (W i) a D) : False := by
  obtain ⟨x,hx,l,h⟩ := lift_three p pd ha
  have u := Nat.mul_le_mul_left Q h
  have t := Nat.mul_le_mul_right (g*D) q
  have z : 2*Q*x + g*D ≤ Q*(g*D) := by
    rw [Nat.mul_left_comm Q 9, Nat.mul_left_comm Q 4] at u
    rw [Nat.mul_assoc 2 Q]
    omega
  obtain ⟨i,s,bad⟩ := block x (g*D) (Nat.mul_pos (by omega) pd) l z
  apply bad
  rw [dvd i s]
  exact pull (by omega) pd hx (good i s)

-- Divide even speeds by two and add one speed 1. Reflect to the upper half.
theorem even_forbidden (q : Q ≤ N) (block : Mid N Q V S)
    (dvd : ∀ i, S i → V i = 2 * W i)
    (pd : 0 < D) (ha : a < D) (one : ok Q 1 a D)
    (good : ∀ i, S i → ok Q (W i) a D) : False := by
  have hf : ∃ z, z<D ∧ D≤2*z ∧ D+Q*z≤Q*D ∧ ∀ i, S i → ok Q (W i) z D := by
    unfold ok at one
    rw [Nat.mul_one,Nat.mod_eq_of_lt ha] at one
    have l := Nat.le_trans one (Nat.mul_le_mul_left Q (Nat.min_le_left _ _))
    have r := Nat.le_trans one (Nat.mul_le_mul_left Q (Nat.min_le_right _ _))
    have e : Q*(D-a) + Q*a = Q*D := by
      rw [← Nat.mul_add, Nat.sub_add_cancel (Nat.le_of_lt ha)]
    by_cases up : D ≤ 2*a
    · exact ⟨a,ha,up,by omega,good⟩
    · have ap : 0 < a := by
        apply Classical.byContradiction
        intro he
        rw [show a=0 by omega, Nat.mul_zero] at l
        omega
      exact ⟨D-a,by omega,by omega,by omega,
        fun i hi => mirror (Nat.le_of_lt ha) pd (good i hi)⟩
  obtain ⟨z,t,h,u,w⟩ := hf
  have zup : 2*Q*z + 2*D ≤ Q*(2*D) := by
    rw [Nat.mul_assoc 2 Q,Nat.mul_left_comm Q 2]
    omega
  obtain ⟨i,s,bad⟩ := block z (2*D) (by omega) (by omega) zup
  apply bad
  rw [dvd i s]
  exact pull (by decide) pd (Nat.mod_eq_of_lt t) (lower_threshold q (w i s))
end Boxing
#print axioms Boxing.lower_threshold
#print axioms Boxing.pull
#print axioms Boxing.lift_three
#print axioms Boxing.three_forbidden
#print axioms Boxing.even_forbidden
