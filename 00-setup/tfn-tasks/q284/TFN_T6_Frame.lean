/-
PT019-Q284 | T6 integration frame | A03 Hesper | 2026-12-23 (+08) | TEST (compiles; no claim about F-v0.1)
Imports the frozen v1.0-r1 files unchanged. States the interface each line (T1..T5) must deliver
for a concrete pair (P, Q, f, k), and proves: interfaces => TFN_Final_named.
Failure exits of P (MISS, divide by zero, pc out of range) all give run = none, so
  T2 (termination within budget) together with T5 (coverage: no MISS) = `HaltsWithin`,
  T4 (soundness)                                                        = `SoundOutput`,
  T1 (budget computability)                                             = `Coefficients Q f k` (frozen),
  T3 (Matches with a formula F) is NOT needed for the closing sentence; it only names the output.
-/
import TFN_Final

namespace PT019Spec
namespace T6
open PT019Spec.A00V02

/-- T2 ∧ T5: on every input, P stops with some output inside the budget poly f k. -/
def HaltsWithin (P : Prog) (f k : Nat → Nat) : Prop :=
  ∀ I : Input, ∃ out : Int × Int, run P (init I) (poly f k I.N (bitLen I)) = some out

/-- T4: every output P ever gives (any fuel) is a pair of naturals passing Accept. -/
def SoundOutput (P : Prog) : Prop :=
  ∀ (I : Input) (fuel : Nat) (out : Int × Int), run P (init I) fuel = some out →
    ∃ a D : Nat, out = ((a : Int), (D : Int)) ∧ Accept I a D

/-- T4 in the weaker form actually needed: only at the budget. -/
def SoundAtBudget (P : Prog) (f k : Nat → Nat) : Prop :=
  ∀ (I : Input) (out : Int × Int), run P (init I) (poly f k I.N (bitLen I)) = some out →
    ∃ a D : Nat, out = ((a : Int), (D : Int)) ∧ Accept I a D

theorem soundAtBudget_of_sound (P : Prog) (f k : Nat → Nat) (h : SoundOutput P) :
    SoundAtBudget P f k := fun I out hr => h I _ out hr

/-- Lines A+B (T1, T2∧T5, T4) give the frozen NamedCost. -/
theorem namedCost_of_lines (P Q : Prog) (f k : Nat → Nat)
    (hT1 : Coefficients Q f k) (hT25 : HaltsWithin P f k) (hT4 : SoundAtBudget P f k) :
    NamedCost P Q f k := by
  refine ⟨hT1, ?_⟩
  intro I
  obtain ⟨out, hr⟩ := hT25 I
  obtain ⟨a, D, rfl, hA⟩ := hT4 I out hr
  exact ⟨a, D, hr, hA⟩

/-- T6: the closing sentence from the four interfaces. -/
theorem final_named_of_lines (P Q : Prog) (f k : Nat → Nat)
    (hT1 : Coefficients Q f k) (hT25 : HaltsWithin P f k) (hT4 : SoundAtBudget P f k) :
    TFN_Final_named :=
  ⟨P, Q, f, k, namedCost_of_lines P Q f k hT1 hT25 hT4⟩

/-- Converse sanity: NamedCost already contains HaltsWithin and SoundAtBudget, so the split is lossless. -/
theorem lines_of_namedCost (P Q : Prog) (f k : Nat → Nat) (h : NamedCost P Q f k) :
    Coefficients Q f k ∧ HaltsWithin P f k ∧ SoundAtBudget P f k := by
  refine ⟨h.1, fun I => ?_, fun I out hr => ?_⟩
  · obtain ⟨a, D, hr, _⟩ := h.2 I; exact ⟨_, hr⟩
  · obtain ⟨a, D, hr', hA⟩ := h.2 I
    exact ⟨a, D, Option.some.inj (hr.symm.trans hr'), hA⟩

/-- T3 (optional naming): with Matches, the closing certificate is about formula F. -/
theorem formula_correct (P Q : Prog) (f k : Nat → Nat) (F : Input → Nat × Nat)
    (hT1 : Coefficients Q f k) (hT25 : HaltsWithin P f k) (hT4 : SoundAtBudget P f k)
    (hT3 : Matches P f k F) (I : Input) : Accept I (F I).1 (F I).2 :=
  named_correct P Q f k F (namedCost_of_lines P Q f k hT1 hT25 hT4) hT3 I

#print axioms final_named_of_lines
#print axioms lines_of_namedCost
#print axioms formula_correct

end T6
end PT019Spec
