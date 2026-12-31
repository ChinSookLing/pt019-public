import Std

/- PT-019 AB329–335. Lean 4.16.0 source draft. Not compiled.
   Arithmetic subclaims only. This does not formalize the real-line cover,
   minimality, Hall's theorem, or the general conjecture. -/
namespace PT019.AB329

theorem oneShort (low high missing n : Nat) (old : low + high + 1 = n)
    (reference : low + missing = n) : missing = high + 1 := by omega

-- P = N*k, Q = q. If 2*k >= q and N >= 14 then P >= 7*Q.
theorem seven (N k Q : Nat) (n : 14 ≤ N) (twice : Q ≤ 2*k) :
    7*Q ≤ N*k := by
  have h := Nat.mul_le_mul_right k n
  omega

-- The combined upper bound P*(2*g-s) < q*(2*g+s) fails
-- when P >= 7*q and 2*s <= 3*g.
theorem noSmallSingle (P q g s : Nat) (big : 7*q ≤ P)
    (short : 2*s ≤ 3*g) (fit : P*(2*g-s) < q*(2*g+s)) : False := by
  have a : 2*g+s ≤ 7*(2*g-s) := by omega
  have b := Nat.mul_le_mul_left q a
  have c := Nat.mul_le_mul_right (2*g-s) big
  rw [← Nat.mul_assoc q 7, Nat.mul_comm q 7] at b
  exact Nat.not_lt_of_ge (Nat.le_trans b c) fit

-- m distinct reference labels, m-1 high rows, e contacts,
-- l labels of degree one. A connected incidence graph with at most
-- one degree-one label must have a surplus edge.
theorem excess (m h e l : Nat) (gap : m = h + 1)
    (bound : 2*m ≤ e+l) (few : l ≤ 1) : 2*h+1 ≤ e := by omega

-- The V8 witnesses use the original strict threshold at N=8.
def V : List Nat := [2,6,7,9,12,16,20]
def R : List Nat := [1,2,3,4,5,6,7,8]
def active (v a b : Nat) : Bool :=
  let x := (v*a)%b
  decide (8*(min x (b-x)) < b)
def hits (L : List Nat) (a b : Nat) : List Nat :=
  L.filter (fun v => active v a b)
def witness (a b v q : Nat) : Bool :=
  hits V a b == [v] && hits R a b == [q]
set_option maxRecDepth 8192 in
set_option maxHeartbeats 2000000 in
theorem forced :
    (witness 9 40 9 4 && witness 17 160 9 1 &&
     witness 1 12 12 1 && witness 23 56 12 5 &&
     witness 25 128 20 5 && witness 17 56 20 3 &&
     witness 49 160 16 3 && witness 1 8 16 8) = true := by decide

-- Fractions 33/160 and 5/24 are 99/480 and 100/480.
def safeBand (v : Nat) : Bool :=
  let k := (99*v)/480
  decide (480*k + 60 ≤ 99*v ∧ 100*v ≤ 480*k + 420)

theorem gap : V.all safeBand = true := by decide

theorem onlyFive :
    hits R 99 480 = [5] ∧ hits R 100 480 = [5] := by decide

end PT019.AB329
