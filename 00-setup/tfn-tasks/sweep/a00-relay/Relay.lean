-- Local arithmetic only. Lean 4.16.0, core, no imports.
namespace Relay
-- After scaling the two speeds by a common divisor, the positive determinant is 1.
theorem det_one (N r s h : Nat) (hr : r ≤ N) (hs : s ≤ N)
    (hp : 0 < h) (hover : N*h < r+s) : h=1 := by
  by_cases a : 2 ≤ h
  · have b := Nat.mul_le_mul_left N a
    omega
  · omega

-- The integer quotient in the recurrence is forced.
theorem next_coeff (N r s t c : Nat) (ht : t ≤ N) (hst : N < s+t)
    (h : r+t=c*s) : (N+r)/s=c := by
  apply Nat.div_eq_of_lt_le
  · omega
  · rw [Nat.add_mul, Nat.one_mul]
    omega

theorem turn (N r s t c : Nat)
    (hr : 3*r ≤ 2*N) (hs : 3*s ≤ 2*N) (ht : 3*t ≤ 2*N)
    (hrs : N < r+s) (hst : N < s+t) (he : r+t=c*s) :
    c=2 ∨ (c=3 ∧ 9*s ≤ 4*N) := by
  have lo : 2 ≤ c := by
    by_cases a : c ≤ 1
    · have b := Nat.mul_le_mul_right s a
      omega
    · omega
  have hi : c < 4 := by
    by_cases a : 4 ≤ c
    · have b := Nat.mul_le_mul_right s a
      omega
    · omega
  by_cases h3 : c=3
  · subst c
    right
    constructor <;> omega
  · omega

-- A fourth vertex rules out both turns. This is the local step for an AP.
theorem four (N r s t u c d : Nat)
    (hr : 3*r ≤ 2*N) (hs : 3*s ≤ 2*N) (ht : 3*t ≤ 2*N) (hu : 3*u ≤ 2*N)
    (hrs : N < r+s) (hst : N < s+t) (htu : N < t+u)
    (he : r+t=c*s) (hf : s+u=d*t) :
    c=2 ∧ d=2 ∧ r+t=2*s ∧ s+u=2*t := by
  have a := turn N r s t c hr hs ht hrs hst he
  have b := turn N s t u d hs ht hu hst htu hf
  have ll : 2 ≤ c := by omega
  have rr : 2 ≤ d := by omega
  have left := Nat.mul_le_mul_right s ll
  have right := Nat.mul_le_mul_right t rr
  have hc : c=2 := by omega
  have hd : d=2 := by omega
  subst c
  subst d
  exact ⟨rfl,rfl,he,hf⟩
#print axioms det_one
#print axioms next_coeff
#print axioms turn
#print axioms four
end Relay

namespace Relay
-- At an indispensable occurrence with i≥N the two determinants cannot both equal one.
theorem need_big (N i w z h j c : Nat)
    (hi : N ≤ i) (hc : 0 < c) (hh : 0 < h) (hj : 0 < j)
    (he : i*c = w*j+z*h) (hx : w+z+c ≤ N*c) :
    2 ≤ h ∨ 2 ≤ j := by
  by_cases a : 2 ≤ h
  · exact Or.inl a
  by_cases b : 2 ≤ j
  · exact Or.inr b
  have h1 : h=1 := by omega
  have j1 : j=1 := by omega
  rw [h1,j1,Nat.mul_one,Nat.mul_one] at he
  have g := Nat.mul_le_mul_right c hi
  omega
#print axioms need_big
end Relay
