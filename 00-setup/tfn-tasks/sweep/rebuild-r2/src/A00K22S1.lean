import Std

/- PT-019 KEY-22S1 | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K22S1
set_option autoImplicit false

def total : List Nat → Nat
  | [] => 0
  | x :: xs => x + total xs

-- For a descending table the first element dominates every later one.
def gaps (x : Nat) : List Nat → Nat
  | [] => 0
  | y :: ys => (x - y) + gaps x ys

def spread : List Nat → Nat
  | [] => 0
  | x :: xs => gaps x xs + spread xs

def moment : List Nat → Nat
  | [] => 0
  | x :: xs => xs.length * x + moment xs

def desc : List Nat → Prop
  | [] => True
  | x :: xs => (∀ y ∈ xs, y ≤ x) ∧ desc xs

theorem gaps_add (x : Nat) (xs : List Nat) (h : ∀ y ∈ xs, y ≤ x) :
    gaps x xs + total xs = xs.length * x := by
  induction xs with
  | nil => simp [gaps, total]
  | cons y ys ih =>
    have h₁ := h y (by simp)
    have h₂ := ih (fun z hz => h z (by simp [hz]))
    simp only [gaps, total, List.length_cons, Nat.succ_mul, Nat.add_mul, Nat.one_mul]
    omega

-- No subtraction of 1 from length is needed at the empty list.
theorem weighted (xs : List Nat) (h : desc xs) :
    xs.length * total xs + spread xs = total xs + 2 * moment xs := by
  induction xs with
  | nil => simp [spread, moment, total]
  | cons x ys ih =>
    change (∀ y ∈ ys, y ≤ x) ∧ desc ys at h
    have e := gaps_add x ys h.1
    have f := ih h.2
    simp only [List.length_cons, total, spread, moment,
      Nat.succ_mul, Nat.mul_add, Nat.add_mul, Nat.one_mul]
    omega

theorem threshold (x H : Nat) (xs : List Nat) (h : desc (x :: xs)) :
    xs.length * total (x :: xs) + spread (x :: xs) ≥ xs.length * H ↔
      2 * moment (x :: xs) ≥ xs.length * H := by
  have e := weighted (x :: xs) h
  simp only [List.length_cons, Nat.succ_mul, Nat.add_mul, Nat.one_mul] at e
  omega

theorem equality_case :
    2 * moment [16, 4, 1] = 2 * 36 ∧ total [16, 4, 1] < 36 := by decide

-- Projection of the weighted residual, conditional only on the threshold failing.
theorem half_height (x H : Nat) (xs : List Nat) (h : desc (x :: xs))
    (miss : xs.length * total (x :: xs) + spread (x :: xs) < xs.length * H) :
    2*x < H := by
  have h₁ : 2 * moment (x :: xs) < xs.length * H := by
    by_cases b : xs.length * H ≤ 2 * moment (x :: xs)
    · have c := (threshold x H xs h).mpr b
      omega
    · omega
  change 2 * (xs.length * x + moment xs) < xs.length * H at h₁
  by_cases b : H ≤ 2*x
  · have t := Nat.mul_le_mul_left xs.length b
    rw [← Nat.mul_assoc, Nat.mul_comm xs.length 2, Nat.mul_assoc] at t
    omega
  · omega

#print axioms gaps_add
#print axioms weighted
#print axioms threshold
#print axioms equality_case
#print axioms half_height
end A00K22S1
