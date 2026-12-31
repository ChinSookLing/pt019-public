import Std

/- PT-019 KEY-30 | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K30
set_option autoImplicit false

-- A component picks one certificate, and its rows all use that certificate.
theorem combine {U G I : Type} (safe : U → Prop) (group : U → G)
    (test : U → G → I → Prop)
    (e : ∃ u, safe u)
    (cover : ∀ u, safe u → ∀ i, test u (group u) i) :
    ∃ u g, safe u ∧ ∀ i, test u g i := by
  obtain ⟨u, h⟩ := e
  exact ⟨u, group u, h, cover u h⟩

-- Two explicit merges on the SAME child. R = -1, T = x/y - 1 before reduction.
def mergeCheck (u d x y c : Int) (useA : Bool) : Bool :=
  let P : Int := if useA then 20 else 9
  let rows : List (Int × Int) :=
    if useA then [(2,0),(7,0),(10,-1),(12,0),(13,-1),(16,-1)]
    else [(2,-1),(7,-1),(10,0),(12,0),(13,-1),(16,-1)]
  decide (0 < u ∧ u < d ∧ 0 < x ∧ x < y) &&
    rows.all (fun p =>
      let w := p.1
      let s := p.2
      let a := (-w-P*s)*u
      let q := a/d
      let b := a-q*d
      let r := w*(x-y)-(q+c*s)*y
      decide (d ≤ 6*b ∧ 6*b ≤ 5*d ∧ y ≤ 7*r ∧ 7*r ≤ 6*y))

set_option maxRecDepth 4096
set_option maxHeartbeats 1500000
theorem mergeCheck1 : mergeCheck 7 60 99 112 1 false = true := by decide

theorem mergeCheck2 : mergeCheck 13 72 71 91 4 true = true := by decide

theorem mergeCheck3 : mergeCheck 19 60 19 28 7 true = true := by decide

theorem mergeCheck4 : mergeCheck 25 72 71 112 7 true = true := by decide

theorem mergeCheck5 : mergeCheck 37 60 29 84 13 true = true := by decide

theorem mergeCheck6 : mergeCheck 49 72 9 28 13 true = true := by decide

theorem mergeCheck7 : mergeCheck 49 60 3 14 16 true = true := by decide

theorem mergeCheck8 : mergeCheck 37 42 4 35 8 false = true := by decide

def child : List Nat := [2,4,7,10,12]
def starts : List (Nat × Nat) :=
  [(7,60),(13,72),(19,60),(25,72),(37,60),(49,72),(49,60),(37,42)]

-- Check inclusion of every acceptable row start, using cross products.
def listed (v z : Nat) : Bool :=
  let a := 6*z+1
  let d := 6*v
  let safe := child.all (fun w => decide (d ≤ 6*min (a*w%d) (d-a*w%d)))
  (!safe) || starts.any (fun p => decide (a*p.2 = d*p.1))

theorem complete_starts :
    child.all (fun v => (List.range v).all (listed v)) = true := by decide

#print axioms combine
#print axioms mergeCheck1
#print axioms mergeCheck2
#print axioms mergeCheck3
#print axioms mergeCheck4
#print axioms mergeCheck5
#print axioms mergeCheck6
#print axioms mergeCheck7
#print axioms mergeCheck8
#print axioms complete_starts
end A00K30
