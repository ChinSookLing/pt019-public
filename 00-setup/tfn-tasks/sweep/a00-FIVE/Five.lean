-- PT-019 | FIVE, local integer checks, Lean 4.16.0 core.
-- These lemmas do not assume or prove the global existence statement.
namespace Five

-- In P3 the first two rows force a unique positive primitive merge
-- after s in {1,2} has been proved by the divisibility argument.
theorem merge (s c d : Int) (small : s = 1 ∨ s = 2)
    (eq : s = 3*c+d) (pos1 : 0 < c) (pos2 : 0 < 2*c+d) :
    s = 2 ∧ c = 1 ∧ d = -1 := by omega

-- With u in the first turn, n_1=n_2=0. T is the numerator of t.
theorem normalize (T D b : Int) (left : 0 < T) (right : T < D)
    (lo : 0 < 2*T+b*D) (hi : 2*T+b*D < D) :
    (b = 0 ∧ 2*T < D) ∨ (b = -1 ∧ D < 2*T) := by
  have dp : 0 < D := by omega
  by_cases h : 1 ≤ b
  · have z := Int.mul_le_mul_of_nonneg_right h (Int.le_of_lt dp)
    rw [Int.one_mul] at z
    omega
  by_cases h' : b ≤ -2
  · have z := Int.mul_le_mul_of_nonneg_right h' (Int.le_of_lt dp)
    omega
  have bb : b = 0 ∨ b = -1 := by omega
  rcases bb with hb|hb
  · subst b; rw [Int.zero_mul] at hi; omega
  · subst b; rw [Int.neg_mul, Int.one_mul] at lo; omega

theorem noStraddle (a b p z D : Int) (hD : 0 < D)
    (ha : p*D < a) (hb : b < (p+1)*D) (h : a < z*D) (h' : z*D < b) : False := by
  by_cases e : z ≤ p
  · have le := Int.mul_le_mul_of_nonneg_right e (Int.le_of_lt hD)
    omega
  have f : p+1 ≤ z := by omega
  have ge := Int.mul_le_mul_of_nonneg_right f (Int.le_of_lt hD)
  omega

theorem selectMultiple (v : Int) (nz : v % 3 ≠ 0) :
    (v % 3 = 2 ∨ (2*v) % 3 = 2) ∧ (v % 3 = 1 ∨ (2*v) % 3 = 1) := by omega

-- If the sum lies between k*m and (k+1)*m and the other row v is small.
theorem height (m k v H : Int) (hm : 0 < m) (hk : k < m)
    (hv : 0 < v) (vlow : v < m)
    (lo : m*H < m*k+v) (hi : m*k+v ≤ (m+1)*H) :
    H = k ∧ v ≤ k := by
  rw [Int.add_mul, Int.one_mul] at hi
  have a : H ≤ k := by
    by_cases h : H ≤ k
    · exact h
    have h' : k+1 ≤ H := by omega
    have hh := Int.mul_le_mul_of_nonneg_left h' (Int.le_of_lt hm)
    rw [Int.mul_add, Int.mul_one] at hh
    omega
  by_cases e : H = k
  · subst H; omega
  have g : H+1 ≤ k := by omega
  have b := Int.mul_le_mul_of_nonneg_left g (Int.le_of_lt hm)
  rw [Int.mul_add, Int.mul_one] at b
  omega

theorem deficit (m k : Int) : (m+1)*k-(m*k+1) = k-1 := by
  rw [Int.add_mul, Int.one_mul]; omega

theorem spare (m T D l g z bad u : Int)
    (partition : m = (T-z)+(m-1-T-D)+u+l)
    (separate : D = g+bad) : (l-g)+u = 1+z+bad := by omega

theorem quota (l g u : Int) (hg : g ≤ l) (hu : 0 ≤ u)
    (sp : l-g+u=1) : (l=g ∧ u=1) ∨ (l=g+1 ∧ u=0) := by omega

theorem errorBand (m K ld l e : Int) (bound : 64*K ≤ m)
    (l₁ : 1 ≤ l) (l₂ : l < 8*K) (a : 1 ≤ ld) (b : ld < 16*K)
    (emin : -1 ≤ e) (emax : e ≤ 1) :
    3 ≤ 2*(ld+l)+e ∧ 2*(ld+l)+e ≤ 2*(m+1)-1 := by omega

-- With denominator 2m+4, leaving three units each side suffices.
theorem closedMargin (m a : Int) (hm : 4 ≤ m) (lo : 3 ≤ a)
    (hi : a ≤ 2*m+1) : 2*m+4 ≤ m*a ∧ 2*m+4 ≤ m*(2*m+4-a) := by
  have h : 3 ≤ 2*m+4-a := by omega
  have m0 : 0 ≤ m := by omega
  have a1 := Int.mul_le_mul_of_nonneg_left lo m0
  have a2 := Int.mul_le_mul_of_nonneg_left h m0
  omega

theorem firstUnit : Nat.gcd 13 2310 = 1 ∧
    (List.range 11).all (fun i => decide (Nat.gcd (i+2) 2310 ≠ 1)) = true := by decide
theorem worst : 4*2313 < (10023:Nat) := by decide
theorem peak : 2312*3 < (6937:Nat) ∧ 2313*3-6937 = (2:Nat) := by decide
theorem ceiling : 1620*2^14 < (2^27:Nat) := by decide

end Five
#print axioms Five.merge
#print axioms Five.normalize
#print axioms Five.noStraddle
#print axioms Five.selectMultiple
#print axioms Five.height
#print axioms Five.deficit
#print axioms Five.spare
#print axioms Five.quota
#print axioms Five.errorBand
#print axioms Five.closedMargin
#print axioms Five.firstUnit
#print axioms Five.worst
#print axioms Five.peak
#print axioms Five.ceiling
