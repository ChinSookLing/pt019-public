-- Lean 4.16.0 core. No imports. Endpoints in the first section have
-- been put over a common positive denominator.
namespace PrivateAudit
private theorem notGT {a b : Int} : ¬ (b < a) → a ≤ b := by omega
private theorem notLT {a b : Int} : a ≤ b → ¬ (b < a) := by omega
variable {ι : Type} (L R : ι → Int)
def Edge (i j : ι) : Prop := R j < L i
def Star (a : ι) : Prop := ∀ i j, Edge L R i j → i = a ∨ j = a

theorem retained (a : ι) :
    Star L R a ↔ ∀ i j, i ≠ a → j ≠ a → L i ≤ R j := by
  constructor
  · intro h i j hi hj
    apply notGT
    intro z
    rcases h i j z with e | e
    · exact hi e
    · exact hj e
  · intro h i j e
    by_cases u : i = a
    · exact Or.inl u
    by_cases w : j = a
    · exact Or.inr w
    exact False.elim (notLT (h i j u w) e)

-- Pick any largest left and any smallest right, ties allowed.
theorem two_centres (a b : ι) (h : Edge L R a b) :
    (∃ c, Star L R c) ↔ Star L R a ∨ Star L R b := by
  constructor
  · rintro ⟨c,hc⟩
    rcases hc a b h with e | e
    · exact Or.inl (e.symm ▸ hc)
    · exact Or.inr (e.symm ▸ hc)
  · rintro (h1|h1)
    · exact ⟨a,h1⟩
    · exact ⟨b,h1⟩

theorem avoids (a : ι) (h : ¬ Star L R a) :
    ∃ i j, i ≠ a ∧ j ≠ a ∧ Edge L R i j := by
  apply Classical.byContradiction
  intro he
  apply h
  apply (retained L R a).mpr
  intro i j hi hj
  exact notGT (fun z => he ⟨i,j,hi,hj,z⟩)

-- c=d is a triangle. Otherwise (c,b) and (a,d) have no common row.
theorem fork (a b : ι) (well : ∀ i, L i ≤ R i)
    (left : ∀ i, L i ≤ L a) (right : ∀ i, R b ≤ R i)
    (ha : ¬ Star L R a) (hb : ¬ Star L R b) :
    a ≠ b ∧ Edge L R a b ∧
    ∃ c d, c ≠ a ∧ c ≠ b ∧ d ≠ a ∧ d ≠ b ∧ Edge L R c b ∧ Edge L R a d := by
  obtain ⟨c,j,hca,_,hcj⟩ := avoids L R a ha
  obtain ⟨i,d,_,hdb,hid⟩ := avoids L R b hb
  have cb : R b < L c := Int.lt_of_le_of_lt (right j) hcj
  have ad : R d < L a := Int.lt_of_lt_of_le hid (left i)
  have ab : R b < L a := Int.lt_of_lt_of_le cb (left c)
  refine ⟨?_,ab,c,d,hca,?_,?_,hdb,cb,ad⟩
  · intro h; rw [h] at ab; exact notLT (well b) ab
  · intro h; rw [h] at cb; exact notLT (well b) cb
  · intro h; rw [h] at ad; exact notLT (well a) ad

theorem fork_forbids (a b c d : ι)
    (hca : c ≠ a) (hdb : d ≠ b) (hab : a ≠ b)
    (ab : Edge L R a b) (cb : Edge L R c b) (ad : Edge L R a d) :
    ¬ ∃ z, Star L R z := by
  intro h
  rcases (two_centres L R a b ab).mp h with ha | hb
  · exact (ha c b cb).elim hca (Ne.symm hab)
  · exact (hb a d ad).elim hab hdb

-- Integer band for the added row. The SAME integer is essential.
theorem same_turn (l r s t : Int) :
    (∃ k : Int, l ≤ k ∧ k ≤ r ∧ s ≤ k ∧ k ≤ t) ↔ max l s ≤ min r t := by
  constructor
  · rintro ⟨k,h1,h2,h3,h4⟩
    omega
  · intro h
    exact ⟨max l s,by omega⟩

-- X is the largest of the rounded lower bounds; Y the smallest upper.
theorem missed (X Y : Int) : ¬ X ≤ Y ↔ Y + 1 ≤ X := by omega

-- m=N-1, h=H_ij, S=i+j.
theorem deficit (N h S : Int) (ok : S ≤ N*h)
    (edge : (N-1)*h < S) : 0 ≤ N*h-S ∧ N*h-S < h ∧ 0 < h := by
  rw [Int.sub_mul,Int.one_mul] at edge
  omega

-- A θ record in the smaller instance, hidden from every deletion,
-- and with its parent row good, is already a parent solution.
-- Here F is exact feasibility, A early success, H a necessary mask.
theorem first_missing (F A H : Nat → Prop) (v : Nat)
    (minimal : ∀ b, 0 < b → b < v → F b)
    (fails : ¬ F v)
    (sound : ∀ b, A b → F b)
    (mask : ∀ b, 0 < b → b < v → F b → ¬ A b → ¬ F v → H b) :
    ¬ A v ∧ ∀ b, 0 < b → b < v → A b ∨ H b := by
  refine ⟨fun hv => fails (sound v hv),?_⟩
  intro b pos lt
  by_cases h : A b
  · exact Or.inl h
  · exact Or.inr (mask b pos lt (minimal b pos lt) h fails)

end PrivateAudit
#print axioms PrivateAudit.retained
#print axioms PrivateAudit.two_centres
#print axioms PrivateAudit.avoids
#print axioms PrivateAudit.fork
#print axioms PrivateAudit.fork_forbids
#print axioms PrivateAudit.same_turn
#print axioms PrivateAudit.missed
#print axioms PrivateAudit.deficit
#print axioms PrivateAudit.first_missing

namespace PrivateAudit
-- Denominator cleared. A time movement changes each of the two
-- phases by at most one common slack unit D. M is the phase period.
theorem no_wrap (M T D f g : Int) (small : D < T)
    (l : T ≤ f) (r : f ≤ M-T) (h : -D ≤ g-f) (k : g-f ≤ D) :
    0 < g ∧ g < M := by omega

-- h = a*l - f*k is an integer. Strict lower/upper bounds on a
-- marked crossing bound the ratio of speeds.
theorem ratio (N a f h : Int) (lo : N*f-(N-1)*a < N*((N-1)*h))
    (hi : N*h < a+f) (hn : 1 < N) :
    f < 2*((N-1)*a) := by
  have h1 := Int.mul_lt_mul_of_pos_left hi (show 0 < N-1 by omega)
  rw [Int.mul_add, ← Int.mul_assoc, Int.mul_comm (N-1) N, Int.mul_assoc N (N-1)] at h1
  rw [Int.sub_mul N 1 f, Int.one_mul] at h1
  omega

-- A strictly covered interval cannot bridge two slow arcs via
-- a single fast arc, since its gap is at least the fast arc length.
theorem gap (N a f : Int) (hN : 4 ≤ N) (ha : 0 < a) (hf : a ≤ f) :
    2*a ≤ (N-2)*f := by
  have h := Int.mul_le_mul_of_nonneg_right (show 2 ≤ N-2 by omega)
     (show 0 ≤ f by omega)
  omega

end PrivateAudit
#print axioms PrivateAudit.no_wrap
#print axioms PrivateAudit.ratio
#print axioms PrivateAudit.gap
