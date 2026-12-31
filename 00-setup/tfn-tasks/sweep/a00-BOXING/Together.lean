import Central
import Descent
namespace Boxing

variable {I : Type} {V W : I → Nat} {S : I → Prop} {E : I → I → Prop}
variable {N Q a : Nat} {i j : I}
open ZBridge

-- Interface for the shorter lists: after dividing S by g use its own list;
-- when g=2 adjoin the speed 1 and use threshold 1/Q.
def SmallerLifts (N Q : Nat) (V : I → Nat) (S : I → Prop) : Prop :=
  ∀ g : Nat, 2 ≤ g → (∀ i, S i → g ∣ V i) →
    ∃ x d, 0 < d ∧ x < d ∧
      (g=2 → ok Q 1 x d ∧ ∀ i, S i → ok Q (V i / g) x d) ∧
      (3 ≤ g → ∀ i, S i → ok N (V i / g) x d)

theorem primitive_mid (q : 9 ≤ Q) (qn : Q ≤ N) (mid : Mid N Q V S)
    (lifts : SmallerLifts N Q V S) : PrimitiveOn V S := by
  intro g pos h
  apply Classical.byContradiction
  intro ne
  obtain ⟨x,d,pd,r,e,t⟩ := lifts g (by omega) h
  have z : ∀ i, S i → V i = g * (V i/g) := fun i hi => (Nat.mul_div_cancel' (h i hi)).symm
  by_cases b : g=2
  · subst g
    exact even_forbidden (W:=fun i => V i / 2) qn mid z pd r (e rfl).1 (e rfl).2
  · exact three_forbidden (W:=fun i => V i / g) q (by omega : 3 ≤ g) mid z pd r (t (by omega))

theorem terminal_cap {f : I} (r : Walk E i f) (fit : Fit 1 V W E)
    (last : W f ≤ V f) : W i ≤ V i := by
  apply Nat.le_of_not_gt
  intro bad
  have h := (forward fit r 1).2
  simp only [Nat.one_mul] at h
  omega

theorem close_pair (con : Connected E S) (hi : S i) (hj : S j)
    (e : Fit a V W E) (pos : 0 < W i) (eq : W i = W j) :
    a*V j < a*V i + W i := by
  let b := a*V i / W i + 1
  have h : a*V i < b*W i := by
    dsimp [b]
    rw [Nat.succ_mul]
    have d := Nat.div_add_mod (a*V i) (W i)
    rw [Nat.mul_comm (W i)] at d
    have := Nat.mod_lt (a*V i) pos
    omega
  have f := (forward e (con _ _ hi hj) b).2 h
  rw [←eq] at f
  have r : b*W i ≤ a*V i + W i := by
    dsimp [b]
    rw [Nat.succ_mul]
    exact Nat.add_le_add_right (Nat.div_mul_le_self _ _) _
  omega

-- All caps below a given row's speed through height D are ruled out
-- by the comparison block; no terminal bound on the comparison speeds.
theorem combined {G : Graph I} {f : I} {cap h D : Nat}
    (q : 9 ≤ Q) (qn : Q ≤ N) (mid : Mid N Q V S) (lifts : SmallerLifts N Q V S)
    (con : Connected E S) (pv : ∀ i, 0 < V i) (hi : S i)
    (r : Back G f cap i h) (sm : h < V i) (hd : h ≤ D)
    (links : ∀ a, 0 < a → a ≤ D → InGraph G V E a) :
    ∃ x, Back G f cap x 0 :=
  burn con (primitive_mid q qn mid lifts) pv hi sm r
    (fun a pa l => links a pa (Nat.le_trans l hd))

end Boxing
#print axioms Boxing.primitive_mid
#print axioms Boxing.terminal_cap
#print axioms Boxing.close_pair
#print axioms Boxing.combined
