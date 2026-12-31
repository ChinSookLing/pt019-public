/- PT-019 | PAIR. Lean 4.16.0 core.
   d = full circle, w = threshold, coordinates scaled to integers.
   For |z| <= d this is the closed, folded safety condition. -/
namespace PT019.Pair
set_option maxHeartbeats 1000000

def safe (d w z : Int) : Prop :=
  (w ≤ z ∧ z ≤ d-w) ∨ (w ≤ -z ∧ -z ≤ d-w)

-- Magnitudes a,b in [0,d/2], sorted. Changing signs interchanges
-- the two tests or reverses the phase, neither affects the conjunction.
theorem gapIff {d w a b : Int} (ha : 0 ≤ a) (hab : a ≤ b) (hb : 2*b ≤ d)
    (hw : 0 < w) :
    (safe d w (a+b) ∧ safe d w (a-b)) ↔ w ≤ b-a := by
  unfold safe
  omega

-- Both signs are protected on a deleted row, at the sharp lower bound.
theorem equalityBarrier {d w a b : Int} (ha : 0 ≤ a) (hab : a ≤ b)
    (hb : 2*b ≤ d) (small : a < w) (far : 2*w ≤ b) :
    safe d (w+1) (a+b) ∧ safe d (w+1) (a-b) := by
  apply (gapIff ha hab hb (by omega : 0 < w+1)).mpr
  omega

-- Uniform bound over the whole rectangle of two subproblem intervals.
theorem boxGap {d w a b A B : Int} (ha : 0 ≤ a) (hb : 2*b ≤ d)
    (hw : 0 < w) (s : a ≤ A) (l : B ≤ b) (h : w ≤ B-A) :
    safe d w (a+b) ∧ safe d w (a-b) := by
  exact (gapIff ha (by omega) hb hw).mpr (by omega)

-- a,b are signed, centered at one half. r is the combined phase radius.
def meets (w r z : Int) : Prop := -(w+r) < z ∧ z < w+r
theorem reuse {w r a b : Int} :
    (meets w r (a+b) ∧ meets w r (a-b)) ↔
      (if 0 ≤ a then a else -a) + (if 0 ≤ b then b else -b) < w+r := by
  unfold meets
  split <;> split <;> omega

-- r is the sum of the two semilengths after multiplying by the speed.
theorem sameRow {w r a b : Int} (hr : 0 ≤ r) :
    (meets w 0 (a+b-r) ∧ meets w 0 (a+b+r) ∧
     meets w 0 (a-b-r) ∧ meets w 0 (a-b+r)) ↔
      (if 0 ≤ a then a else -a) + (if 0 ≤ b then b else -b) + r < w := by
  unfold meets
  split <;> split <;> omega
#print axioms gapIff
#print axioms equalityBarrier
#print axioms boxGap
#print axioms reuse
#print axioms sameRow
end PT019.Pair
