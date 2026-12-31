/-! PT-019 L2 (Hesper draft, IDEA): folded residue basics, core Lean only (no Mathlib import).
fold D x = min (x mod D) ((-x) mod D); a runner with speed v is safe at a/D iff N * fold D (a*v) ≥ D. -/
namespace PT019

def fold (D x : Int) : Int := min (x % D) ((-x) % D)

theorem fold_neg (D x : Int) : fold D (-x) = fold D x := by
  unfold fold; rw [Int.neg_neg]; omega

theorem neg_emod_cases (D x : Int) (hD : 0 < D) :
    (x % D = 0 ∧ (-x) % D = 0) ∨ (x % D + (-x) % D = D) := by
  have h1 := Int.emod_nonneg x (Int.ne_of_gt hD)
  have h2 := Int.emod_lt_of_pos x hD
  have h3 := Int.emod_nonneg (-x) (Int.ne_of_gt hD)
  have h4 := Int.emod_lt_of_pos (-x) hD
  have e1 := Int.emod_add_ediv x D
  have e2 := Int.emod_add_ediv (-x) D
  -- x%D + (-x)%D = -D*(x/D + (-x)/D), a multiple of D in [0,2D)
  have hs : x % D + (-x) % D = D * (-(x / D) - (-x) / D) := by
    rw [Int.mul_sub, Int.mul_neg]; omega
  generalize hk : -(x / D) - (-x) / D = k at hs
  have hk0 : 0 ≤ k := by
    by_cases h : k < 0
    · have : D * k < 0 := Int.mul_neg_of_pos_of_neg hD h
      omega
    · omega
  have hk2 : k < 2 := by
    by_cases h : k < 2
    · exact h
    · have : D * 2 ≤ D * k := Int.mul_le_mul_of_nonneg_left (by omega) (Int.le_of_lt hD)
      omega
  have : k = 0 ∨ k = 1 := by omega
  rcases this with h | h
  · left; subst h; rw [Int.mul_zero] at hs; omega
  · right; subst h; rw [Int.mul_one] at hs; exact hs

theorem two_fold_le (D x : Int) (hD : 0 < D) : 2 * fold D x ≤ D := by
  unfold fold
  have h1 := Int.emod_nonneg x (Int.ne_of_gt hD)
  have h3 := Int.emod_nonneg (-x) (Int.ne_of_gt hD)
  rcases neg_emod_cases D x hD with ⟨a, b⟩ | h <;> omega

theorem fold_nonneg (D x : Int) (hD : 0 < D) : 0 ≤ fold D x := by
  unfold fold
  have h1 := Int.emod_nonneg x (Int.ne_of_gt hD)
  have h3 := Int.emod_nonneg (-x) (Int.ne_of_gt hD)
  omega

end PT019
