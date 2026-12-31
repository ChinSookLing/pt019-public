import Six
namespace Last
open Chain ZBridge
variable {N m : Nat}

def BoundedCost (N : Nat) (V : Fin m → Nat) :=
  ∃ q H A : Nat, 3≤q ∧ 2*q≤3*N ∧ 0<H ∧ A<N*H ∧
    (∀ i, Nat.gcd q (V i)=1) ∧ budget N q H A V < q-1

def Gain (N : Nat) (V : Fin m → Nat) :=
  ∃ (D : Nat) (s : List Nat) (c : Nat → Nat), 0<D ∧ (∀ a∈s, a≤D) ∧
    (∀ a∈s, ∀ i, i∈misses N D V a → Trap N D V i a → 0<c a) ∧
    total s (due N D V)+total s c<2*s.length+total s (over N D V)

theorem answer (pn : 2≤N) (pm : 0<m) {V : Fin m → Nat} (pv : Pos V)
    (h : BoundedCost N V ∨ Gain N V) : Win N V := by
  rcases h with ⟨q,H,A,p,r,ph,ps,u,b⟩|⟨d,s,c,p,l,t,g⟩
  · obtain ⟨a,_,_,x,y,w⟩ := quota p r ph ps u b
    exact ⟨_,_,x,y,w⟩
  · exact mass pn p pv pm s l c t g

theorem word_zero {i : Fin m} {k P G} (pn : 2≤N) (word : Word N i k P G)
    (cut : ∀ v, Sol G i (2*k) v →
      (∀ j, (∃ b, Back G i (2*k) j b) →
        Back G i (2*k) j (v j) ∧ ∀ b, Back G i (2*k) j b → v j ≤ b) →
      BoundedCost N v ∨ Gain N v) :
    ∃ x, Back G i (2*k) x 0 := by
  apply Classical.byContradiction
  intro no
  obtain ⟨v,sol,reach⟩ := assemble pn word (fun x h => no ⟨x,h⟩)
  have pm := i.isLt
  exact sol_no_win word sol (answer pn (by omega) sol.1 (cut v sol reach))
end Last
#print axioms Last.answer
#print axioms Last.word_zero
