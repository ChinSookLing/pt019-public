-- PT-019 TAIL. Core only. Local algebra with integer-scaled lengths.
namespace Tail

-- Closed endpoint test, on a common positive scale.
theorem turn (l r a D z : Int) (_d : 0 < D) (lr : l ≤ r)
    (zz : 2*z ≤ D) :
    (l - D + z ≤ a ∧ a ≤ r - z) ↔
    (∃ x : Int, l ≤ x ∧ x ≤ r ∧ z ≤ x - a ∧ x - a ≤ D - z) := by
  constructor
  · intro h
    exact ⟨max l (a+z), by omega, by omega, by omega, by omega⟩
  · rintro ⟨x, h⟩
    omega

-- For an ordered pair, h is unaffected by a common turn shift.
theorem record (p q a b : Int) :
    q - p = b - a ↔ ∃ d : Int, p = a+d ∧ q = b+d := by
  constructor
  · intro same
    exact ⟨p-a, by omega, by omega⟩
  · rintro ⟨d, h⟩
    omega

-- No positive gap is bridged by an open interval of the same length.
theorem openGap (l r a b : Int) (la : a < l) (rb : r < b) :
    r-l < b-a := by omega

-- For J with half-length A and K with half-length B, centre spacing h.
theorem overlap (A B h s : Int) (a : s ≤ 2*A) (b : s ≤ 2*B)
    (l : h ≤ A+B-s) (r : -h ≤ A+B-s) :
    s ≤ min A (h+B) - max (-A) (h-B) := by omega

-- A wrap between two successive residues in [4/15,11/15] is impossible.
theorem step (D x y e : Int) (d : 0 < D) (lo : 4*D ≤ 15*y)
    (hi : 15*x ≤ 11*D) (small : 3*e < D) : x+e-D < y := by omega

-- Bounds in the exceptional six-person argument, on a common scale D.
theorem seven (D e : Int) (room : 15*(7*e) ≤ 7*D) : 15*e ≤ D := by omega
theorem collide (D e a : Int) (small : 15*e ≤ D)
    (near : 10*a < 2*D+13*e) (far : 30*a > 8*D+9*e) : False := by omega
theorem fifth (r : Nat) (h : r < 5) :
    r ≤ 1 ∨ r = 4 ∨ 2*r = 4 ∨ 2*r = 6 := by omega

-- Local certificate including both thresholds, common whole-turn difference,
-- a repeated positive child speed and the strict radius condition on the suffix.
def accept (n v a d : Nat) : Bool :=
  decide (0 < d ∧ d ≤ n*((v*a)%d) ∧ n*((v*a)%d) ≤ (n-1)*d)
def check (C : List Nat) (w g y u e t f : Nat) (b : Int) : Bool :=
  let m := C.length + 2
  let row := fun (v z : Nat) (s : Int) =>
    accept (m+1) v t f && accept m z u e &&
      decide (Int.ofNat (z*u/e) = Int.ofNat (v*t/f) + s)
  decide (0 < y ∧ 0 < w ∧ 0 < g ∧ g < 2*w ∧
    (y ∈ C ∨ y+g ∈ C) ∧ C ≠ []) &&
    C.all (fun v => decide (0 < v ∧ v < w) && row v v 0) &&
    row w y b && row (w+g) (y+g) b

theorem t1 : check [1,2,3,4,5] 7 5 2 8 49 1 8 0 = true := by decide
theorem t2 : check [1,3,4,5,7] 11 1 3 22 49 41 88 (-4) = true := by decide
theorem t3 : check [1,3,4,5,7] 11 7 1 22 49 41 88 (-5) = true := by decide
theorem t4 : check [1,3,4] 5 4 3 1 5 1 6 0 = true := by decide
theorem t5 : check [1,4,5,6] 7 4 1 7 24 15 49 (-2) = true := by decide
theorem t6 : check [1,4,5,6,7] 11 2 6 5 14 3 8 (-2) = true := by decide
theorem t7 : check [2,6,7,8,10] 13 1 2 1 14 1 16 0 = true := by decide

set_option maxRecDepth 6000 in
set_option maxHeartbeats 1500000 in
theorem third212 :
    ((List.range 209 |>.map (· + 1)) ++ [211,840]).all (fun v =>
      let z := v - (v+1)/3
      accept 212 v 1 212 && accept 211 z 70 9917 &&
      decide (z*70/9917 = v/212)) = true := by decide

#print axioms turn
#print axioms record
#print axioms openGap
#print axioms overlap
#print axioms step
#print axioms seven
#print axioms collide
#print axioms fifth
#print axioms t1
#print axioms t2
#print axioms t3
#print axioms t4
#print axioms t5
#print axioms t6
#print axioms t7
#print axioms third212
end Tail
