import Std

namespace WindowReview
-- Scaled positions X, X+(n-2)*u, X+(n-2)*u+n*u at the left
-- and right of the first window and the right of the next one.
-- c is the chosen forbidden centre. No assumed solution on other rows.
theorem release (n m u X c : Nat) (hn : 6 ≤ n)
    (hu : m < (n-1)*u)
    (hL : c < X + m) (hR : X + (n-2)*u < c + m) :
    c + m ≤ X + (n-2)*u + n*u ∧
    X + (n-2)*u + n*u + m ≤ c + n*m := by
  have h1 : (n-1)*u + u = n*u := by
    rw [← Nat.succ_mul, Nat.succ_eq_add_one, Nat.sub_add_cancel (by omega)]
  have h2 : (n-2)*u + u = (n-1)*u := by
    rw [← Nat.succ_mul, show (n-2).succ = n-1 by omega]
  have h3 : 6*u ≤ n*u := Nat.mul_le_mul_right _ hn
  have h4 : 6*m ≤ n*m := Nat.mul_le_mul_right _ hn
  omega

-- The same row cannot meet two different open holes in one closed window.
theorem one_hole (n m u x y c e : Nat)
    (size : u ≤ m) (hn : 2 ≤ n)
    (span : y ≤ x + (n-2)*u)
    (centres : c + n*m ≤ e)
    (first : x < c + m) (second : e < y + m) : False := by
  have h1 := Nat.mul_le_mul_left (n-2) size
  have h2 : (n-2)*m + 2*m = n*m := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hn]
  omega

def d3 (n a d : Nat) (vs : List Nat) : Bool :=
  decide (0 < a ∧ a < d) && vs.all fun v =>
    let r := a*v % d
    decide (d ≤ n * min r (d-r))

theorem samples :
    d3 6 5845 21408 [288,298,1224,1435,3568] = true ∧
    d3 6 2857 10458 [288,397,1015,1743,3370] = true ∧
    d3 6 6373 23322 [299,408,1092,1710,3887] = true := by decide

-- For the third table, the two specified complete windows (and their gap)
-- are strictly blocked. Numerators/denominators need not be reduced.
def jam6 (v k a d : Nat) : Prop :=
  6*k*d < 6*v*a + d ∧ 6*v*a < 6*k*d + d

theorem third_first_two (a d : Nat) (hd : 0 < d)
    (lo : 6361*d ≤ 23322*a) (hi : 23322*a ≤ 6371*d) :
    jam6 1092 298 a d ∨ jam6 1710 467 a d := by
  unfold jam6
  omega

#print axioms release
#print axioms one_hole
#print axioms samples
#print axioms third_first_two
end WindowReview
