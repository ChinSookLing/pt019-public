/- PT-019. Parts of the counting and retention arguments. All lengths in
   a common integer unit. Hypotheses are explicit, no measure theory. -/
namespace PT019.Scale
-- §2: after the first near rows are counted, the old/new ratio is controlled.
theorem firstReserve {n s e p j u : Nat}
    (hs : p ≤ s) (hj : j+e=p) (hu : 50*s ≤ 10*n*u + 21*j) :
    29*s+21*e ≤ 10*n*u := by omega

theorem combinedRatio {s e : Nat} (h : e ≤ s) :
    29*(29*s+21*e) ≤ 10*29*(3*s+2*e) := by omega

-- Translate the single-step estimate into a relative loss.
-- D is the common denominator of U_j, U_prev and loss.
theorem retainStep {n s d older prev loss : Nat}
    (hs : 1 ≤ s) (base : 29*s*d ≤ 640*(n*prev))
    (back : 29*older ≤ 50*prev)
    (charge : 2560*n*(n*loss) ≤ 5120*(n*older) + 46*d)
    (hn : 0 < n) : n*loss ≤ 4*prev := by
  have t := Nat.mul_le_mul_right d hs
  rw [Nat.one_mul] at t
  have b := Nat.mul_le_mul_left n back
  rw [Nat.mul_left_comm n 29, Nat.mul_left_comm n 50] at b
  rw [Nat.mul_assoc 29] at base
  rw [Nat.mul_assoc 2560] at charge
  apply Nat.le_of_mul_le_mul_left _ hn
  rw [Nat.mul_left_comm n 4]
  omega

-- §3: how many multiplier choices per velocity?
theorem twoChoices {m n y : Nat} (hn : n > 0) (lo : y+n ≤ m*n)
    (hi : m*n < y+3*n) :
    m=(y+n-1)/n+1 ∨ m=(y+n-1)/n+2 := by
  have qr := Nat.mod_add_div (y+n-1) n
  have rem := Nat.mod_lt (y+n-1) hn
  rw [Nat.mul_comm n ((y+n-1)/n)] at qr
  have l : (y+n-1)/n < m := by
    apply Nat.lt_of_mul_lt_mul_right (a:=n)
    omega
  have h : m < (y+n-1)/n + 3 := by
    apply Nat.lt_of_mul_lt_mul_right (a:=n)
    rw [Nat.add_mul]
    omega
  omega

theorem threeChoices {m n y : Nat} (hn : n > 0) (lo : y < m*n)
    (hi : m*n < y+3*n) : (m=y/n+1 ∨ m=y/n+2 ∨ m=y/n+3) := by
  have g := Nat.div_lt_iff_lt_mul hn |>.mpr lo
  have qr := Nat.mod_add_div y n
  have rem := Nat.mod_lt y hn
  rw [Nat.mul_comm n (y/n)] at qr
  have h : m < y/n + 4 := by
    apply Nat.lt_of_mul_lt_mul_right (a:=n)
    rw [Nat.add_mul]
    omega
  omega

theorem ownerBelow {m n b y : Nat} (hb : b < n) (he : y=m*b)
    (hi : m*(n-b) < 3*n) : y < 3*n*n := by
  have a : m ≤ m*(n-b) := Nat.le_mul_of_pos_right _ (by omega)
  have h := Nat.mul_lt_mul_of_pos_right (show m<3*n by omega) (show 0<n by omega)
  have u := Nat.mul_le_mul_left m (Nat.le_of_lt hb)
  omega

theorem backCount {c w q f r s e d v : Nat}
    (total : c+w+q=f+r) (count : r ≤ w+v*s+e+d+1) :
    c+q ≤ f+v*s+e+d+1 := by omega

theorem pureGate {n c q f s e h : Nat}
    (size : 1000 ≤ n) (spread : 100*s ≤ n)
    (tail : 49*n ≤ 100*q) (exc : 1000*e ≤ n)
    (front : 2*(h+f) ≤ n) (rear : c+q ≤ f+2*s+e+1) :
    1000*(c+s+h) ≤ 43*n := by omega

theorem mixedGate {n c q f s e h d : Nat}
    (size : 1000 ≤ n) (spread : 100*s ≤ n)
    (tail : 84*n ≤ 100*q) (exc : 1000*e ≤ n)
    (front : 2*(h+f) ≤ n) (doubles : 3*d ≤ n+6)
    (rear : c+q ≤ f+3*s+e+d+1) :
    1000*(c+s+h) ≤ 43*n := by omega

theorem gateClash {n c s h : Nat} (_size : 0 < n)
    (cnt : 1000*(c+s+h) ≤ 43*n)
    (block : 95*99*n < 2000*(108*(c+s)+95*h)) : False := by omega

theorem oneGate {n c q f s e : Nat}
    (size : 1000 ≤ n) (spread : 100*s ≤ n) (tail : s ≤ q)
    (exc : 1000*e ≤ n) (front : 6*f ≤ n)
    (rear : c+q ≤ f+2*s+e+1) : 3000*(c+s) ≤ 566*n := by omega

theorem decayConstant : 25^100 < 64*24^100 := by decide
theorem exceptionConstant : 48*6^4*1000 < 95^4 := by decide
theorem logarithmConstant :
    3*4999^3*(2000*566*40+3000*999) <
    2*(3*995*4999^2+995^3)*3000*999*40 := by decide

#print axioms firstReserve
#print axioms combinedRatio
#print axioms retainStep
#print axioms twoChoices
#print axioms threeChoices
#print axioms ownerBelow
#print axioms backCount
#print axioms pureGate
#print axioms mixedGate
#print axioms gateClash
#print axioms oneGate
#print axioms decayConstant
#print axioms exceptionConstant
#print axioms logarithmConstant
end PT019.Scale
