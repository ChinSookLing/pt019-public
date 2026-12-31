import Std

/- PT-019 KEY-27 | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00K27
set_option autoImplicit false

def dot {I : Type} (xs : List I) (v w : I → Int) : Int :=
  match xs with
  | [] => 0
  | i :: ys => v i * w i + dot ys v w

def shift {I : Type} (s w : I → Int) (a : Int) (i : I) := s i - a*w i

theorem dot_shift {I : Type} (xs : List I) (v s w : I → Int) (a : Int) :
    dot xs v (shift s w a) = dot xs v s - a * dot xs v w := by
  induction xs with
  | nil => simp [dot]
  | cons i ys ih =>
    simp only [dot]
    rw [ih]
    simp only [shift, Int.mul_sub, Int.mul_add, Int.mul_assoc, Int.mul_left_comm,
      Int.mul_comm]
    omega

theorem normalize {I J : Type} (xs : List I) (z s w : I → Int)
    (H : J → I → Int) (hz : dot xs z w = 1)
    (hh : ∀ j, dot xs (H j) w = 0) :
    let t := shift s w (dot xs z s)
    dot xs z t = 0 ∧ ∀ j, dot xs (H j) t = dot xs (H j) s := by
  dsimp only
  constructor
  · rw [dot_shift, hz, Int.mul_one, Int.sub_self]
  · intro j
    rw [dot_shift, hh j, Int.mul_zero, Int.sub_zero]

theorem preserve (r p s w a : Int) :
    (r-a*p)*w - p*(s-a*w) = r*w-p*s := by
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_assoc, Int.mul_left_comm, Int.mul_comm]
  omega

-- A common scaled centre follows from pairwise intersection on a finite list.
theorem common (xs : List (Int × Int))
    (h : ∀ u ∈ xs, ∀ v ∈ xs, u.1 ≤ v.2) :
    ∃ z : Int, ∀ u ∈ xs, u.1 ≤ z ∧ z ≤ u.2 := by
  induction xs with
  | nil => exact ⟨0, by simp⟩
  | cons a ys ih =>
    obtain ⟨z, hz⟩ := ih (fun u hu v hv => h u (by simp [hu]) v (by simp [hv]))
    refine ⟨if z < a.1 then a.1 else if a.2 < z then a.2 else z, ?_⟩
    intro u hu
    have haa := h a (by simp) a (by simp)
    have hau := h a (by simp) u hu
    have hua := h u hu a (by simp)
    rcases List.mem_cons.mp hu with he | hy
    · subst u
      by_cases e₁ : z < a.1
      · rw [if_pos e₁]
        omega
      · rw [if_neg e₁]
        split <;> omega
    · have p := hz u hy
      by_cases e₁ : z < a.1
      · rw [if_pos e₁]
        omega
      · rw [if_neg e₁]
        split <;> omega

#print axioms dot_shift
#print axioms normalize
#print axioms preserve
#print axioms common
end A00K27
