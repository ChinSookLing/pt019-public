/- PT-019. Lean 4.16.0 core. Common-origin time combinations. The finite lemma is copied from CUT.
The helper pick is adapted from PT019Spec.PrimeLift.choose (DIRECTED). -/
namespace PT019.Double
set_option maxHeartbeats 1500000
theorem pick {α : Type} (rows : List α) (S : List Nat) (bad : α → Nat → Prop)
    (nd : S.Nodup) (hs : rows.length < S.length)
    (unique : ∀ i ∈ rows, ∀ j ∈ S, ∀ k ∈ S, bad i j → bad i k → j=k) :
    ∃ k ∈ S, ∀ i ∈ rows, ¬bad i k := by
  induction rows generalizing S with
  | nil =>
    obtain ⟨k,hk⟩ := List.exists_mem_of_ne_nil S (List.ne_nil_of_length_pos hs)
    exact ⟨k,hk,by simp⟩
  | cons i rest ih =>
    rw [List.length_cons] at hs
    by_cases h : ∃ k ∈ S, bad i k
    · obtain ⟨k,hk,hb⟩ := h
      have hlen := List.length_erase_of_mem hk
      obtain ⟨j,hj,hg⟩ := ih (S.erase k) (nd.sublist (List.erase_sublist _ _)) (by omega)
        (fun a ha b hb c hc => unique a (List.mem_cons_of_mem _ ha) b (List.mem_of_mem_erase hb)
          c (List.mem_of_mem_erase hc))
      have hm := List.mem_of_mem_erase hj
      refine ⟨j,hm,?_⟩
      intro a ha
      rcases List.mem_cons.mp ha with rfl | ht
      · intro hn
        have he := unique a (List.mem_cons_self _ _) j hm k hk hn hb
        exact nd.not_mem_erase (he ▸ hj)
      · exact hg a ht
    · obtain ⟨j,hj,hg⟩ := ih S nd (by omega)
        (fun a ha => unique a (List.mem_cons_of_mem _ ha))
      refine ⟨j,hj,?_⟩
      intro a ha
      rcases List.mem_cons.mp ha with rfl | ht
      · exact fun hn => h ⟨j,hj,hn⟩
      · exact hg a ht


-- Phase x has common positive denominator D. The integer distance
-- threshold is w / n after scaling the phase numerator.
def Good (n D w x : Int) : Prop :=
  ∀ a : Int, w ≤ n*(x-D*a) ∨ n*(x-D*a) ≤ -w

def Hit (n D x : Int) : Prop :=
  ∃ a : Int, -D < n*(x-D*a) ∧ n*(x-D*a) < D

theorem read {n D x : Int} (h : ¬Hit n D x) : Good n D D x := by
  intro a
  have p : ¬ (-D < n*(x-D*a) ∧ n*(x-D*a) < D) := fun r => h ⟨a,r⟩
  omega

theorem single {n D x y : Int} (a : Hit n D x) (b : Hit n D y)
    (h : Good n D (2*D) (y-x)) : False := by
  obtain ⟨i,hi⟩ := a
  obtain ⟨j,hj⟩ := b
  have q := h (j-i)
  rw [Int.mul_sub D j i, show y-x-(D*j-D*i) = y-D*j-(x-D*i) by omega,
    Int.mul_sub n] at q
  omega

theorem doubleHit {n D x y : Int} (a : Hit n D x) (b : Hit n D y)
    (h : Good n D (3*D) (y-2*x)) : False := by
  obtain ⟨i,hi⟩ := a
  obtain ⟨j,hj⟩ := b
  have q := h (j-2*i)
  rw [Int.mul_sub D j _, Int.mul_left_comm D 2 i,
    show y-2*x-(D*j-2*(D*i)) = y-D*j-2*(x-D*i) by omega,
    Int.mul_sub n,Int.mul_left_comm n 2 _] at q
  omega

-- Original candidates are indexed 0,...,k-1, and index k is the extra one.
-- z v j is the scaled phase numerator of row v at the common candidate j.
theorem escape {n D : Int} (rows keep : List Int) (z : Int → Nat → Int)
    (k : Nat) (count : rows.length ≤ k)
    (hk : ∀ v ∈ keep, ∀ j : Nat, j ≤ k → Good n D D (z v j))
    (h1 : ∀ v ∈ rows, ∀ i j : Nat, i < k → j < k → i ≠ j →
      Good n D (2*D) (z v j-z v i))
    (h2 : ∀ v ∈ rows, ∀ i : Nat, i < k →
      Good n D (3*D) (z v k-2*z v i)) :
    ∃ j : Nat, j ≤ k ∧ ∀ v ∈ rows ++ keep, Good n D D (z v j) := by
  have step : ∀ v ∈ rows, ∀ i ∈ List.range (k+1), ∀ j ∈ List.range (k+1),
      Hit n D (z v i) → Hit n D (z v j) → i = j := by
    intro v hv i hi j hj a b
    have l := List.mem_range.mp hi
    have r := List.mem_range.mp hj
    by_cases p : i=j
    · exact p
    by_cases e : j=k
    · subst j
      exact False.elim (doubleHit a b (h2 v hv i (by omega)))
    by_cases f : i=k
    · subst i
      exact False.elim (doubleHit b a (h2 v hv j (by omega)))
    exact False.elim (single a b (h1 v hv i j (by omega) (by omega) p))
  obtain ⟨j,hj,h⟩ := pick rows (List.range (k+1)) (fun v i => Hit n D (z v i))
    (List.nodup_range _) (by simpa only [List.length_range] using Nat.lt_succ_of_le count) step
  have hj' : j ≤ k := Nat.le_of_lt_succ (List.mem_range.mp hj)
  refine ⟨j,hj',?_⟩
  intro v hv
  rcases List.mem_append.mp hv with b | b
  · exact read (h v b)
  · exact hk v b j hj'

#print axioms read
#print axioms single
#print axioms doubleHit
#print axioms escape
end PT019.Double
