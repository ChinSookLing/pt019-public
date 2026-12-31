import Std

namespace A00K43

/-- A and D may be any integral representative with D > 0.
    Unsafe means strict failure for some winding. -/
def Hit (N D w A : Int) : Prop :=
  ∃ k : Int, -D < N*(w*A-k*D) ∧ N*(w*A-k*D) < D

def Good (N D A : Int) (W : List Int) : Prop :=
  0 < A ∧ A < D ∧ ∀ v ∈ W, ¬ Hit N D v A

def Far (N D z : Int) : Prop :=
  ∀ k : Int, N*(z-k*D) ≤ -(2*D) ∨ 2*D ≤ N*(z-k*D)

def Separate (N D b A C : Int) : Prop :=
  Far N D (b*(A+C)) ∨ Far N D (b*(A-C))

theorem incompatible {N D b A C : Int}
    (s : Separate N D b A C) (a : Hit N D b A) (c : Hit N D b C) : False := by
  obtain ⟨j,hj,gj⟩ := a
  obtain ⟨k,hk,gk⟩ := c
  rcases s with p|p
  · have z := p (j+k)
    rw [Int.mul_add,Int.add_mul,show b*A+b*C-(j*D+k*D)=b*A-j*D+(b*C-k*D) by omega,
        Int.mul_add] at z
    omega
  · have z := p (j-k)
    rw [Int.mul_sub b A C,Int.sub_mul,show b*A-b*C-(j*D-k*D)=b*A-j*D-(b*C-k*D) by omega,
        Int.mul_sub N] at z
    omega

theorem widen {N D A : Int} {F : List Int} (hn : 2 ≤ N) (x : Good (N-1) D A F) :
    Good N D A F := by
  obtain ⟨a,d,s⟩ := x
  refine ⟨a,d,?_⟩
  intro v hv h
  obtain ⟨k,l,r⟩ := h
  apply s v hv
  refine ⟨k,?_⟩
  rw [Int.sub_mul,Int.one_mul]
  by_cases t : 0 ≤ v*A-k*D
  · have m := Int.mul_nonneg (show 0 ≤ N-1 by omega) t
    rw [Int.sub_mul,Int.one_mul] at m
    omega
  · have m := Int.mul_nonneg (show 0 ≤ N-1 by omega) (show 0 ≤ -(v*A-k*D) by omega)
    rw [Int.mul_neg,Int.sub_mul,Int.one_mul] at m
    omega

theorem addBack {N D b A : Int} {F : List Int} (x : Good N D A F)
    (pass : ¬ Hit N D b A) : Good N D A (b::F) := by
  refine ⟨x.1,x.2.1,?_⟩
  intro v hv
  rcases List.mem_cons.mp hv with h|h
  · subst v; exact pass
  · exact x.2.2 v h

theorem pair {N D b A C : Int} {F : List Int}
    (hn : 2 ≤ N) (x : Good (N-1) D A F) (y : Good (N-1) D C F)
    (s : Separate N D b A C) : Good N D A (b::F) ∨ Good N D C (b::F) := by
  by_cases h : Hit N D b A
  · exact Or.inr (addBack (widen hn y) (incompatible s h))
  · exact Or.inl (addBack (widen hn x) h)

theorem far_window (N D z j : Int) (hn : 0 < N) (hd : 0 < D)
    (l : 2*D ≤ N*(z-j*D)) (r : N*(z-(j+1)*D) ≤ -(2*D)) :
    Far N D z := by
  intro k
  by_cases m : k ≤ j
  · have a := Int.mul_le_mul_of_nonneg_right m (Int.le_of_lt hd)
    exact Or.inr (Int.le_trans l (Int.mul_le_mul_of_nonneg_left (by omega) (Int.le_of_lt hn)))
  · have a := Int.mul_le_mul_of_nonneg_right (show j+1 ≤ k by omega) (Int.le_of_lt hd)
    exact Or.inl (Int.le_trans (Int.mul_le_mul_of_nonneg_left (by omega) (Int.le_of_lt hn)) r)

theorem interior (N D z j : Int) (hn : 0 < N) (hd : 0 < D)
    (l : D ≤ N*(z-j*D)) (r : N*(z-(j+1)*D) ≤ -D) :
    ∀ k : Int, ¬ (-D < N*(z-k*D) ∧ N*(z-k*D) < D) := by
  intro k hk
  by_cases m : k ≤ j
  · have a := Int.mul_le_mul_of_nonneg_right m (Int.le_of_lt hd)
    have p := Int.mul_le_mul_of_nonneg_left
      (show z-j*D ≤ z-k*D by omega) (Int.le_of_lt hn)
    omega
  · have a := Int.mul_le_mul_of_nonneg_right (show j+1 ≤ k by omega) (Int.le_of_lt hd)
    have p := Int.mul_le_mul_of_nonneg_left
      (show z-k*D ≤ z-(j+1)*D by omega) (Int.le_of_lt hn)
    omega

def row (N D A v : Int) : Bool :=
  let j := v*A/D
  decide (D ≤ N*(v*A-j*D) ∧ N*(v*A-(j+1)*D) ≤ -D)

theorem row_sound {N D A : Int} {F : List Int} (hn : 0 < N)
    (pa : 0 < A) (ad : A < D) (r : F.all (row N D A) = true) : Good N D A F := by
  refine ⟨pa,ad,?_⟩
  intro v hv h
  obtain ⟨j,hj⟩ := h
  have g := (List.all_eq_true.mp r) v hv
  unfold row at g
  have u := of_decide_eq_true g
  exact interior N D (v*A) (v*A/D) hn (by omega) u.1 u.2 j hj

def F : List Int := [221,245,247,253,271,277]

theorem first : Good 7 1547 8 F := row_sound (by decide) (by decide) (by decide) (by decide)
theorem second : Good 7 1547 15 F := row_sound (by decide) (by decide) (by decide) (by decide)
theorem sep24 : Separate 8 1547 24 8 15 :=
  Or.inl (far_window _ _ _ 0 (by decide) (by decide) (by decide) (by decide))
theorem blocksFirst : Hit 8 1547 24 8 := ⟨0, by decide⟩
theorem secondWins : Good 8 1547 15 (24::F) :=
  (pair (N:=8) (by decide) first second sep24).resolve_left
    (fun h => h.2.2 24 (by simp) blocksFirst)

/-- The folded version is a comparison of integer lengths.
    These conditions concern two distinct samples. -/
theorem folded (D h x y : Int) (l : 0 ≤ x) (r : 2*x ≤ D)
    (u : 0 ≤ y) (v : 2*y ≤ D) :
    (h ≤ x+y ∧ x+y ≤ D-h ∨ h ≤ x-y ∨ h ≤ y-x) ↔
     h ≤ x+y ∧ x+y ≤ D-h := by omega

theorem same_end (D h x y : Int) 
    (l : 0 ≤ x) (r : 2*x ≤ D) (u : 0 ≤ y) (v : 2*y ≤ D)
    (fail : ¬ (h ≤ x+y ∧ x+y ≤ D-h)) :
    (x < h ∧ y < h) ∨ (D-2*x < 2*h ∧ D-2*y < 2*h) := by omega

theorem orientation (D h x y : Int) (hd : 4*h ≤ D)
    (v : 2*y ≤ D)
    (fail : ¬ (h ≤ x+y ∧ x+y ≤ D-h)) (x0 : x < h) : x+y < h := by omega

#print axioms incompatible
#print axioms widen
#print axioms addBack
#print axioms pair
#print axioms far_window
#print axioms interior
#print axioms row_sound
#print axioms first
#print axioms second
#print axioms sep24
#print axioms blocksFirst
#print axioms secondWins
#print axioms folded
#print axioms same_end
#print axioms orientation

end A00K43
