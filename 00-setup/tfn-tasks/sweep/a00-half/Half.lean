-- PT-019 HALF. Lean core 4.16.0. Local integer implications only.
namespace Half

-- At the two lifts the circular distances of an odd row sum to a half.
theorem halfArc (D r : Int) (hr : 0 ≤ r ∧ r < 2*D) :
    min r (2*D-r) + (if r < D then min (r+D) (D-r)
      else min (r-D) (3*D-r)) = D := by
  split <;> omega

-- An even s and a residue 1 force an odd speed.
theorem unitParity (j v s a : Int) (hs : 2 ∣ s) (ha : j*v-s*a=1) :
    ¬ 2 ∣ v := by
  intro h
  obtain ⟨k,hk⟩ := h
  obtain ⟨l,hl⟩ := hs
  rw [hk,hl,Int.mul_left_comm j 2,Int.mul_assoc] at ha
  omega

-- For low nonmultiples set D=N*E, U=s*E, X=lambda*E*v.
theorem onlyOne (D U X H : Int) (h : 0<U ∧ U<D) (ht : 0<X ∧ X+U<2*D)
    (hn : H≠0) (hit : -U≤D*H-X ∧ D*H-X≤U) :
    H=1 ∧ D-U≤X := by
  by_cases ha : H≤ -1
  · have := Int.mul_le_mul_of_nonneg_left ha (show 0≤D by omega)
    rw [Int.mul_neg, Int.mul_one] at this
    omega
  by_cases hb : H≥2
  · have := Int.mul_le_mul_of_nonneg_left hb (show 0≤D by omega)
    omega
  have : H=1 := by omega
  subst H
  rw [Int.mul_one] at hit
  omega

-- mN belongs to an open interval of length 2N.
theorem atMostTwo (N v x y z : Int) (a : v<x) (b : x+N≤y)
    (c : y+N≤z) (d : z<v+2*N) : False := by omega

theorem consecutive (N v m n : Int) (hn : N>0) (a : v<m*N)
    (b : m<n) (c : n*N<v+2*N) : n=m+1 := by
  by_cases h : m+2≤n
  · have t := Int.mul_le_mul_of_nonneg_right h (show 0≤N by omega)
    rw [Int.add_mul] at t
    omega
  omega

-- Only multipliers 1, 2 or 3 can mark a low row.
theorem lowMult (m N v : Int) (hn : 0<N) (h : v≤2*N) (hm : m*N<v+2*N) :
    m<4 := by
  by_cases a : 4≤m
  · have := Int.mul_le_mul_of_nonneg_right a (show 0≤N by omega)
    omega
  omega

theorem thirdHigh (N s : Int) (h : 3*(N-s)<2*N) : N<3*s := by omega

theorem doubleFast (N v x y : Int) (a : v<x) (b : x+N≤y)
    (d : 2*N<v) : 3*N<y := by omega

-- If 3 does not divide s, it cannot divide either possible extra row.
theorem extraResidues (s : Int) (a : ¬ 3 ∣ s) : ¬ 3 ∣ 2*s ∧ ¬ 3 ∣ 4*s := by omega

-- A second target 2s in the middle block can only be served by 2s or 4s.
theorem secondLow (N s m : Int) (ha : N<3*s) (hb : 2*s<N)
    (hm : 0<m) (hc : m*(2*s)≤2*N) : m=1 ∨ m=2 := by
  by_cases h : 3≤m
  · have := Int.mul_le_mul_of_nonneg_right h (show 0≤2*s by omega)
    omega
  omega

-- Cost algebra in units scaled to clear denominators.
theorem lossEven (Z R Q T : Int) (h1 : 2*T≤R+2*Q)
    (h2 : 100*Q≤R) (h3 : Z≤8*T+10*R) (h4 : 0<R) : Z<15*R := by omega

theorem lossOdd (Z R Q T : Int) (h1 : T≤R+Q)
    (h2 : 100*Q≤R) (h3 : Z≤4*T+5*R) (h4 : 0<R) : Z<10*R := by omega

theorem highCost (N r h phi s : Int) (a : phi≤h+r+s) (b : 2*s≤3*r)
    (c : 0<r) (d : 7000*r≤N) (e : 100*h≤21*N)
    (f : 10000*phi>2116*N) : False := by omega

-- ell counts all fast rows, eF counts even ones, w can be paid twice.
theorem parityQuota (N o ell e eF w J T G : Nat)
    (a : T+G≤e+eF+w+J) (b : o+ell+e<N) (c : eF≤ell) :
    o+T+G<N+w+J := by omega

-- For the high-odd corollary. Error parameters entered in common scaled units.
theorem highBand (N o H T G R : Int) (a : 200*o≥133*N)
    (b : 3*T≥N-3*R) (c : 450*G>N)
    (d : o+T+G<N+H) (e : 10000*(H+R)≤N) (f : 0<N) : False := by omega

-- The half shift can be blocked at p=s/2 while the unshifted point survives.
theorem halfWitness (N p r : Int) (hp : p=2*r-1) :
    (32*N-17)+32*N*p - 64*N*r = -17 := by
  rw [hp, Int.mul_sub, Int.mul_one, ← Int.mul_assoc]
  have h : 32*N*2=64*N := by omega
  rw [h]
  omega

end Half
#print axioms Half.halfArc
#print axioms Half.unitParity
#print axioms Half.onlyOne
#print axioms Half.atMostTwo
#print axioms Half.consecutive
#print axioms Half.lowMult
#print axioms Half.thirdHigh
#print axioms Half.doubleFast
#print axioms Half.extraResidues
#print axioms Half.secondLow
#print axioms Half.lossEven
#print axioms Half.lossOdd
#print axioms Half.highCost
#print axioms Half.parityQuota
#print axioms Half.highBand
#print axioms Half.halfWitness
