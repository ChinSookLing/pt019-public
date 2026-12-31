import Std

/- PT-019 KEY-24 | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K24
set_option autoImplicit false

-- Scaled common-integer constraints. Each i may itself be an ordered edge.
def fits (s b d x c : Int) : Prop := (c*d-x)*s ≤ b

theorem neighbours {I : Type} (s b : I → Int) (d x k : Int)
    (hd : 0 < d) (hk : k*d ≤ x) (hk' : x ≤ (k+1)*d) (hb : ∀ i, 0 ≤ b i) :
    (∃ c : Int, ∀ i, fits (s i) (b i) d x c) ↔
    ((∀ i, fits (s i) (b i) d x k) ∨ (∀ i, fits (s i) (b i) d x (k+1))) := by
  constructor
  · rintro ⟨c, good⟩
    by_cases low : c ≤ k
    · left
      intro i
      have hc := good i
      unfold fits at hc ⊢
      have hi := hb i
      have t := Int.mul_le_mul_of_nonneg_right low (show 0 ≤ d by omega)
      by_cases pos : 0 ≤ s i
      · have z := Int.mul_nonneg (show 0 ≤ x-k*d by omega) pos
        rw [Int.sub_mul] at z
        rw [Int.sub_mul]
        omega
      · have z := Int.mul_nonneg (show 0 ≤ k*d-c*d by omega)
          (show 0 ≤ -s i by omega)
        simp only [Int.mul_neg, Int.sub_mul] at z hc ⊢
        omega
    · right
      intro i
      have hc := good i
      unfold fits at hc ⊢
      have hi := hb i
      have t := Int.mul_le_mul_of_nonneg_right (show k+1 ≤ c by omega)
        (show 0 ≤ d by omega)
      by_cases pos : 0 ≤ s i
      · have z := Int.mul_le_mul_of_nonneg_right
          (show (k+1)*d-x ≤ c*d-x by omega) pos
        omega
      · have z := Int.mul_nonneg (show 0 ≤ (k+1)*d-x by omega)
          (show 0 ≤ -s i by omega)
        rw [Int.mul_neg] at z
        omega
  · rintro (h | h)
    · exact ⟨k, h⟩
    · exact ⟨k+1, h⟩

theorem four_row {I : Type} (s b : I → Int) (d x k : Int)
    (hd : 0 < d) (hk : k*d ≤ x) (hk' : x ≤ (k+1)*d) (hb : ∀ i, 0 ≤ b i) :
    (∃ c : Int, ∀ i, fits (s i) (b i) d x c) ↔
    ∀ i j, fits (s i) (b i) d x k ∨ fits (s j) (b j) d x (k+1) := by
  classical
  rw [neighbours s b d x k hd hk hk' hb]
  constructor
  · rintro (h | h) i j
    · exact Or.inl (h i)
    · exact Or.inr (h j)
  · intro h
    by_cases a : ∀ i, fits (s i) (b i) d x k
    · exact Or.inl a
    obtain ⟨i, hi⟩ := Classical.not_forall.mp a
    exact Or.inr (fun j => (h i j).resolve_left hi)

#print axioms neighbours
#print axioms four_row
end A00K24
