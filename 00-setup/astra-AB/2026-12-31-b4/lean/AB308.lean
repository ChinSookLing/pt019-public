import Std

/- PT-019 AB308-314. Uncompiled Lean 4.16.0 source draft.
   The integer scores P,Q have a common positive denominator cleared.
   Only the strict-order obstruction and some arithmetic checks are stated.
   Extraction from real times and the path count are not formalized here. -/
namespace PT019.AB308

def Pass (P Q : Nat → Int) (u v : Nat) : Prop :=
  Q v < P u

inductive Chain (P Q : Nat → Int) : Nat → Nat → Prop where
  | one {u v : Nat} (h : Pass P Q u v) : Chain P Q u v
  | more {u v w : Nat} (c : Chain P Q u v) (h : Pass P Q v w) : Chain P Q u w

theorem drops {P Q : Nat → Int} (gap : ∀ v, P v ≤ Q v)
    {u v : Nat} (c : Chain P Q u v) : P v < P u := by
  induction c with
  | @one a b h =>
    have hb := gap b
    unfold Pass at h
    omega
  | @more a b z _ h ih =>
    have hz := gap z
    unfold Pass at h
    omega

theorem noCycle {P Q : Nat → Int} (gap : ∀ v, P v ≤ Q v)
    {u : Nat} (c : Chain P Q u u) : False := by
  have h := drops gap c
  omega

theorem strictGap (n p : Nat) (hp : 4 * p ≤ n) :
    n ≤ 2 * (n - 2 * p) := by omega

theorem nineEndpointRange :
    ([15,17,19] : List Nat).all (fun v => decide (135 ≤ 9*v ∧ 9*v ≤ 5*135)) = true := by
  decide

theorem nineCount (required available : Nat) (h₁ : 4 ≤ required)
    (h₂ : available ≤ 3) (h₃ : required ≤ available) : False := by omega

end PT019.AB308
