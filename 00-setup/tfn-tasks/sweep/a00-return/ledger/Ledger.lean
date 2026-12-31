-- Lean 4.16.0 core. All products of variable parameters are pre-scaled
-- in these local implications. No inference about existence of a time here.
namespace Ledger

-- x is 2*m*N. Different m give numbers spaced by at least 2*N.
theorem narrow (N e x y z : Int) (a : e < x) (b : x+2*N ≤ y)
    (c : y+2*N ≤ z) (d : z ≤ e+4*N) : False := by omega

theorem wide (N e x y : Int) (a : e < x) (b : x+2*N ≤ y)
    (d : y ≤ e+2*N) : False := by omega

-- t represents lambda*v, so a blocker obeys
-- |N*r - t| <= q. v is in C. Strict upper bounds follow from the open interval.
theorem narrowResidue (N q rN t : Int) (a : q < 2*N)
    (b : t < 2*N-q) (c : 0 ≤ t)
    (d : rN ≤ t+q) (e : t ≤ rN+q) : -2*N < rN ∧ rN < 2*N := by omega

theorem wideResidue (N q rN t : Int) (a : q < 2*N) (_b : N < q)
    (c : 4*t < 5*(2*N-q)) (d : 0 ≤ t)
    (e : rN ≤ t+q) (f : t ≤ rN+q) : -2*N < rN ∧ rN < 3*N := by omega

theorem mediumResidue (N q t rN : Int) (a : q ≤ N) (b : 0 < t)
    (c : t < 2*N-q) (d : rN ≤ t+q) (e : t ≤ rN+q) :
    -N < rN ∧ rN < 2*N := by omega

theorem smallPair (N q rN t : Int) (_a : 3*q ≤ N) (b : 0 < t)
    (c : t < N-q) (d : rN ≤ t+q) (e : t ≤ rN+q) :
    -N < rN ∧ rN < N := by omega

theorem sumResidue (N q rN t : Int) (a : t < 3*N-q)
    (b : q-3*N < t) (c : rN ≤ t+q) (d : t ≤ rN+q) :
    -3*N < rN ∧ rN < 3*N := by omega

theorem tailResidue (N q rN t : Int) (a : t < 2*N-q)
    (b : q-2*N < t) (c : rN ≤ t+q) (d : t ≤ rN+q) :
    -2*N < rN ∧ rN < 2*N := by omega

theorem sumRepresentatives (N b s : Int) (a : N < b) (h : 0 < s) :
    2*N < 2*b ∧ 2*b+s - 2*b = s ∧ 2*N < 2*b+s := by omega

theorem tailRepresentatives (N b s d : Int) (a : 0 < N) (u : d=b+s)
    (v : 3*N ≤ 2*b+s) : 2*N < 2*d-s ∧ d-s=b := by omega

theorem widerCost (P o l E r : Int) (a : P ≤ 2*o+20*l+r)
    (b : 5*r ≤ 2*P+10*E) : 3*P ≤ 10*o+100*l+10*E := by omega

theorem compress (o l h A B C D loss : Nat) (a : o+l ≤ A+B+C+D+loss)
    (b : A+h ≤ o) : h+l ≤ B+C+D+loss := by omega

theorem excess (o l eOdd H J : Nat) (a : o+l ≤ H)
    (b : H+eOdd ≤ J+l) : o+eOdd ≤ J := by omega

theorem auxiliary (N s h fill E : Nat) (a : s ≤ 5*(h+fill+E))
    (b : 250*fill ≤ N) (c : 8192*E ≤ N) :
    2048000*s ≤ 5*(2048000*h+8442*N) := by omega

theorem familyCount (m bad good : Nat) (_a : 0 < m) (b : bad ≤ 16*m)
    (c : 24*m ≤ bad+good+1) : 3*m ≤ good := by omega

theorem lastBin : 91148+7643+6981+1053+76573+320+282=184000 := by decide

end Ledger
#print axioms Ledger.narrow
#print axioms Ledger.wide
#print axioms Ledger.narrowResidue
#print axioms Ledger.wideResidue
#print axioms Ledger.mediumResidue
#print axioms Ledger.smallPair
#print axioms Ledger.sumResidue
#print axioms Ledger.tailResidue
#print axioms Ledger.sumRepresentatives
#print axioms Ledger.tailRepresentatives
#print axioms Ledger.widerCost
#print axioms Ledger.compress
#print axioms Ledger.excess
#print axioms Ledger.auxiliary
#print axioms Ledger.familyCount
#print axioms Ledger.lastBin

namespace Ledger
-- e = 2*N*m - 2*d, and d = m*(N-q/2).  k stands for N*m.
theorem takeEquality (N d k e : Int) (a : 0 < 2*d) (b : 2*d < 2*N)
    (c : e = 2*k-2*d) : 1 ≤ d ∧ d ≤ N-1 ∧ 2 ≤ 2*k-e ∧ 2*k-e ≤ 2*N-2 := by omega

theorem noHolesLeft (o l oddE H : Nat) (a : o+l ≤ H) (b : H+oddE ≤ l) :
    o=0 ∧ oddE=0 ∧ H=l := by omega
end Ledger
#print axioms Ledger.takeEquality
#print axioms Ledger.noHolesLeft
