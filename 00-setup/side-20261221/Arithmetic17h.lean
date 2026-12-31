/-
PT-019 M6 R17. Lean 4 / Std draft, uncompiled.
Scope: local arithmetic for choosing a branch, finite grid examples, and certificates.
Not a formalization of the 12 criterion, adaptive projection, or TF-N.
-/
import Std

set_option maxRecDepth 4096
set_option maxHeartbeats 1000000

namespace PT019.R17

theorem keepHalf (a b : Int) (h : 0 < a + b) : 0 < a ∨ 0 < b := by
  omega

theorem discardZero (z s : Int) (h : 0 < z + s) (hz : z ≤ 0) : 0 < s := by
  omega

theorem maskSafe (m c : Int) (hm : m = 0 ∨ m = 1) (hc : 0 ≤ c)
    (pos : 0 < m * (1 - c)) : m = 1 ∧ c = 0 := by
  rcases hm with h | h
  · simp [h] at pos
  · rw [h, Int.one_mul] at pos
    omega

theorem maskUpper (c : Int) (hc : 1 ≤ c) : 1 - c ≤ 0 := by
  omega

-- cost, cap and units are in the same cleared integer scale.
theorem unitBudget (cost cap units : Nat) (hc : cost < cap)
    (hu : cap ≤ units) : cost < units := by
  omega

def witness (N a D : Nat) (V : List Nat) : Bool :=
  decide (0 < a ∧ a < D) &&
  V.all (fun v =>
    let u := a * v % D
    decide (D ≤ N * min u (D - u)))

def v30 : List Nat := [3,5,10,20,26771144400,20078358300,16062686640,
  13385572200,11473347600,10039179150,8923714800,8031343320,7301221200,
  6692786100,6177956400,5736673800,5354228880,5019589575,4724319600,
  4461857400,4227022800,4015671660,3824449200,3650610600,3491888400,
  3346393050,90352612351,90352612352,2409402996000]

def v16 : List Nat := [17,76,42,25,8,144,280,416,552,688,824,960,1096,1232,1368]

theorem example30 :
    witness 30 4818805993801 72282089880000 v30 = true := by decide

theorem sixCells :
    (List.range 15).filter (fun k =>
      witness 30 (1801 + k * 4818805992000) 72282089880000 v30) =
      [1,2,4,7,8,14] := by decide

theorem example16 : witness 16 1 27 v16 = true := by decide

theorem eightBlocked :
    (List.range 8).filter (fun k => witness 16 (8 + 17*k) 136 v16) = [] := by decide

theorem equalityAllowed : witness 4 1 4 [1,2,3] = true := by decide

theorem voteMiss : witness 4 3 8 [1,7,4] = true := by decide

#print axioms keepHalf
#print axioms discardZero
#print axioms maskSafe
#print axioms maskUpper
#print axioms unitBudget
#print axioms example30
#print axioms sixCells
#print axioms example16
#print axioms eightBlocked
#print axioms equalityAllowed
#print axioms voteMiss
end PT019.R17
