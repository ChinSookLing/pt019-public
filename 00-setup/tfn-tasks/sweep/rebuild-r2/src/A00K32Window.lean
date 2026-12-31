import Std

/- PT-019 KEY-32Window | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K32Window
set_option autoImplicit false

-- Integer normal forms for the unit-grid test.
theorem central (N q r : Int) (hn : 0 ≤ N) (hq : q ≤ 2*N)
    (hr : 2 ≤ r) (hs : 2 ≤ q-r) :
    q ≤ N*r ∧ q ≤ N*(q-r) := by
  have a := Int.mul_le_mul_of_nonneg_left hr hn
  have b := Int.mul_le_mul_of_nonneg_left hs hn
  omega

theorem window_iff (N q r : Int) (hn : 0 ≤ N)
    (h : N < q ∧ q ≤ 2*N) (hr : 0 ≤ r ∧ r < q) :
    (q ≤ N*r ∧ q ≤ N*(q-r)) ↔ (2 ≤ r ∧ 2 ≤ q-r) := by
  constructor
  · rintro ⟨lo, hi⟩
    constructor
    · by_cases e : r ≤ 1
      · have t := Int.mul_le_mul_of_nonneg_left e hn
        rw [Int.mul_one] at t
        omega
      · omega
    · by_cases e : q-r ≤ 1
      · have t := Int.mul_le_mul_of_nonneg_left e hn
        rw [Int.mul_one] at t
        omega
      · omega
  · exact fun h' => central N q r hn h.2 h'.1 h'.2

theorem multiple_min (g z y : Int) (hg : 2 ≤ g)
    (hy : 0 < y) (he : y = g*z) : 2 ≤ y := by
  have p : 0 ≤ g := by omega
  by_cases hp : 1 ≤ z
  · have t := Int.mul_le_mul_of_nonneg_left hp p
    rw [Int.mul_one] at t
    omega
  · have t := Int.mul_le_mul_of_nonneg_left (show z ≤ 0 by omega) p
    rw [Int.mul_zero] at t
    omega

-- a*b=1+q*k certifies a unit. w=g*h and q=g*t certify a common divisor.
-- A nonmultiple of q is not allowed to have remainder 0.
theorem proper_divisor (N q a b k w g h t j r : Int)
    (hn : 0 ≤ N) (hq : N < q ∧ q ≤ 2*N)
    (inv : a*b = 1+q*k) (nonzero : ∀ z : Int, w ≠ q*z)
    (hg : 2 ≤ g) (hw : w = g*h) (ht : q = g*t)
    (rem : a*w = q*j+r) (hr : 0 ≤ r ∧ r < q) :
    q ≤ N*r ∧ q ≤ N*(q-r) := by
  -- R2. Multiplication is handled by explicit identities. Only this
  -- three-variable additive rearrangement is delegated to omega.
  have isolate (X Y Z : Int) (he : X + Y = Z) : X = Z - Y := by
    omega
  have pos : 0 < r := by
    by_cases ez : r = 0
    · rw [ez, Int.add_zero] at rem
      have bridge : w + q*(k*w) = q*(b*j) := by
        calc
          w + q*(k*w) = (1+q*k)*w := by
            rw [Int.add_mul 1 (q*k) w, Int.one_mul w, Int.mul_assoc q k w]
          _ = (a*b)*w := by rw [inv]
          _ = b*(a*w) := by rw [Int.mul_comm a b, Int.mul_assoc b a w]
          _ = b*(q*j) := by rw [rem]
          _ = q*(b*j) := Int.mul_left_comm b q j
      have divw : w = q*(b*j-k*w) := by
        rw [Int.mul_sub q (b*j) (k*w)]
        exact isolate _ _ _ bridge
      exact False.elim (nonzero (b*j-k*w) divw)
    · omega
  have eq : r = g*(a*h-t*j) := by
    rw [hw, ht] at rem
    have hr' : r + g*(t*j) = g*(a*h) := by
      calc
        r + g*(t*j) = (g*t)*j+r := by
          rw [Int.mul_assoc g t j, Int.add_comm r (g*(t*j))]
        _ = a*(g*h) := rem.symm
        _ = g*(a*h) := Int.mul_left_comm a g h
    rw [Int.mul_sub g (a*h) (t*j)]
    exact isolate _ _ _ hr'
  have eq' : q-r = g*(t-(a*h-t*j)) := by
    rw [ht, eq, Int.mul_sub g t]
  exact central N q r hn hq.2
    (multiple_min g _ _ hg pos eq)
    (multiple_min g _ _ hg (by omega) eq')

-- With t=(N*a*B+L)/(N*q*B) and a*w=q*j+r the shifted numerator
-- decomposes into a winding term and a controlled remainder.
theorem shift_identity (N q B L a w j r : Int) (hr : a*w = q*j+r) :
    (N*a*B+L)*w = (N*q*B)*j + (N*B*r+L*w) := by
  have e : (N*B)*(a*w) = (N*B)*(q*j+r) := by rw [hr]
  simp only [Int.mul_add, Int.add_mul, Int.mul_assoc, Int.mul_left_comm,
    Int.mul_comm] at e ⊢
  omega

theorem shift_iff (N q B L w r : Int) :
    (q*B ≤ N*B*r+L*w ∧ N*B*r+L*w ≤ N*q*B-q*B) ↔
    ((q-N*r)*B ≤ L*w ∧ L*w ≤ (N*(q-r)-q)*B) := by
  simp only [Int.mul_sub, Int.sub_mul, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

def neon : List Nat := [11,26,60,126,160,253,307]
theorem neon_read :
    neon.all (fun w => decide
      (112 ≤ 8 * min ((25*w)%112) (112-(25*w)%112))) = true := by decide


-- If the perturbation is supplied by a small row b, the speed M
-- is a multiple of its entire unreduced denominator N*q*b.
theorem small_anchor (M N q a b L z : Int)
    (hm : M = N*q*b*z) :
    M*(N*a*b+L) = (N*q*b)*(z*(N*a*b+L)) := by
  rw [hm, Int.mul_assoc (N*q*b)]

-- If the perturbation is 1/(N*M), the speed N*M is integral at output.
theorem large_anchor (N M a q z : Int) (hm : M = q*z) :
    (N*M)*(a*(N*M)+q) = (q*(N*M))*(a*N*z+1) := by
  rw [hm]
  simp only [Int.mul_add, Int.add_mul, Int.mul_one, Int.one_mul,
    Int.mul_assoc, Int.mul_left_comm, Int.mul_comm] <;> omega

#print axioms central
#print axioms window_iff
#print axioms multiple_min
#print axioms proper_divisor
#print axioms shift_identity
#print axioms shift_iff
#print axioms neon_read
#print axioms small_anchor
#print axioms large_anchor
end A00K32Window
