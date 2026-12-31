-- PT-019, local integer lemma. Lean 4.16.0 core.
namespace Switch

-- Two gap numerators X and Y in the open interval (|v-w|,v+w).
-- X-Y = N*D*(b-b'), D is the fixed minor.
theorem separated (v w N D b c X Y : Int)
    (hb : 6 ≤ N)
    (hv : v-w < X) (hw : w-v < X) (hx : X < v+w)
    (kv : v-w < Y) (kw : w-v < Y) (ky : Y < v+w)
    (step : X-Y=N*(D*(b-c)))
    (inc : v ≤ 3*D ∨ w ≤ 3*D ∨ v ≤ -3*D ∨ w ≤ -3*D)
    (_hp : 0 < v) (_hq : 0 < w) :
    b=c := by
  by_cases ne : b=c
  · exact ne
  have mulabs : ∀ (u z : Int), 0 ≤ u → z ≠ 0 →
      u ≤ u*z ∨ u*z ≤ -u := by
    intro u z hu hz
    by_cases hi : 1 ≤ z
    · have he := Int.mul_le_mul_of_nonneg_left hi hu
      rw [Int.mul_one] at he
      omega
    · have hi' : z ≤ -1 := by omega
      have he := Int.mul_le_mul_of_nonneg_left hi' hu
      rw [Int.mul_neg, Int.mul_one] at he
      omega
  have hbc : b-c ≠ 0 := by omega
  have pos : 0 ≤ N := by omega
  have a := mulabs N (b-c) pos hbc
  rw [Int.mul_left_comm N D] at step
  have t : 6 ≤ N*(b-c) ∨ N*(b-c) ≤ -6 := by omega
  have lower : ∀ (u z : Int), 0 ≤ u → (6 ≤ z ∨ z ≤ -6) →
      6*u ≤ u*z ∨ u*z ≤ -(6*u) := by
    intro u z hu hz
    rcases hz with hh|hh
    · have he := Int.mul_le_mul_of_nonneg_left hh hu
      rw [Int.mul_comm u 6] at he
      exact Or.inl he
    · have he := Int.mul_le_mul_of_nonneg_left hh hu
      rw [Int.mul_neg, Int.mul_comm u 6] at he
      exact Or.inr he
  by_cases h : 0 ≤ D
  · have h1 := lower D _ h t
    omega
  · have h1 := lower (-D) _ (by omega) t
    rw [Int.neg_mul] at h1
    omega

-- E_i and E_j in {-1,0,1} are unequal.
theorem minor_size (v w D e f : Int) (_hp : 0 < v) (_hq : 0 < w)
    (he : -1 ≤ e ∧ e ≤ 1) (hf : -1 ≤ f ∧ f ≤ 1)
    (ne : e ≠ f) (rel : 3*D=w*e-v*f) :
    v ≤ 3*D ∨ w ≤ 3*D ∨ v ≤ -3*D ∨ w ≤ -3*D := by
  have a : e = -1 ∨ e = 0 ∨ e = 1 := by omega
  have b : f = -1 ∨ f = 0 ∨ f = 1 := by omega
  rcases a with h|h|h <;> rcases b with k|k|k <;> subst e <;> subst f <;>
    simp only [Int.mul_neg,Int.mul_one,Int.mul_zero] at rel <;> omega

theorem once (v w N D b c e f k l : Int)
    (hp : 0 < v) (hq : 0 < w) (hb : 6 ≤ N)
    (he : -1 ≤ e ∧ e ≤ 1) (hf : -1 ≤ f ∧ f ≤ 1)
    (ne : e ≠ f) (rel : 3*D=w*e-v*f)
    (a : v-w < N*(v*l-w*k+D*b) ∧ w-v < N*(v*l-w*k+D*b) ∧ N*(v*l-w*k+D*b) < v+w)
    (z : v-w < N*(v*l-w*k+D*c) ∧ w-v < N*(v*l-w*k+D*c) ∧ N*(v*l-w*k+D*c) < v+w) :
    b=c := by
  have h := minor_size v w D e f hp hq he hf ne rel
  apply separated v w N D b c _ _ hb a.1 a.2.1 a.2.2 z.1 z.2.1 z.2.2 _ h hp hq
  rw [Int.mul_sub D,Int.mul_sub N,Int.mul_add N,Int.mul_add N]
  omega

end Switch
#print axioms Switch.separated
#print axioms Switch.minor_size
#print axioms Switch.once
