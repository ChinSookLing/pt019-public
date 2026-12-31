-- PT-019 CENTER. Lean core 4.16.0. Local results, no imports.
namespace Center

-- u, t, y and the whole turns are scaled to a common denominator.
theorem cancel (v a c d u t b n : Int) :
    ((c*v+d*a)*u-n)+v*(t-c*u)-a*(d*u-b) = v*t+a*b-n := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_sub, Int.mul_assoc, Int.mul_assoc,
      Int.mul_left_comm v c, Int.mul_left_comm a d]
  omega

theorem cellPair (v w a e b p q : Int) :
    w*(p-a*b) - v*(q-e*b) = w*p-v*q-(w*a-v*e)*b := by
  rw [Int.mul_sub, Int.mul_sub, Int.sub_mul, Int.mul_assoc, Int.mul_assoc]
  omega

theorem floorTrap (b j : Int) (a : j < b) (z : b < j+1) : False := by omega

-- 3*error is smaller than one common denominator.
theorem lockSum (x y a b c D : Int)
    (u : -D < 3*(x-a*D) ∧ 3*(x-a*D) < D)
    (v : -D < 3*(y-b*D) ∧ 3*(y-b*D) < D)
    (w : -D < 3*(x+y-c*D) ∧ 3*(x+y-c*D) < D) : c=a+b := by
  have hp : 0 < D := by omega
  rcases Int.lt_trichotomy c (a+b) with h|h|h
  · have hm := Int.mul_le_mul_of_nonneg_right (show c+1 ≤ a+b by omega) (show 0 ≤ D by omega)
    rw [Int.add_mul, Int.one_mul, Int.add_mul] at hm
    omega
  · exact h
  · have hm := Int.mul_le_mul_of_nonneg_right (show a+b+1 ≤ c by omega) (show 0 ≤ D by omega)
    rw [Int.add_mul, Int.one_mul, Int.add_mul] at hm
    omega

-- An opposing pair cannot both move strictly inwards along one velocity line.
theorem pinch (x v w : Int) (hv : v > 0) (hw : w > 0)
    (hl : v*x < 0) (hr : 0 < w*x) : False := by
  by_cases h : 0 ≤ x
  · have := Int.mul_nonneg (show 0≤v by omega) h
    omega
  · have := Int.mul_nonpos_of_nonneg_of_nonpos (show 0≤w by omega) (show x≤0 by omega)
    omega

theorem oddCenter (x n D : Int) :
    2*x-(2*n+1)*D=2*(x-n*D)-D := by
  rw [Int.add_mul, Int.one_mul, Int.mul_assoc]
  omega

theorem oddBounds (x T D : Int) :
    (T ≤ x ∧ x ≤ D-T) ↔ (-(D-2*T) ≤ 2*x-D ∧ 2*x-D ≤ D-2*T) := by omega

theorem sameMerge (v w a e : Int) :
    (e-a)*v+(v-w)*a=(e-a)*w+(v-w)*e := by
  rw [Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.sub_mul, Int.mul_comm e v,
      Int.mul_comm a v, Int.mul_comm e w, Int.mul_comm a w]
  omega

theorem oddMerge (i j r v : Int) :
    (2*i)*v+(2*j+1)*(2*r+1)=2*(i*v+j*(2*r+1)+r)+1 := by
  rw [Int.mul_assoc, Int.add_mul, Int.one_mul, Int.mul_assoc]
  omega

-- All positive merges on the normalized short direction in the 8-person example.
theorem onlyMerge (c d : Int) (hc : c > 0) (he : 2*c+d > 0)
    (dup :
     (c = 2*c+d ∨ c = 3*c+d ∨ c = 5*c+2*d ∨ c = 6*c+2*d ∨ c = 7*c+2*d ∨ c = 8*c+3*d) ∨
     (2*c+d = 3*c+d ∨ 2*c+d = 5*c+2*d ∨ 2*c+d = 6*c+2*d ∨ 2*c+d = 7*c+2*d ∨ 2*c+d = 8*c+3*d) ∨
     (3*c+d = 5*c+2*d ∨ 3*c+d = 6*c+2*d ∨ 3*c+d = 7*c+2*d ∨ 3*c+d = 8*c+3*d) ∨
     (5*c+2*d = 6*c+2*d ∨ 5*c+2*d = 7*c+2*d ∨ 5*c+2*d = 8*c+3*d) ∨
     (6*c+2*d = 7*c+2*d ∨ 6*c+2*d = 8*c+3*d) ∨ 7*c+2*d = 8*c+3*d) :
    d = -c := by omega

-- n_i*D, with the six possible joint words stated explicitly.
def Words (D l m n o : Int) : Prop :=
  (l=0 ∧ m=0 ∧ n=0 ∧ o=0) ∨
  (l=0 ∧ m=0 ∧ n=D ∧ o=D) ∨
  (l=0 ∧ m=D ∧ n=D ∧ o=2*D) ∨
  (l=D ∧ m=D ∧ n=2*D ∧ o=2*D) ∨
  (l=D ∧ m=2*D ∧ n=2*D ∧ o=3*D) ∨
  (l=D ∧ m=2*D ∧ n=3*D ∧ o=4*D)

def G (x D : Int) : Prop := D ≤ 7*x ∧ 7*x ≤ 6*D

theorem childWords (D u l m n o : Int) (hd : 0<D)
    (a : G u D) (b : G (2*u-l) D) (c : G (3*u-m) D)
    (d : G (4*u-n) D) (e : G (5*u-o) D)
    (hl : l=0 ∨ l=D) (hm : m=0 ∨ m=D ∨ m=2*D)
    (hn : n=0 ∨ n=D ∨ n=2*D ∨ n=3*D)
    (ho : o=0 ∨ o=D ∨ o=2*D ∨ o=3*D ∨ o=4*D) :
    Words D l m n o := by
  unfold G at *
  unfold Words
  by_cases hu : 7*u < 2*D
  · left
    omega
  right
  by_cases hv : 7*u ≤ 2*D
  · left
    omega
  right
  by_cases hw : 7*u ≤ 3*D
  · left
    omega
  right
  by_cases hx : 7*u ≤ 4*D
  · left
    omega
  right
  by_cases hy : 7*u ≤ 5*D
  · left
    omega
  right
  omega

def F (x D : Int) : Prop := D ≤ 8*x ∧ 8*x ≤ 7*D

theorem noLift (D t b l m n o : Int) (hd : 0<D) (word : Words D l m n o)
    (f1 : F t D) (f2 : F (2*t+b*D) D) (f3 : F (3*t+b*D-l) D)
    (f5 : F (5*t+2*(b*D)-m) D) (f6 : F (6*t+2*(b*D)-n) D)
    (f7 : F (7*t+2*(b*D)-o) D) (f8 : F (8*t+3*(b*D)-o) D) : False := by
  have hb : 0 ≤ b*D ∨ b*D ≤ -D := by
    by_cases h : 0 ≤ b
    · exact Or.inl (Int.mul_nonneg h (by omega))
    · have ht := Int.mul_le_mul_of_nonneg_right (show b ≤ -1 by omega) (show 0 ≤ D by omega)
      rw [Int.neg_mul,Int.one_mul] at ht
      exact Or.inr ht
  unfold Words at word
  unfold F at *
  omega

#print axioms cancel
#print axioms cellPair
#print axioms floorTrap
#print axioms lockSum
#print axioms pinch
#print axioms oddCenter
#print axioms oddBounds
#print axioms sameMerge
#print axioms oddMerge
#print axioms onlyMerge
#print axioms childWords
#print axioms noLift
end Center
