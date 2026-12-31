/- PT-019 CROSS. Lean 4.16.0, core only.
   A and B are signed phase numerators in a shared unit.
   P is one period, D is the forbidden radius. -/
namespace PT019.Cross

def Away (D z : Int) : Prop := D ≤ z ∨ z ≤ -D
def Small (D z : Int) : Prop := -2*D ≤ z ∧ z ≤ 2*D
def Safe (P D z : Int) : Prop := ∀ w : Int, Away D (z-P*w)

theorem wrap {P D z : Int} (pos : 0 < D) (big : 9*D ≤ P)
    (hz : Away D z) (hh : D-P ≤ z ∧ z ≤ P-D) : Safe P D z := by
  intro w
  by_cases p : 1 ≤ w
  · have c := Int.mul_le_mul_of_nonneg_left p (show 0 ≤ P by omega)
    unfold Away
    omega
  by_cases m : w ≤ -1
  · have c := Int.mul_le_mul_of_nonneg_left m (show 0 ≤ P by omega)
    unfold Away
    omega
  have e : w = 0 := by omega
  simpa [e] using hz

theorem other {P D x y : Int} (pos : 0 < D) (big : 9*D ≤ P)
    (a : Away D x) (b : Small D x) (c : Small D y) :
    Safe P D (3*x+y) ∧ Safe P D (3*x-y) := by
  unfold Small at b c
  unfold Away at a
  constructor <;> apply wrap pos big <;> first | (unfold Away; omega) | omega

theorem selected {P D x y : Int} (pos : 0 < D) (big : 9*D ≤ P)
    (a : -D < x ∧ x < D) (b : Away D y)
    (c : -P ≤ 2*y ∧ 2*y ≤ P) :
    Safe P D (3*x+y) ∨ Safe P D (3*x-y) := by
  unfold Away at b
  by_cases h : 0 ≤ x
  · rcases b with u|u
    · left; exact wrap pos big (Or.inl (by omega)) (by omega)
    · right; exact wrap pos big (Or.inl (by omega)) (by omega)
  · rcases b with u|u
    · right; exact wrap pos big (Or.inr (by omega)) (by omega)
    · left; exact wrap pos big (Or.inr (by omega)) (by omega)

theorem commonSign {ι : Type} (i : ι) (x y : ι → Int) (P D : Int)
    (pos : 0 < D) (big : 9*D ≤ P)
    (hx : -D < x i ∧ x i < D) (hy : Away D (y i))
    (hb : -P ≤ 2*y i ∧ 2*y i ≤ P)
    (ho : ∀ j, j ≠ i → Away D (x j) ∧ Small D (x j) ∧ Small D (y j)) :
    (∀ j, Safe P D (3*x j+y j)) ∨ (∀ j, Safe P D (3*x j-y j)) := by
  have a := selected pos big hx hy hb
  rcases a with a|a
  · left
    intro j
    by_cases h : j = i
    · simpa [h] using a
    · obtain ⟨t,u,v⟩ := ho j h
      exact (other pos big t u v).1
  · right
    intro j
    by_cases h : j = i
    · simpa [h] using a
    · obtain ⟨t,u,v⟩ := ho j h
      exact (other pos big t u v).2

-- Distinct coefficients with the same sign of y. Both blocked
-- forces the difference into the open doubled forbidden arc.
theorem difference {P D z w a b : Int}
    (h : -D < z-P*a ∧ z-P*a < D)
    (g : -D < w-P*b ∧ w-P*b < D) :
    -2*D < z-w-P*(a-b) ∧ z-w-P*(a-b) < 2*D := by
  rw [Int.mul_sub]; omega

-- If two reduced rational centers both work at small radii, the
-- cross product is an integer strictly between -1 and 1.
theorem determinant {P D p q x a b : Int}
    (pos : 0 < D) (hp : 0 < p) (hq : 0 < q) (big : 3*D*(p+q) ≤ P)
    (e : -3*D < p*x-P*a ∧ p*x-P*a < 3*D)
    (f : -3*D < q*x-P*b ∧ q*x-P*b < 3*D) :
    q*a = p*b := by
  have e1 := Int.mul_lt_mul_of_pos_right e.1 hq
  have e2 := Int.mul_lt_mul_of_pos_right e.2 hq
  have f1 := Int.mul_lt_mul_of_pos_right f.1 hp
  have f2 := Int.mul_lt_mul_of_pos_right f.2 hp
  have ee : (p*x-P*a)*q = (p*q)*x-P*(q*a) := by
    rw [Int.sub_mul, Int.mul_assoc p, Int.mul_comm x q, ←Int.mul_assoc,
      Int.mul_assoc P, Int.mul_comm a q]
  have ff : (q*x-P*b)*p = (p*q)*x-P*(p*b) := by
    rw [Int.sub_mul, Int.mul_assoc q, Int.mul_comm x p, ←Int.mul_assoc,
      Int.mul_comm q p, Int.mul_assoc P, Int.mul_comm b p]
  rw [ee, Int.neg_mul, Int.neg_mul] at e1
  rw [ee] at e2
  rw [ff, Int.neg_mul, Int.neg_mul] at f1
  rw [ff] at f2
  rw [Int.mul_add] at big
  have h : 0 ≤ P := by
    have t := Int.mul_pos (show 0 < 3*D by omega) hp
    have u := Int.mul_pos (show 0 < 3*D by omega) hq
    omega
  by_cases u : q*a = p*b
  · exact u
  by_cases v : q*a < p*b
  · have m := Int.mul_le_mul_of_nonneg_left (show q*a+1 ≤ p*b by omega) h
    rw [Int.mul_add] at m
    omega
  · have m := Int.mul_le_mul_of_nonneg_left (show p*b+1 ≤ q*a by omega) h
    rw [Int.mul_add] at m
    omega

-- One common directed step t -> t+d. The chosen row uses
-- a signed representative near zero, all other rows a positive one.
theorem restore {ι : Type} (i : ι) (z step : ι → Int) (P D : Int)
    (pos : 0 < D) (big : 9*D ≤ P)
    (a : -D < z i ∧ z i < D)
    (b : D - z i ≤ step i ∧ step i ≤ P - D - z i)
    (c : ∀ j, j ≠ i → D ≤ z j ∧ 0 ≤ step j ∧ step j ≤ P - D - z j) :
    ∀ j, Safe P D (z j + step j) := by
  intro j
  by_cases e : j=i
  · subst j
    exact wrap pos big (Or.inl (by omega)) (by omega)
  · have f := c j e
    exact wrap pos big (Or.inl (by omega)) (by omega)

theorem interval {P D z s L U : Int}
    (bounds : -L ≤ s ∧ s ≤ U)
    (left : L ≤ z-D) (right : U ≤ P-D-z) :
    D ≤ z+s ∧ z+s ≤ P-D := by omega

#print axioms restore
#print axioms interval
#print axioms wrap
#print axioms other
#print axioms selected
#print axioms commonSign
#print axioms difference
#print axioms determinant
end PT019.Cross
