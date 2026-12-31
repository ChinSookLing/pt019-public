/-
R22. Local arithmetic only. Std draft, not compiled.
This file does not claim the selection algorithm or global coverage.
-/
import Std
set_option maxRecDepth 8000
set_option maxHeartbeats 1000000
namespace PT019.R22

-- For all velocities between the endpoints, with a common scaled phase.
theorem hullSafe (a w b q phase L U : Nat) (aw : a ≤ w) (wb : w ≤ b)
    (lo : L ≤ phase + a * q) (hi : phase + b * q ≤ U) :
    L ≤ phase + w * q ∧ phase + w * q ≤ U := by
  have p := Nat.mul_le_mul_right q aw
  have r := Nat.mul_le_mul_right q wb
  omega

-- The positive deficit is additive, even if a child has negative deficit.
theorem split (u v i j : Int) (h : i + j < u + v) (bad : u ≤ i) : j < v := by
  omega

-- A new failed row excludes the previous least feasible integer.
theorem step (P Q : Nat → Prop) (j k : Nat)
    (first : ∀ a, P a → j ≤ a) (no : ¬ Q j) (hp : P k) (hq : Q k) : j < k := by
  have h := first k hp
  have hn : j ≠ k := by
    intro e
    subst k
    exact no hq
  omega

-- 2h ≤ N-1 and the sum of widths times T is ≤ 1/(2N).
-- Integer form of (4h+1)(4N+1) ≤ (2N−1)(4N+1) < 8N²−2N.
theorem margin (n h : Nat) (H : 2*h + 1 ≤ n) :
    (4*h+1)*(4*n+1) + 2*n < 8*(n*n) := by
  have p := Nat.mul_le_mul_right (4*n+1) (show 4*h+1+1 ≤ 2*n by omega)
  rw [Nat.add_mul (4*h+1) 1, Nat.one_mul] at p
  rw [Nat.mul_add  (2*n) (4*n) 1, Nat.mul_one] at p
  have e : 2*n*(4*n) = 8*(n*n) := by
    calc
      _ = 2*4*(n*n) := by ac_rfl
      _ = _ := rfl
  rw [e] at p
  omega

def accept (n a d : Nat) (V : List Nat) : Bool :=
  decide (n = V.length + 1 ∧ 0 < a ∧ a < d) && V.all (fun w =>
    let r := w*a % d
    decide (d ≤ n * min r (d-r)))

theorem five : accept 5 11 170 [8,23,34,98] = true := by decide
theorem six : accept 6 31 636 [6,24,28,106,193] = true := by decide
theorem seven : accept 7 8 133 [4,19,44,53,71,106] = true := by decide
theorem eight : accept 8 11 280 [7,36,61,89,105,143,165] = true := by decide
theorem rescue : accept 7 222568459 445136874
    [1,777889,4963406,56640633,57858815,63590982] = true := by decide

#print axioms hullSafe
#print axioms margin
#print axioms rescue
end PT019.R22

