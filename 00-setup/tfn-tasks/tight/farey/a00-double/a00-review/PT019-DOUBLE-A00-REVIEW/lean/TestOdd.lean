/- PT-019 | nondegenerate counterexample for k=3, and repair. -/
import Odd
namespace PT019.CheckOdd
open PT019.Double PT019.Double2
set_option maxHeartbeats 5000000

def B : List Int := [1,37,25]
def C : List Int := [4,8,12,16,20,28,32,36,40]

theorem spacing : ∀ v ∈ B, ∀ r : Int, 1 ≤ r → r ≤ (3:Int) →
    SGood 13 48 (2*48) (r*(v*12)) ∧ (r%2 = 1 → SGood 13 48 (3*48) (r*(v*12))) := by
  intro v hv r hr hs
  simp [B] at hv
  rcases hv with rfl|rfl|rfl <;> constructor
  all_goals unfold SGood at * <;> intros <;> omega

theorem keep : ∀ v ∈ C, (∀ j : Nat, j < 3 → SGood 13 48 48 (v*(1+(j:Int)*12))) ∧
    SGood 13 48 48 (v*26) ∧ SGood 13 48 48 (v*38) := by
  intro v hv
  simp [C] at hv
  rcases hv with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> refine ⟨?_,?_,?_⟩
  all_goals unfold SGood <;> intros <;> omega

theorem frontFail : ¬∃ j : Nat, j < 3 ∧ ∀ v ∈ B ++ C, Good 13 48 48 (v*(1+(j:Int)*12)) := by
  rintro ⟨j,hj,hs⟩
  have h0 := hs 1 (by simp [B]) 0
  have h1 := hs 37 (by simp [B]) 10
  have h2 := hs 25 (by simp [B]) 13
  have : j = 0 ∨ j = 1 ∨ j = 2 := by omega
  rcases this with rfl|rfl|rfl <;> omega

theorem oldFail : ¬∀ v ∈ B ++ C, Good 13 48 48 (v*26) := by
  intro h
  have := h 37 (by simp [B]) 20
  omega

theorem repaired : ∀ v ∈ B ++ C, SGood 13 48 48 (v*38) := by
  have hc : ∀ v ∈ C, (∀ j : Nat, j < 3 → SGood 13 48 48 (v*(1+(j:Int)*12))) ∧
    SGood 13 48 48 (v*(2*1+((3:Nat):Int)*12)) :=
    fun v hv => ⟨(keep v hv).1,(keep v hv).2.2⟩
  rcases D1OddS (n:=13) (D:=48) (τ:=1) (σ:=12) (k:=3) B C (by decide) (by decide) spacing hc
    with ⟨j,hj,hf⟩ | ht
  · apply False.elim
    apply frontFail
    refine ⟨j,hj,?_⟩
    intro v hv a
    have := hf v hv a
    omega
  · exact ht

#print axioms spacing
#print axioms keep
#print axioms frontFail
#print axioms oldFail
#print axioms repaired
end PT019.CheckOdd
