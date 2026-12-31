import Std

namespace A00K37

theorem leastPositive (u r s k : Int) (hr : 0 < r) (hs : r ≤ s)
    (eq : u = r + s*k) (pos : 0 < u) : r ≤ u := by
  by_cases h : 0 ≤ k
  · have z := Int.mul_nonneg (show 0 ≤ s by omega) h
    omega
  · have z := Int.mul_le_mul_of_nonneg_left (show k ≤ -1 by omega) (show 0 ≤ s by omega)
    simp only [Int.mul_neg, Int.mul_one] at z
    omega

structure Arc where
  lo : Int
  hi : Int
  fee : Nat

def Hit (a : Arc) (p : Int) := a.lo < p ∧ p < a.hi
def All (xs : List Arc) (d : Nat) := ∀ p : Nat, p < d → ∃ a ∈ xs, Hit a p
def Toll (xs : List Arc) := ∀ a ∈ xs, ∀ b ∈ xs, Hit b a.lo → a.lo + (a.fee : Int) ≤ b.hi
def start (a : Arc) : Nat := if a.lo < 0 then 0 else a.lo.toNat + a.fee
def width (d : Nat) (a : Arc) : Nat := min d a.hi.toNat - start a
def cells (d : Nat) (a : Arc) := List.range' (start a) (width d a)

theorem earliest (xs : List Arc) (p : Int) (has : ∃ a ∈ xs, Hit a p) :
    ∃ a ∈ xs, Hit a p ∧ (∀ b ∈ xs, Hit b p → a.lo ≤ b.lo) := by
  induction xs with
  | nil => simp at has
  | cons a xs ih =>
    by_cases t : ∃ b ∈ xs, Hit b p
    · obtain ⟨b,hb,hp,le⟩ := ih t
      by_cases u : Hit a p ∧ a.lo < b.lo
      · refine ⟨a,by simp,u.1,?_⟩
        intro c hc cp
        rcases List.mem_cons.mp hc with h|h
        · rw [h]
          omega
        · have := le c h cp
          omega
      · refine ⟨b,by simp [hb],hp,?_⟩
        intro c hc cp
        rcases List.mem_cons.mp hc with h|h
        · subst c
          have e : ¬ a.lo < b.lo := fun z => u ⟨cp,z⟩
          omega
        · exact le c h cp
    · obtain ⟨b,hb,hp⟩ := has
      rcases List.mem_cons.mp hb with h|h
      · subst b
        refine ⟨a,by simp,hp,?_⟩
        intro c hc cp
        rcases List.mem_cons.mp hc with e|e
        · rw [e]
          omega
        · exact False.elim (t ⟨c,e,cp⟩)
      · exact False.elim (t ⟨b,h,hp⟩)

theorem trimmed (xs : List Arc) (d : Nat) (h : All xs d) (f : Toll xs)
    (p : Nat) (hp : p < d) : p ∈ xs.flatMap (cells d) := by
  obtain ⟨a,ha,⟨lo,hi⟩,first⟩ := earliest xs p (h p hp)
  have b : start a ≤ p := by
    unfold start
    split
    · omega
    · obtain ⟨c,hc,cl,ch⟩ := h a.lo.toNat (by omega)
      have fee := f a ha c hc ⟨by omega,by omega⟩
      by_cases y : (p : Int) < c.hi
      · have z := first c hc ⟨by omega,y⟩
        omega
      · omega
  apply List.mem_flatMap.mpr
  refine ⟨a,ha,List.mem_range'.mpr ⟨p-start a,?_,?_⟩⟩
  · unfold width
    omega
  · rw [Nat.one_mul]
    omega

theorem count (d : Nat) (ys : List Nat) (h : ∀ p < d, p ∈ ys) : d ≤ ys.length := by
  induction d generalizing ys with
  | zero => omega
  | succ d ih =>
    have e := h d (by omega)
    have y := ih (ys.erase d) (fun p hp => (List.mem_erase_of_ne (by omega : p ≠ d)).mpr
      (h p (by omega)))
    rw [List.length_erase_of_mem e] at y
    have z : 0 < ys.length := List.length_pos_of_mem e
    omega

theorem bill (xs : List Arc) (d : Nat) :
    (xs.flatMap (cells d)).length = (xs.map (width d)).sum := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    rw [List.flatMap_cons, List.length_append, ih, List.map_cons, List.sum_cons]
    simp [cells]

theorem necessary (xs : List Arc) (d : Nat) (h : All xs d) (f : Toll xs) :
    d ≤ (xs.map (width d)).sum := by
  rw [← bill]
  exact count d _ (trimmed xs d h f)

theorem exit (xs : List Arc) (d : Nat) (f : Toll xs)
    (short : (xs.map (width d)).sum < d) :
    ∃ p : Nat, p < d ∧ ∀ a ∈ xs, ¬ Hit a p := by
  apply Classical.byContradiction
  intro no
  apply Nat.not_lt_of_ge (necessary xs d ?_ f) short
  intro p hp
  apply Classical.byContradiction
  intro none
  exact no ⟨p,hp,fun a ha hh => none ⟨a,ha,hh⟩⟩

#print axioms leastPositive
#print axioms earliest
#print axioms trimmed
#print axioms count
#print axioms bill
#print axioms necessary
#print axioms exit
end A00K37
