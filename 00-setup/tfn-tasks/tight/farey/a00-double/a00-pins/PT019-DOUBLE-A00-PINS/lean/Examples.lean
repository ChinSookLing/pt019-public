/- Closed tests, using natural numerators with one common denominator. -/
namespace PT019.Examples
def fold (D x : Nat) : Nat := min (x%D) (D - x%D)
def sees (n D t v : Nat) : Bool := decide (D ≤ n * fold D (t*v))
def hits (n D t : Nat) (vs : List Nat) := vs.filter (fun v => !(sees n D t v))
def adaptive (n D x y i j : Nat) (vs : List Nat) : Bool :=
  (hits (n-1) D x vs == [i]) && (hits (n-1) D y vs == [j]) &&
  decide (n*fold D (x*i) + D ≤ n*fold D (y*i)) &&
  decide (n*fold D (y*j) + D ≤ n*fold D (x*j)) &&
  (hits n D (x+y) vs == [])
theorem ap5 : adaptive 5 15 13 5 1 3 [1,2,3,4] = true := by decide
theorem ap6 : adaptive 6 30 27 8 1 4 [1,2,3,4,5] = true := by decide
theorem odd :
    hits 5 9 1 [1,2,3,4,5] = [1] ∧ hits 5 25 9 [1,2,3,4,5] = [3] ∧
    2*9 ≤ 6*fold 9 (3*1) ∧ 2*25 ≤ 6*fold 25 (1*9) ∧
    sees 6 225 (25+81) 4 = false ∧ sees 6 225 (225+25-81) 4 = false := by decide

def C : List Nat := [1,104,208,312,416,520]
theorem boundary :
    hits 7 56 9 C = [] ∧
    hits 8 56 9 (2489::C) = [2489] ∧
    8 * 2489 * 9 = 3200 * 56 + 8 ∧
    hits 8 19912 3199 (2489::C) = [312] ∧
    hits 8 19912 3201 (2489::C) = [416] ∧
    hits 8 (56*104) (9*104+3*56) (2489::C) = [] := by decide

theorem above :
    hits 7 364 69 C = [] ∧ hits 8 364 69 (2490::C) = [2490] ∧
    3775*364 < 8*2490*69 ∧ 8*2490*69 < 3777*364 ∧
    hits 8 19920 3775 (2490::C) = [] ∧
    hits 8 19920 3777 (2490::C) = [416] := by decide
theorem alternate :
    hits 7 48 7 C = [] ∧ hits 8 48 7 (2489::C) = [2489] ∧
    2903 * 48 < 8*2489*7 ∧ 8*2489*7 < 2905 * 48 ∧
    hits 8 19912 2903 (2489::C) = [] ∧
    hits 8 19912 2905 (2489::C) = [] := by decide
#print axioms alternate
#print axioms ap5
#print axioms ap6
#print axioms odd
#print axioms boundary
#print axioms above
end PT019.Examples
