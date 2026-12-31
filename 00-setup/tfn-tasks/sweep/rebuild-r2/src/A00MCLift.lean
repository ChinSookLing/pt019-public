import Std

/- PT-019 MC1 / Lift | A00 | Lean 4.16.0 | source draft, A03 build pending. -/
namespace A00MCLift
set_option autoImplicit false

-- Compare two strict failures on the same row.
theorem separated (B D k x y t : Int) (hd : 0 < D) (hk : 0 < k)
    (bound : (k+1)*B ≤ D) (hx : -B < x ∧ x < B) (hy : -B < y ∧ y < B)
    (eqn : k*x - y = D*t) : t = 0 := by
  have lo := Int.mul_lt_mul_of_pos_left hx.1 hk
  have hi := Int.mul_lt_mul_of_pos_left hx.2 hk
  rw [Int.mul_neg] at lo
  rw [Int.add_mul, Int.one_mul] at bound
  by_cases pos : 1 ≤ t
  · have v := Int.mul_le_mul_of_nonneg_left pos (show 0 ≤ D by omega)
    rw [Int.mul_one] at v
    omega
  by_cases neg : t ≤ -1
  · have v := Int.mul_le_mul_of_nonneg_left neg (show 0 ≤ D by omega)
    rw [Int.mul_neg, Int.mul_one] at v
    omega
  omega

-- A and C are candidate numerators before reduction, common denominator q*d.
-- The link is exactly the cancellation of the child numerator.
theorem no_pair (N q d k w A C r s i j : Int)
    (hd : 0 < N*d) (hk : 0 < k)
    (bound : (k+1)*(q*d) ≤ N*d)
    (link : k*A-C = (k*r-s)*d)
    (nonres : ∀ z : Int, w*(k*r-s) ≠ q*z)
    (first : -(q*d) < N*(w*A-q*d*i) ∧ N*(w*A-q*d*i) < q*d)
    (last : -(q*d) < N*(w*C-q*d*j) ∧ N*(w*C-q*d*j) < q*d) : False := by
  have eqn : k*(N*(w*A-q*d*i))-N*(w*C-q*d*j) =
      N*d*(w*(k*r-s)-q*(k*i-j)) := by
    have m : N*w*(k*A-C) = N*w*((k*r-s)*d) := by rw [link]
    simp only [Int.mul_sub, Int.sub_mul, Int.mul_assoc, Int.mul_comm, Int.mul_left_comm] at m ⊢
    omega
  have z := separated _ _ _ _ _ _ hd hk bound first last eqn
  exact nonres (k*i-j) (by omega)

def Distinct {T : Type} : List T → Prop
  | [] => True
  | x::xs => x ∉ xs ∧ Distinct xs

theorem strip {T : Type} (hit : T → Prop)
    (once : ∀ x y, hit x → hit y → x = y)
    (xs : List T) (fresh : Distinct xs) :
    ∃ ys : List T, Distinct ys ∧ xs.length ≤ ys.length + 1 ∧
      ∀ y ∈ ys, y ∈ xs ∧ ¬hit y := by
  classical
  induction xs with
  | nil =>
    refine ⟨[], trivial, by simp, ?_⟩
    simp
  | cons x xs ih =>
    change x ∉ xs ∧ Distinct xs at fresh
    by_cases hx : hit x
    · refine ⟨xs, fresh.2, by simp, ?_⟩
      intro y hy
      refine ⟨List.mem_cons.mpr (Or.inr hy), ?_⟩
      intro h
      exact fresh.1 ((once y x h hx) ▸ hy)
    · obtain ⟨ys,dy,sz,sub⟩ := ih fresh.2
      refine ⟨x::ys, ?_, ?_, ?_⟩
      · exact ⟨fun h => fresh.1 (sub x h).1, dy⟩
      · simp only [List.length_cons]
        omega
      · intro y hy
        rcases List.mem_cons.mp hy with a | b
        · subst y
          exact ⟨by simp, hx⟩
        · exact ⟨List.mem_cons.mpr (Or.inr (sub y b).1), (sub y b).2⟩

-- Candidates are labels. A row is charged at most once (prime case).
theorem survivor {T W : Type} (hit : W → T → Prop)
    (rows : List W) (xs : List T)
    (once : ∀ w ∈ rows, ∀ x y, hit w x → hit w y → x = y)
    (fresh : Distinct xs) (budget : rows.length < xs.length) :
    ∃ y ∈ xs, ∀ w ∈ rows, ¬hit w y := by
  induction rows generalizing xs with
  | nil =>
    cases xs with
    | nil => simp at budget
    | cons x xs => exact ⟨x, by simp, by simp⟩
  | cons w rows ih =>
    obtain ⟨ys,dy,sz,sub⟩ := strip (hit w) (once w (by simp)) xs fresh
    have tail : ∀ v ∈ rows, ∀ x y, hit v x → hit v y → x = y :=
      fun v hv => once v (List.mem_cons.mpr (Or.inr hv))
    simp only [List.length_cons] at budget
    obtain ⟨y,hy,good⟩ := ih ys tail dy (by omega)
    refine ⟨y, (sub y hy).1, ?_⟩
    intro v hv
    rcases List.mem_cons.mp hv with a | b
    · subst v
      exact (sub y hy).2
    · exact good v b

-- Abstract minimality step. The transfer premise has to be proved independently.
theorem descend {A : Type} (size weight : A → Nat) (solved : A → Prop)
    (parent child : A)
    (minimal : ∀ x, size x < size parent ∨
      (size x = size parent ∧ weight x < weight parent) → solved x)
    (lt : size child < size parent ∨
      (size child = size parent ∧ weight child < weight parent))
    (transfer : solved child → solved parent) : solved parent :=
  transfer (minimal child lt)

#print axioms separated
#print axioms no_pair
#print axioms strip
#print axioms survivor
#print axioms descend
end A00MCLift
