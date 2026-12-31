-- PT-019 A00. Uses the core-only Sift.lean of the prior package.
import Sift
namespace TurnBack

-- If a < y < N and u <= N, no larger representative congruent to y is possible.
theorem lastRep (d a N u y : Int) (de : N=d+a) (ha : a<y) (hu : u≤N)
    (hc : d ∣ u-y) : u ≤ y := by
  by_cases h : 0<u-y
  · have := Int.le_of_dvd h hc
    omega
  omega

-- If u*j = y*j = 1 mod d, multiply the former by y to remove j.
theorem sameRep (d u j y : Int) (hu : d ∣ u*j-1) (hy : d ∣ j*y-1) :
    d ∣ u-y := by
  obtain ⟨k,hk⟩ := hu
  obtain ⟨l,hl⟩ := hy
  have a := congrArg (fun z : Int => z*y) hk
  have b := congrArg (fun z : Int => u*z) hl
  simp only [Int.sub_mul,Int.one_mul,Int.mul_assoc] at a
  change u*(j*y-1) = u*(d*l) at b
  rw [Int.mul_sub,Int.mul_one,Int.mul_left_comm u d l] at b
  refine ⟨k*y-u*l,?_⟩
  rw [Int.mul_sub d]
  omega

-- lambda = L / E, s=y. Valid through the entire open interval.
theorem oneRoom (L E u y P : Int) (he : 0<E) (hu : 0<u) (h1 : u≤y)
    (hl : 3*L<4*E) (hy : 4*y<3*P) : L*u < E*P := by
  have a := Int.mul_lt_mul_of_pos_right hl hu
  have b := Int.mul_lt_mul_of_pos_left (show 4*u<3*P by omega) he
  rw [Int.mul_assoc, Int.mul_assoc] at a
  rw [Int.mul_left_comm E 4,Int.mul_left_comm E 3] at b
  omega

-- D=m*N*E, A=m*a*E, X=L*u. Fractional numerator D*r-X over d*D.
theorem lowStrict (d D A X r : Int) (ha : 0<A) (hd : A<D)
    (hx : 0<X ∧ X<D) (hr : 1≤r ∧ r<d) (h : r=1 → X<A) :
    D-A < D*r-X ∧ D*r-X < D*d-(D-A) := by
  have p : 0<D := by omega
  have h1 := Int.mul_le_mul_of_nonneg_left (show r≤d-1 by omega) (show 0≤D by omega)
  rw [Int.mul_sub, Int.mul_one] at h1
  by_cases h2 : r=1
  · subst r
    rw [Int.mul_one] at *
    omega
  · have h3 := Int.mul_le_mul_of_nonneg_left (show 2≤r by omega) (show 0≤D by omega)
    omega

theorem atMostOneMark (N e x y : Int) (a : e < x) (b : x+2*N ≤ y)
    (c : y < e+2*N) : False := by omega

-- c is the number of marks, z the unassigned fast rows plus the odd low rows.
theorem countFree (ell o holes c J z : Nat) (a : o+ell ≤ holes)
    (b : holes=c+J) (d : z+c=o+ell) : z ≤ J := by omega

theorem yRange (P m a y : Int) (hp : P=m*a) (hm : 2≤m) (ha : 0<a)
    (hy : P<2*y) : a<y := by
  have := Int.mul_le_mul_of_nonneg_right hm (show 0≤a by omega)
  omega

-- H=w*j-k*d, y*j=1 mod d. The opposed sign in SIFT is removed here.
theorem congr (N d a a' b w j H y : Int) (hn : N=d+a) (hw : w=b*(N-a'))
    (h1 : d ∣ H-w*j) (h2 : d ∣ j*y-1) : d ∣ H*y-b*(a-a') := by
  apply Sift.residue d a a' b H y (-j) w N hw hn
  · rw [Int.mul_neg, ← Int.sub_eq_add_neg]
    exact h1
  · rw [Int.neg_mul, show -(j*y)+1= -(j*y-1) by omega]
    exact Int.dvd_neg.mpr h2

-- Fused no-block lemma. The Bezout pair certifies gcd(y,b)=1.
theorem smallImpossible (N d a a' b w j H y P U X Y : Int)
    (hn : N=d+a) (hw : w=b*(N-a')) (h1 : d ∣ H-w*j) (h2 : d ∣ j*y-1)
    (ha : 0<a ∧ 2*a≤P) (ha' : 0<a' ∧ 2*a'≤P) (hne : a≠a')
    (hy : P<2*y ∧ 4*y<3*P) (hb : 0<b ∧ b≤U) (hd : 2*(U*P)<d)
    (hr : 0≤H ∧ H≤b) (cop : X*y+Y*b=1) : False := by
  have cv := congr N d a a' b w j H y hn hw h1 h2
  have bp := Int.mul_le_mul_of_nonneg_right hb.2 (show 0≤P by omega)
  have ba := Int.mul_le_mul_of_nonneg_left (show a≤P by omega) (show 0≤b by omega)
  have bc := Int.mul_le_mul_of_nonneg_left (show y+a'≤P+P by omega) (show 0≤b by omega)
  rw [Int.mul_add b P P] at bc
  have bp0 := Int.mul_nonneg (show 0≤b by omega) (show 0≤P by omega)
  have eq := Sift.unwrap a a' b H y d cv (by omega) (by omega) hb.1 (by omega) hr
      (by omega) (by omega)
  have pos := Sift.positiveDifference a a' b H y hne hb.1 (by omega) hr.1 eq
  have div : y ∣ a-a' := by
    refine ⟨X*(a-a')+Y*H, ?_⟩
    have t := congrArg (fun z : Int => z*(a-a')) cop
    simp only [Int.add_mul, Int.one_mul, Int.mul_assoc] at t
    rw [← eq, Int.mul_comm H y] at t
    rw [Int.mul_add, Int.mul_left_comm y X, Int.mul_left_comm y Y]
    exact t.symm
  have := Int.le_of_dvd pos div
  omega

-- Z=A^2 * (number of free + discarded rows), L=A^2 * number of large rows,
-- T=A^2 * labels, F=A^2 * rounding loss, P=max substitution parameter.
theorem labelGap (P Z L T F : Int) (hp : 0<P)
    (hz : 1000000*Z ≤ P) (hl : 8192*L ≤ P)
    (hf : 1000000*F ≤ P) (ht : P ≤ 400*(T+F)) :
    2000*(T-16*(L+Z)) > P := by omega

theorem noCover (P Z L T F : Int) (hp : 0<P)
    (hz : 1000000*Z ≤ P) (hl : 8192*L ≤ P)
    (hf : 1000000*F ≤ P) (ht : P ≤ 400*(T+F)) (hc : T≤16*(L+Z)) : False := by
  have := labelGap P Z L T F hp hz hl hf ht
  omega

-- Z=A*(ell+o), T=A*unfiltered labels, F=A*rounding loss, D=A*ell.
theorem firstBound (D Z T F P : Int) (hd : 0<D) (hz : 1000000*Z≤1000001*D)
    (hf : 1000000*F ≤ D) (ht : P ≤ 40*(T+F)) (hc : T ≤ 16*Z) :
    P < 800*D := by omega

theorem shape (ell o sigma Eodd J C holes : Nat)
    (a : o+ell ≤ holes) (b : holes=C+J) (c : C+Eodd≤ell)
    (d : sigma=o+Eodd) (h : J=0) : sigma=0 ∧ holes=ell ∧ C=ell := by omega

-- On [1/(N+1),1/N] for the halved speeds the end distances are
-- P/N and (P+m)/(N+1) from the same integer m.
theorem addWindow (N m P : Int) (hp : 0<P) (hm : m≤P)
    (hn : 8*P<N) : 1≤P ∧ P+m≤N := by omega

end TurnBack
#print axioms TurnBack.lastRep
#print axioms TurnBack.sameRep
#print axioms TurnBack.oneRoom
#print axioms TurnBack.lowStrict
#print axioms TurnBack.atMostOneMark
#print axioms TurnBack.countFree
#print axioms TurnBack.yRange
#print axioms TurnBack.congr
#print axioms TurnBack.smallImpossible
#print axioms TurnBack.labelGap
#print axioms TurnBack.noCover
#print axioms TurnBack.firstBound
#print axioms TurnBack.shape
#print axioms TurnBack.addWindow
