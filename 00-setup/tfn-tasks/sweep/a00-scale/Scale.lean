-- PT-019 SCALE. Lean 4.16.0 core. Only cleared integer identities and implications.
namespace Scale

theorem gap (n k : Int) : n - (n-k) = k := by omega

-- A centered relation, not a statement about existence of a time.
theorem rowReturn (v x a y z : Int) :
    v*(x*y)+z*a = (v*x-a)*y+(y+z)*a := by
  rw [Int.sub_mul, Int.add_mul, Int.mul_assoc, Int.mul_comm y a]
  omega

theorem twoReturns (v x a y z u b t r : Int) :
    v*(x*y+u*t)+(z*a+r*b) =
    ((v*x-a)*y+(v*u-b)*t)+((y+z)*a+(t+r)*b) := by
  rw [Int.mul_add]
  have h1 := rowReturn v x a y z
  have h2 := rowReturn v u b t r
  omega

-- D is a common denominator. The phase h is lifted on the real line.
theorem transferClosed (D A T h err : Int)
    (a : A ≤ h ∧ h ≤ D-A)
    (e : -(A-T) ≤ err ∧ err ≤ A-T) :
    T ≤ h+err ∧ h+err ≤ D-T := by omega

theorem transferStrict (D A T h err : Int)
    (a : A ≤ h ∧ h ≤ D-A)
    (e : -(A-T) < err ∧ err < A-T) :
    T < h+err ∧ h+err < D-T := by omega

theorem centered (D r : Int) (hr : 0 ≤ r ∧ r < D) :
    let y := if 2*r ≤ D then r else r-D;
    -D ≤ 2*y ∧ 2*y ≤ D := by
  dsimp
  split <;> omega

-- Opposite contacts in the interval test. h and k are cleared errors.
theorem eliminate (v w a b x : Int) :
    w*(a-v*x)-v*(b-w*x)=w*a-v*b := by
  rw [Int.mul_sub, Int.mul_sub, Int.mul_left_comm w v x]
  omega

theorem shortMultiple (D x : Int) (hd : D ∣ x)
    (hx : -D < x ∧ x < D) : x = 0 := by
  obtain ⟨k,hk⟩ := hd
  have hp : 0 < D := by omega
  rcases Int.lt_trichotomy k 0 with h|h|h
  · have t := Int.mul_le_mul_of_nonneg_left (show k≤ -1 by omega) (show 0≤D by omega)
    rw [Int.mul_neg, Int.mul_one] at t
    omega
  · rw [hk,h,Int.mul_zero]
  · have t := Int.mul_le_mul_of_nonneg_left (show 1≤k by omega) (show 0≤D by omega)
    rw [Int.mul_one] at t
    omega

theorem gridPair (q x y r : Int) 
    (hx : -r ≤ x ∧ x ≤ r) (hy : -r ≤ y ∧ y ≤ r)
    (hp : q ∣ y-x) (hq : 2*r < q) : x=y := by
  have := shortMultiple q (y-x) hp (by omega)
  omega

theorem noWrap (D z w r q : Int) (hd : 1≤D)
    (hz : -r≤z ∧ z≤r) (hw : -r≤w ∧ w≤r)
    (hq : D*r+r<q) (h : q ∣ w-D*z) : w=D*z := by
  have a := Int.mul_le_mul_of_nonneg_left hz.1 (show 0≤D by omega)
  have b := Int.mul_le_mul_of_nonneg_left hz.2 (show 0≤D by omega)
  rw [Int.mul_neg] at a
  have := shortMultiple q (w-D*z) h (by omega)
  omega

theorem smallDigit (D d i j R : Int)
    (hd : D≤d) (hi : 0≤i) (h : j=d*i) (hr : j≤R) :
    D*i ≤ R := by
  have := Int.mul_le_mul_of_nonneg_right hd hi
  omega

theorem modulusKill (a q g B : Int) (h : g*q ∣ B) :
    g*q ∣ B*a := by
  obtain ⟨u,hu⟩ := h
  exact ⟨u*a,by rw [hu,Int.mul_assoc]⟩

theorem count (all big short heads extra k s f : Int)
    (parts : all=big+short+heads+extra)
    (h1 : big≤f) (h2 : heads≤k) (h3 : extra≤s) :
    all ≤ k+short+s+f := by omega

theorem thirtyEight : ∀ u : Int, u≤12+4+1 → 20≤37-u := by omega

-- A positive and a negative directed width on one unordered pair.
theorem pairSum (v w a b d : Int) :
    w*a+v*(d-b)+(v*b+w*(d-a))=(w+v)*d := by
  rw [Int.mul_sub, Int.mul_sub, Int.add_mul]
  omega

theorem twoDirections (x y f D : Int) (h1 : x < f) (h2 : y < D-f) :
    x+y<D := by omega

theorem threeRows (x y f D : Int) (h : D≤x+y) : f≤x ∨ D-f≤y := by omega

#print axioms pairSum
#print axioms twoDirections
#print axioms threeRows
#print axioms gap
#print axioms rowReturn
#print axioms twoReturns
#print axioms transferClosed
#print axioms transferStrict
#print axioms centered
#print axioms eliminate
#print axioms shortMultiple
#print axioms gridPair
#print axioms noWrap
#print axioms smallDigit
#print axioms modulusKill
#print axioms count
#print axioms thirtyEight
end Scale
