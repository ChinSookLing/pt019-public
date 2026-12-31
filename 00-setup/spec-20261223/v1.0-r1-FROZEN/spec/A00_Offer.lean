/-
PT-019 A00 | Proposed companion for TFN_Spec_v02.lean. No edits to the A03 file.
Draft for compilation, not an assertion of TFN_Final or correctness of F-v0.1.
The Q program only witnesses computability of the two bounds. P cannot read Q.
-/
import TFN_Spec_v02

namespace PT019Spec.A00V02

theorem noFuel (P : Prog) (s : State) : run P s 0 = none := rfl

theorem charge_positive (s : State) (i : Instr) : 0 < cost s i := by
  cases i <;> simp only [cost, ibits] <;> omega

/-- A coefficient computer is a finite program for the same machine. -/
def boundInit (n : Nat) : State :=
  { pc := 0, reg := [(n : Int), 0], mem := [] }

def Coefficients (Q : Prog) (f k : Nat → Nat) : Prop :=
  ∀ n : Nat, ∃ fuel : Nat,
    run Q (boundInit n) fuel = some ((f n : Int), (k n : Int))

def poly (f k : Nat → Nat) (n l : Nat) : Nat :=
  f n * (1 + l) ^ (k n)

/-- Strong delivery option. P is the selector. Q gives its explicit budget
    coefficients. f,k are named witnesses and the ceiling is used directly. -/
def NamedCost (P Q : Prog) (f k : Nat → Nat) : Prop :=
  Coefficients Q f k ∧ TFN_Cost P (poly f k)

theorem poly_fixed (f k : Nat → Nat) : D12a (poly f k) := by
  refine ⟨f, k, ?_⟩
  intro n l
  exact Nat.le_refl _

theorem final_of_named (P Q : Prog) (f k : Nat → Nat)
    (h : NamedCost P Q f k) : TFN_Final :=
  ⟨P, poly f k, h.2, poly_fixed f k⟩

theorem exists_of_named (P Q : Prog) (f k : Nat → Nat)
    (h : NamedCost P Q f k) : TFN_Exists :=
  exists_of_cost P (poly f k) h.2

/-- Only needed when the certificate is advertised for a particular formula F.
    If the program P itself defines the selector, NamedCost is sufficient. -/
def Matches (P : Prog) (f k : Nat → Nat) (F : Input → Nat × Nat) : Prop :=
  ∀ I : Input,
    run P (init I) (poly f k I.N (bitLen I)) =
      some (((F I).1 : Int), ((F I).2 : Int))

theorem named_correct (P Q : Prog) (f k : Nat → Nat)
    (F : Input → Nat × Nat) (h : NamedCost P Q f k)
    (hF : Matches P f k F) (I : Input) : Accept I (F I).1 (F I).2 := by
  obtain ⟨a, D, ha, hA⟩ := h.2 I
  have eq := Option.some.inj (ha.symm.trans (hF I))
  have ea : a = (F I).1 := congrArg (fun p : Int × Int => p.1.toNat) eq
  have ed : D = (F I).2 := congrArg (fun p : Int × Int => p.2.toNat) eq
  rw [← ea, ← ed]
  exact hA

/-- A valid P2 output survives this pointless store at address |v|. -/
def padded : Prog := P2.take 6 ++ [.store 2 0, .halt]

/-- info: none -/
#guard_msgs in #eval run P2 (init I2) 14
/-- info: some (1, 6) -/
#guard_msgs in #eval run P2 (init I2) 15
/-- info: none -/
#guard_msgs in #eval run padded (init I2) 18
/-- info: some (1, 6) -/
#guard_msgs in #eval run padded (init I2) 19

#print axioms noFuel
#print axioms charge_positive
#print axioms final_of_named
#print axioms named_correct

end PT019Spec.A00V02
