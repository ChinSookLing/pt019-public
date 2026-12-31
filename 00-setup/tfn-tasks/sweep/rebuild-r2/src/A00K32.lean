import Std

/- PT-019 KEY-32 | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K32
set_option autoImplicit false

-- Input may include normalization data. Gate is any proved direct branch.
def residue {X : Type} (size total : X → Nat) (cap : Nat → Nat)
    (gate : X → Prop) (x : X) : Prop :=
  8 ≤ size x ∧ total x ≤ cap (size x) ∧ ¬ gate x

theorem residual_iff {X : Type} (size total : X → Nat) (cap : Nat → Nat)
    (gate good : X → Prop)
    (small : ∀ x, size x < 8 → good x)
    (direct : ∀ x, gate x → good x)
    (down : ∀ x, cap (size x) < total x →
      ∃ y, size y < size x ∧ (good y → good x)) :
    (∀ x, good x) ↔ (∀ x, residue size total cap gate x → good x) := by
  classical
  constructor
  · exact fun h x _ => h x
  intro remaining
  have aux : ∀ k : Nat, ∀ x, size x < k → good x := by
    intro k
    induction k with
    | zero =>
      intro x hx
      omega
    | succ k ih =>
      intro x hx
      by_cases hs : size x < 8
      · exact small x hs
      by_cases hg : gate x
      · exact direct x hg
      by_cases ht : total x ≤ cap (size x)
      · exact remaining x ⟨by omega, ht, hg⟩
      obtain ⟨y, hy, h⟩ := down x (by omega)
      exact h (ih y (by omega))
  intro x
  exact aux (size x + 1) x (by omega)

set_option maxHeartbeats 1000000
def audit (ws : List Int) (a d : Int) : Bool :=
  let n : Int := Int.ofNat (ws.length+1)
  decide (0 < a ∧ a < d) &&
    ws.all (fun w =>
      let r := (a*w)%d
      decide (d ≤ n*r ∧ d ≤ n*(d-r)))

theorem d3_1 : audit [1,2,3,4,5,30,42,66,77,105,120,143,182,195,210] 1 16 = true := by decide
theorem d3_2 : audit [1,2,3,4,5,30,42,66,77,105,120,143,182,195,210] 1 9 = true := by decide
theorem d3_3 : audit [1,2,3,4,5,30,42,66,77,105,120,143,182,195,210] 11 160 = true := by decide
theorem d3_4 : audit [1,2,3,4,5,30,42,66,77,105,120,143,182,195,210] 2129 2288 = true := by decide
theorem d3_5 : audit [1,3,4,5,9] 1 6 = true := by decide
theorem d3_6 : audit [1,3,4,5,9] 5 6 = true := by decide
theorem d3_7 : audit [2,7,10,12,13,16] 99 112 = true := by decide
theorem d3_8 : audit [2,7,10,12,13,16] 71 91 = true := by decide
theorem d3_9 : audit [2,7,10,12,13,16] 19 28 = true := by decide
theorem d3_10 : audit [2,7,10,12,13,16] 71 112 = true := by decide
theorem d3_11 : audit [2,7,10,12,13,16] 29 84 = true := by decide
theorem d3_12 : audit [2,7,10,12,13,16] 9 28 = true := by decide
theorem d3_13 : audit [2,7,10,12,13,16] 3 14 = true := by decide
theorem d3_14 : audit [2,7,10,12,13,16] 4 35 = true := by decide
theorem d3_15 : audit [101,1701,15543,55555,250001] 433109 500002 = true := by decide
theorem d3_16 : audit [-6,12,12,-18,30] 11 90 = true := by decide

theorem controls :
    audit [1,3,4,5,9] 99 600 = false ∧
    audit [1,3,4,5,9] 101 600 = false ∧
    audit [1,2,3,4,5,6] 1 6 = false := by decide

#print axioms residual_iff
#print axioms d3_1
#print axioms d3_2
#print axioms d3_3
#print axioms d3_4
#print axioms d3_5
#print axioms d3_6
#print axioms d3_7
#print axioms d3_8
#print axioms d3_9
#print axioms d3_10
#print axioms d3_11
#print axioms d3_12
#print axioms d3_13
#print axioms d3_14
#print axioms d3_15
#print axioms d3_16
#print axioms controls
end A00K32
