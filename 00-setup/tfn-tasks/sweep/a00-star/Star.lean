-- PT-019. Lean core 4.16. Integer identities and specified finite certificates.
namespace Star

def H (v w p q : Int) : Int := v*(q+1)-w*p

theorem translate (v w p q k : Int) :
    H v w (p+v*k) (q+w*k) = H v w p q := by
  unfold H
  simp only [Int.mul_add, Int.mul_one, Int.mul_left_comm w v]
  omega

theorem across (v w p q a b : Int) :
    H v w (p-a) (q-b) = H v w p q + (w*a-v*b) := by
  unfold H
  simp only [Int.mul_add, Int.mul_sub, Int.mul_one]
  omega

theorem twoRows (v w p q a b t x : Int) :
    w*(v*t+a*x-p)+v*(1-(w*t+b*x-q)) =
      H v w p q + x*(w*a-v*b) := by
  unfold H
  simp only [Int.mul_sub, Int.mul_add, Int.mul_one]
  rw [Int.mul_left_comm w v, Int.mul_left_comm x w, Int.mul_left_comm x v,
      Int.mul_comm x a, Int.mul_comm x b]
  omega

theorem triangle (v w u p q r : Int) :
    u*H v w p q = w*H v u p r + v*H u w r q - v*w := by
  unfold H
  simp only [Int.mul_add, Int.mul_sub, Int.mul_one]
  rw [Int.mul_left_comm u v, Int.mul_left_comm u w, Int.mul_left_comm w v,
      Int.mul_comm u v, Int.mul_comm w v]
  omega

-- H, cap, cost, requirement all in the same scaled integer units.
theorem sameBlocker (z cap x y req : Int) (bad : z ≤ cap)
    (a : req ≤ z + x) (b : req ≤ z + y) :
    req-cap ≤ x ∧ req-cap ≤ y := by omega

theorem exclude (z cap x y req : Int) (a : req ≤ z+x) (b : req ≤ z+y)
    (e : x < req-cap ∨ y < req-cap) : cap < z := by omega

theorem opposite (h h' D s : Int) (sum : h+h'=s+D)
    (short : -s < 2*D) (a : 4*h<s) (b : 4*h'<s) : False := by omega

-- With p_i=a_i-X, p_j=a_j-Y, the other end has word p+A.
theorem twice (v w p q X Y : Int) :
    H v w (p+(p+X)) (q+(q+Y)) =
      2*H v w p q - v*(1-Y) - w*X := by
  unfold H
  simp only [Int.mul_add, Int.mul_sub, Int.mul_one]
  omega

theorem movesAway (v w p q : Int) :
    H v w (p+p) (q+(q+1)) = 2*H v w p q := by
  have h := twice v w p q 0 1
  simpa using h

theorem viaTwelve (l r h : Int) (a : 8 ≤ l) (b : 24 ≤ r)
    (tr : 12*h=27*l+20*r-540) : 13 ≤ h := by omega

-- N=8. A pair is potentially blocking iff at u=1/7 it passes this test.
-- On both specified records (c,d,b)=(1,-1,0); thresholds are 1/7 and 1/8.
def pair8 (v w a b : Nat) : Bool :=
  let g := Nat.gcd v w
  decide (v ≠ w ∧ v+w+w*a ≤ v*b + 7*g*((v+w-1)/(8*g)))

def check8 (a : List Nat) (i j : Nat) : Bool :=
  (List.range 7).all fun v => (List.range 7).all fun w =>
    pair8 (v+1) (w+1) (a[v]!) (a[w]!) == (v+1 == i && w+1 == j)

theorem first8 : check8 [0,1,1,2,2,2,3] 5 4 = true := by decide
theorem second8 : check8 [0,0,1,1,1,1,2] 2 7 = true := by decide
theorem disjoint8 (v w : Nat) (a : v=5 ∧ w=4) (b : v=2 ∧ w=7) : False := by omega

-- x and s are a common denominator times the two real coordinates.
theorem eliminate (v a c d x s : Int) :
    v*(c*x)+a*(d*x)-a*s = (c*v+d*a)*x-a*s := by
  rw [Int.add_mul, Int.mul_assoc, Int.mul_assoc, Int.mul_left_comm v c, Int.mul_left_comm a d]

theorem scaleBridge (v a c d l r : Int) :
    v*r-(c*v+d*a)*l = v*(r-c*l) - d*(a*l) := by
  rw [Int.add_mul, Int.mul_sub, Int.mul_assoc, Int.mul_assoc, Int.mul_left_comm c v]
  omega

theorem bothSides (x D L : Int) (lo : L ≤ x ∨ L ≤ -x) (hl : 0 < L)
    (hi : x ≤ D-L ∧ -x ≤ D-L) :
    let r := if x < 0 then D+x else x
    L ≤ r ∧ r ≤ D-L := by
  dsimp
  split <;> omega

theorem align (c d k l r s : Int)
    (h : d*k-c*l=1-c) :
    c*(r-s-l*r) = (r-c*s)-d*(k*r) := by
  have a := congrArg (fun z : Int => z*r) h
  simp only [Int.sub_mul, Int.one_mul, Int.mul_assoc] at a
  simp only [Int.mul_sub]
  omega

theorem alignChild (v a n c d u r s : Int)
    (h : v*(c*u)+a*(d*u)-n*r = s) :
    (c*v+d*a)*u - n*r = s := by
  rw [Int.add_mul, Int.mul_assoc, Int.mul_assoc, Int.mul_left_comm c v, Int.mul_left_comm d a]
  exact h

-- At (3,4,7,11,15,18) with W=(3,4,7,3,7,10), D=8,
-- signs forced by the upper bounds and s>=1. Rows 3 and 18 pin s.
theorem scalePointOnly (L R : Int) (one : R ≤ L)
    (low3 : 8*L ≤ 7*(3*L-3*R) ∨ 8*L ≤ 7*(3*R-3*L))
    (low18 : 8*L ≤ 7*(18*R-10*L) ∨ 8*L ≤ 7*(10*L-18*R))
    (high7 : 6*(7*L-7*R) ≤ 40*R) :
    13*L = 21*R := by omega

theorem coprimeFailure (k l : Int) (h : 4*k-0*l=1-0) : False := by omega

def valid (N a D : Nat) (V : List Nat) : Bool :=
  V.all fun v => let r := (v*a)%D
                 decide (D ≤ N*r ∧ D ≤ N*(D-r))

theorem contact8 : valid 8 1 8 [1,2,3,4,5,6,7] = true := by decide
theorem via12 : valid 4 1 16 [12,20,27] = true := by decide
theorem falseCandidate : valid 6 1 6 [1,5,22,25,28] = true := by decide
theorem variableParent : valid 7 1 21 [3,4,7,11,15,18] = true := by decide
theorem variableChild : valid 6 1 13 [3,4,7,3,7,10] = true := by decide
theorem peakExample : valid 5 1 15 [3,4,7,10] = true := by decide
theorem peakChild : valid 4 1 12 [3,4,7,7] = true := by decide
#print axioms translate
#print axioms across
#print axioms twoRows
#print axioms triangle
#print axioms sameBlocker
#print axioms exclude
#print axioms opposite
#print axioms twice
#print axioms movesAway
#print axioms viaTwelve
#print axioms first8
#print axioms second8
#print axioms disjoint8
#print axioms eliminate
#print axioms scaleBridge
#print axioms bothSides
#print axioms align
#print axioms alignChild
#print axioms scalePointOnly
#print axioms coprimeFailure
#print axioms contact8
#print axioms via12
#print axioms falseCandidate
#print axioms variableParent
#print axioms variableChild
#print axioms peakExample
#print axioms peakChild
end Star
