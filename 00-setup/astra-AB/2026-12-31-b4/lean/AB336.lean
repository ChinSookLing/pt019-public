import Std

/- PT-019 AB336–342, Lean 4.16.0 arithmetic draft, not compiled.
   This does not formalize the analytic argument or the main theorem. -/
namespace PT019.AB336

theorem shortage (n h common missing : Nat)
    (size : common + h < n) (partition : common + missing = n) :
    h < missing := by omega

-- Compare k*(N-q) >= k*(r-q) + (N-r) with r <= k*(r-q).
theorem exclusive (n q r k : Nat) (le : r ≤ n) (qr : q < r)
    (kpos : 1 ≤ k) (share : r ≤ k*(r-q)) (near : k*(n-q) < n) : False := by
  have split : n-q = (r-q)+(n-r) := by omega
  have more := Nat.mul_le_mul_right (n-r) kpos
  rw [split, Nat.mul_add] at near
  omega

-- The scaled load inequality is 3*A < 48*B, with A = N*phi, B=q*h.
theorem finalBound (A B : Nat) (h : 3*A < 48*B) : A < 16*B := by omega

theorem million (h : Nat) (bound : 192000000 < 17017*h) :
    11283 ≤ h := by omega

theorem millionRound :
    17017*11282 ≤ 192000000 ∧ 192000000 < 17017*11283 := by decide

theorem v8Shortage : (1:Nat)+3+3+0 < 12 := by decide

def table : List Nat := [2,6,7,9,12,16,20]
-- One common denominator 960 for both closed intervals and the isolated point.
def band (a b v : Nat) : Bool :=
  let k := (a*v)/960
  decide (960*k + 120 ≤ a*v ∧ b*v ≤ 960*k + 840)
theorem v8First : table.all (band 198 200) = true := by decide
theorem v8Second : table.all (band 375 378) = true := by decide
theorem v8Point : table.all (band 390 390) = true := by decide
theorem v8Sides :
    (12:Nat)*390+120=5*960 ∧ (20:Nat)*390=8*960+120 := by decide

end PT019.AB336
