/-
PT-019 R20. Std-only draft. Not compiled. Local claims and finite
regressions only; the lattice argument and spectrum theorem are not formalized.
-/
import Std
set_option maxRecDepth 4096
set_option maxHeartbeats 4000000
namespace PT019.R20

-- Left and right endpoints after clearing common denominators.
theorem overlap (l r a b : Int) (h : l ≤ r) (ha : a ≤ l) (hb : r ≤ b) :
    a ≤ l ∧ l ≤ b := by omega

-- Integral contraction and odd slack used by the emptiness checker.
theorem oddSlack (x c : Int) : 2*x ≤ 2*c+1 ↔ x ≤ c := by omega

-- The conflicting index on the even family would require C*b ≤ u.
theorem obstruct (C b u : Nat) (hb : 3 ≤ b) (hc : u < 3*C) : u < C*b := by
  have hx := Nat.mul_le_mul_left C hb
  rw [Nat.mul_comm C 3] at hx
  exact Nat.lt_of_lt_of_le hc hx

def V : List Nat :=
  [12782735067,52956711763,74098394437,96015415931,118158868381,129859329600]
def A : List Nat := [1,4,6,8,9,10]
def safe (n a d : Nat) (v : List Nat) : Bool :=
  decide (0 < a ∧ a < d) && v.all (fun x =>
    let r := x*a % d
    decide (d ≤ n * min r (d-r)))
def laps (a d : Nat) (v : List Nat) := v.map (fun x => x*a/d)
def ok7 (b : Nat) : Bool :=
  safe 7 b 7 A && (V.zip (laps b 7 A)).all (fun x =>
      (V.zip (laps b 7 A)).all (fun y =>
          decide (y.1*(7*x.2+1) ≤ x.1*(7*y.2+6))))

theorem unique7 : (List.range 7).filter ok7 = [4] := by decide
theorem first : safe 7 36 827112078667 V = true := by decide
theorem second : safe 7 15 518688761059 V = true := by decide
theorem leftChild : safe 7 4 7 A = true := by decide
theorem dyadicChild : safe 7 1183 2048 A = true := by decide
theorem sameCell :
    laps 4 7 A = laps 1183 2048 A ∧ laps 4 7 A = laps 36 827112078667 V := by decide
theorem tight : laps 5 14 A = laps 15 518688761059 V := by decide
theorem alternate : safe 5 2 15 [5,17,20,24] = true := by decide
#print axioms unique7
#print axioms obstruct
end PT019.R20

