/-
Std-only draft. Not compiled. The measure, return and global coverage arguments
are not formalized. All variables in the overlap lemmas are scaled integers.
-/
import Std
set_option maxRecDepth 4096
set_option maxHeartbeats 2000000
namespace PT019.R21

theorem bothShifts (o a b : Int)
    (forward : 0 < o + a - b) (backward : 0 < o - a + b) :
    b - a < o ∧ a - b < o := by omega

theorem pathDrift (x : Int) (ys : List Int) (f : Int → Int → Int)
    (hf : ∀ a b, b - a ≤ f a b) :
    ∀ z : Int, z - x ≤ ((x :: ys).zipWith f (ys ++ [z])).sum := by
  induction ys generalizing x with
  | nil =>
    intro z
    simpa [List.zipWith] using hf x z
  | cons y ys ih =>
    intro z
    have p := hf x y
    have q := ih y z
    simp only [List.cons_append, List.zipWith, List.sum_cons]
    omega

theorem compareSlacks (total e : Int)
    (lo : 2 * e < total) (hi : total ≤ e) (nn : 0 ≤ e) : False := by omega

def safe (n a d : Nat) (v : List Nat) : Bool :=
  decide (0 < a ∧ a < d) && v.all (fun x =>
    let r := x*a % d
    decide (d ≤ n * min r (d-r)))
theorem r20pair : safe 5 6 85 [5,17,20,24] = true := by decide
theorem sharp6 : safe 6 68575 359994 [1,59992,59996,59999,60000] = true := by decide
theorem lift7 : safe 7 18055801 123480000 [1,4157,4190,4195,4200,17640000] = true := by decide
theorem missed : safe 5 11 170 [8,23,34,98] = true := by decide
#print axioms pathDrift
#print axioms lift7
end PT019.R21

