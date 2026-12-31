import Std

namespace A00K33

/-- A folded residue in window k. Multiplication by a unit is handled on paper. -/
theorem window (N D k r : Nat)
    (lo : N*k < D) (hi : D ≤ N*(k+1)) :
    N*r < D ↔ r ≤ k := by
  constructor
  · intro hr
    apply Nat.le_of_not_gt
    intro h
    have e := Nat.mul_le_mul_left N (show k+1 ≤ r by omega)
    omega
  · intro hr
    exact Nat.lt_of_le_of_lt (Nat.mul_le_mul_left N hr) lo

/-- Edge counts on one cycle. x occupied vertices, h=00, b=11, s=01, t=10. -/
theorem cycle (l x h b s t : Nat)
    (edges : l = h + b + s + t) (outgoing : x = b + t)
    (incoming : x = b + s) :
    h + 2*x = l + b ∧ (h = 0 → (l+1)/2 ≤ x) := by omega

/-- KEY-24. Pair (1,N) forces the first inequality, pair (N-2,N-1)
    forces the second. These are the eliminated bounds after expansion. -/
theorem four_obstruction (N c : Int) (hN : 5 ≤ N)
    (lo : 1 ≤ (N-2) * (N*c))
    (hi : (N-3) * (N*c) ≤ (N-3) * (N-1)) : False := by
  by_cases u : c ≤ 0
  · have a : N*c ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) u
    have b : (N-2)*(N*c) ≤ 0 :=
      Int.mul_nonpos_of_nonneg_of_nonpos (by omega) a
    omega
  · have a : N * 1 ≤ N * c := Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
    simp only [Int.mul_one] at a
    have b : (N-3)*(N-1) < (N-3)*(N*c) :=
      Int.mul_lt_mul_of_pos_left (by omega) (by omega)
    omega

/-- N=8. Check actual fixed-turn inequalities for a rational T = a/D. -/
def ws : List Int := [1,3,4,5,6,7,8]
def r (w : Int) := if w ≤ 6 then (1:Int) else 2
def fits (w c a D : Int) : Prop :=
  D ≤ 8*(w*a + r w*(c*D)) ∧ 8*(w*a + r w*(c*D)) ≤ 7*D
def trial (excluded c a D : Int) : Bool :=
  decide (0 < D) && ws.all (fun w => w == excluded ||
    (decide (D ≤ 8*(w*a+r w*(c*D))) && decide (8*(w*a+r w*(c*D)) ≤ 7*D)))

theorem four_eight (c a D : Int) (hd : 0 < D)
    (h1 : fits 1 c a D) (h6 : fits 6 c a D)
    (h7 : fits 7 c a D) (h8 : fits 8 c a D) : False := by
  simp [fits, r, Int.mul_assoc] at h1 h6 h7 h8
  by_cases u : c ≤ 0
  · have g : c*D ≤ 0 := Int.mul_nonpos_of_nonpos_of_nonneg u (by omega)
    omega
  · have g : 1*D ≤ c*D := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
    simp only [Int.one_mul] at g
    omega

theorem deletions : trial 1 0 1 16 = true ∧ trial 8 0 1 8 = true ∧
    trial 6 1 (-9) 56 = true ∧ trial 7 1 (-9) 64 = true := by decide

def d3 (N a D : Nat) (v : List Nat) : Bool :=
  decide (0 < a ∧ a < D) && v.all fun w =>
    let f := (a*w)%D
    decide (D ≤ N * min f (D-f))
theorem eight_full : d3 8 8 15 [1,3,4,5,6,7,8] = true := by decide
theorem kimi : d3 8 9 64 [1,11,13,45,48,56,72] = true := by decide

#print axioms window
#print axioms cycle
#print axioms four_obstruction
#print axioms four_eight
#print axioms deletions
#print axioms eight_full
#print axioms kimi
end A00K33
