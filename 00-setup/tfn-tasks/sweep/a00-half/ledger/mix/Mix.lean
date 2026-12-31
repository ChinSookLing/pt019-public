-- Lean 4.16.0 core. Local integer lemmas, not the analytic estimates.
namespace Mix
-- Each early edge forces a hit. The tail begins after l disjoint pairs.
theorem tailBound (n k r l : Nat) (h1 : 2*l≤k+1) (h2 : k≤2*l)
    (h3 : k<n) (h4 : l+(n-2*l+1)/3≤r) :
    2*l≤n ∧ n+l≤3*r+1 ∧ 2*n+k≤6*r+2 := by omega

theorem narrowThree (n r : Nat) (hn : n≤4) (hr : n≤3*r) :
    n≤r+2 := by omega

theorem narrowNine (n l r : Nat) (hn : n≤9) (hl : 2≤l)
    (hr : n+l≤3*r+1) : n≤r+5 := by omega

theorem threePairs (N s b : Int) (a : 5*s≤N)
    (e : 2*(b+2*s)+s<3*N) : b+5*s≤2*N := by omega

theorem sixOrMore (n l r : Nat) (hn : 6≤n) (hl : 2≤l)
    (hr : n+l≤3*r+1) : 3≤r := by omega

theorem kBound (n k l r : Nat) (hk : k≤3)
    (hs : k=3 → 6≤n ∧ 2≤l) (hn : 5≤n)
    (hr : n+l≤3*r+1) (h : n≤3*r) : k≤r := by omega

-- t is N/s. P is phi(s), T is t*P, E is the discrepancy.
-- In these statements the aggregated data may all be scaled by s.
theorem part25 (T P E n r : Int)
    (ht : 5*P≤2*T) (hn : 2*T+P≤2*n+2*E)
    (hr : n≤r+2*P) : 2*T≤5*(r+E) := by omega

theorem part5 (T E k r : Int)
    (ht : 0≤T) (hk : T≤2*(k+E))
    (hr : k≤r) : 2*T≤5*(r+E) := by omega

theorem part75 (T P E n r : Int)
    (ht : 15*P≤2*T) (hn : 2*T+P≤2*n+2*E)
    (hr : n≤r+5*P) : 2*T≤5*(r+E) := by omega

theorem part10 (T P E n k r : Int)
    (ht : 10*P≤T) (he : 0≤E)
    (hn : 2*T+P≤2*n+2*E) (hk : T≤2*(k+E))
    (hr : 2*n+k≤6*r+2*P) : 2*T≤5*(r+E) := by omega

theorem pairGap (N s : Int) (hn : 3*s≤N)
    (h : N<6*s) :
    N<3*(2*s) ∧ 3*(2*s)≤2*N ∧ s≠2*s := by omega

theorem splitBudget (holes odds hi a b c d : Int)
    (base : odds≤holes) (parts : holes≤a+b+c+d)
    (low : a≤odds-hi) : hi≤b+c+d := by omega

theorem localClash (left right pot : Nat) (p : 1≤left)
    (q : 1≤right) (b : left+right≤2) (r : left=1 → 1≤pot)
    (s : pot=0) : False := by omega

theorem fifteen : Nat.gcd 15 12 = 3 := by decide

-- Local contradiction after multiplying all counts by 10^6.
-- budget is a verified upper rate in parts per million.
theorem closeBand (N rate lo BCD high : Int)
    (np : 0<N) (lt : rate<1000*lo) (q : BCD≤rate*N)
    (f : lo*N<1000*high) (needed : 1000000*high≤BCD) : False := by
  have m := Int.mul_lt_mul_of_pos_right lt np
  rw [Int.mul_assoc] at m
  omega

theorem closeFirst (N odds rate total : Int)
    (np : 0<N) (lt : rate<125000) (q : total≤rate*N)
    (f : N<8*odds) (needed : 1000000*odds≤total) : False := by
  have m := Int.mul_lt_mul_of_pos_right lt np
  omega

#print axioms tailBound
#print axioms narrowThree
#print axioms narrowNine
#print axioms threePairs
#print axioms sixOrMore
#print axioms kBound
#print axioms part25
#print axioms part5
#print axioms part75
#print axioms part10
#print axioms pairGap
#print axioms splitBudget
#print axioms localClash
#print axioms fifteen
#print axioms closeBand
#print axioms closeFirst
end Mix
