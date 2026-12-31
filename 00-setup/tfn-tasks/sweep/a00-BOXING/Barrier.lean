import Weak

namespace Boxing
variable {I : Type} {u v A B a x y b : Nat}

-- A=N*l-1, B=N*k+1. x,y are b times the new speeds.
def Link (a u v A B : Nat) : Prop :=
  B*(a*v) < A*(a*u)+A ∧ B*(a*v) < A*(a*u)+B

theorem crossing (e : Link a u v A B) (step : A*x ≤ B*y)
    (src : a*u ≤ x) (dst : y ≤ a*v) : x = a*u ∧ y = a*v := by
  obtain ⟨a1,a2⟩ := e
  constructor
  · apply Nat.le_antisymm _ src
    apply Nat.le_of_not_gt
    intro bad
    have l := Nat.mul_le_mul_left A bad
    rw [Nat.mul_succ] at l
    have r := Nat.mul_le_mul_left B dst
    omega
  · apply Nat.le_antisymm dst
    apply Nat.le_of_not_gt
    intro bad
    have r := Nat.mul_le_mul_left B bad
    rw [Nat.mul_succ] at r
    have l := Nat.mul_le_mul_left A src
    omega

-- Sufficient conditions at neighbouring arcs with increasing left and right ends.
theorem geometry {N k l : Nat} (pa : 0 < a) (pn : 0 < N) (pl : 0 < l)
    (time : 2*a*u ≤ N*k) (order : k*v < l*u)
    (left : (N*k+1)*v < (N*l-1)*u + 2*v)
    (right : (N*k+1)*v < (N*l+1)*u) :
    Link a u v (N*l-1) (N*k+1) := by
  have q := Nat.mul_le_mul_right v time
  have g := Nat.mul_lt_mul_of_pos_left order pn
  rw [← Nat.mul_assoc,← Nat.mul_assoc] at g
  rw [Nat.mul_right_comm (2*a)] at q
  have h := Nat.lt_of_mul_lt_mul_right (Nat.lt_of_le_of_lt q g)
  have pp := Nat.mul_pos pn pl
  rw [show N*l+1=N*l-1+2 by omega,Nat.add_mul (N*l-1) 2 u] at right
  have a1 := Nat.mul_lt_mul_of_pos_left left pa
  have a2 := Nat.mul_lt_mul_of_pos_left right pa
  have nn (z : Nat) : a*((N*l-1)*u + 2*z) = (N*l-1)*(a*u)+2*a*z := by
    rw [Nat.mul_add]
    simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]
  rw [nn, Nat.mul_left_comm a (N*k+1)] at a1 a2
  exact ⟨by omega,by omega⟩

inductive Walk (E : I → I → Prop) : I → I → Prop where
 | refl (i : I) : Walk E i i
 | next {i j k} : Walk E i j → E j k → Walk E i k

variable {E : I → I → Prop} {V W : I → Nat} {i j : I}

def Fit (a : Nat) (V W : I → Nat) (E : I → I → Prop) : Prop :=
  ∀ i j, E i j → ∃ A B, Link a (V i) (V j) A B ∧ A*W i ≤ B*W j

theorem forward (e : Fit a V W E) (r : Walk E i j) (b : Nat) :
    (a*V i ≤ b*W i → a*V j ≤ b*W j) ∧
    (a*V i < b*W i → a*V j < b*W j) := by
  induction r with
  | refl => exact ⟨id,id⟩
  | @next j k old step h =>
    obtain ⟨A,B,link,compat⟩ := e _ _ step
    have c := Nat.mul_le_mul_left b compat
    rw [Nat.mul_left_comm b A,Nat.mul_left_comm b B] at c
    constructor
    · intro t
      apply Nat.le_of_not_gt
      intro bad
      have := crossing link c (h.1 t) (Nat.le_of_lt bad)
      omega
    · intro t
      apply Nat.lt_of_not_ge
      intro bad
      have := crossing link c (Nat.le_of_lt (h.2 t)) bad
      omega

theorem same_sign (e : Fit a V W E) (r : Walk E i j) (s : Walk E j i) (b : Nat) :
    (a*V i ≤ b*W i ↔ a*V j ≤ b*W j) ∧
    (a*V i < b*W i ↔ a*V j < b*W j) ∧
    (a*V i = b*W i ↔ a*V j = b*W j) := by
  have f := forward e r b
  have g := forward e s b
  exact ⟨⟨f.1,g.1⟩,⟨f.2,g.2⟩,by omega⟩

def Connected (E : I → I → Prop) (S : I → Prop) : Prop :=
  ∀ i j, S i → S j → Walk E i j

theorem proportional {S : I → Prop} (e : Fit a V W E)
    (con : Connected E S) (hi : S i) (eq : a*V i = b*W i) :
    ∀ j, S j → a*V j = b*W j := by
  intro j hj
  exact (same_sign e (con i j hi hj) (con j i hj hi) b).2.2.mp eq

-- The denominator of a reduced slope dividing all speeds must be one.
def PrimitiveOn (V : I → Nat) (S : I → Prop) : Prop :=
  ∀ d : Nat, 0 < d → (∀ j, S j → d ∣ V j) → d = 1

theorem lock {S : I → Prop} (e : Fit a V W E) (con : Connected E S)
    (prim : PrimitiveOn V S) (hi : S i) (eq : a*V i=b*W i)
    (pos : 0 < b) (red : ∀ z, b ∣ a*z → b ∣ z)
    (pa : 0 < a) (pv : 0 < V i) (cap : W i ≤ V i) :
    a=1 ∧ b=1 ∧ ∀ j, S j → W j=V j := by
  have h := proportional e con hi eq
  have u := prim b pos (fun j hj => red _ ⟨W j,h j hj⟩)
  subst b
  simp only [Nat.one_mul] at h
  have y := h i hi
  have g := Nat.le_of_not_gt (show ¬ 1 < a from by
    intro p
    have l := Nat.mul_lt_mul_of_pos_right p pv
    rw [Nat.one_mul] at l
    omega)
  have ha : a=1 := by omega
  subst a
  simp only [Nat.one_mul] at h
  exact ⟨rfl,rfl,fun j hj => (h j hj).symm⟩

end Boxing
#print axioms Boxing.crossing
#print axioms Boxing.geometry
#print axioms Boxing.forward
#print axioms Boxing.same_sign
#print axioms Boxing.proportional
#print axioms Boxing.lock
