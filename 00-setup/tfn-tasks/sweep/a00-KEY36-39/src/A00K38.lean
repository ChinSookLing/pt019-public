import Std

namespace A00K38

def Bad (D b t : Int) : Prop := ∃ k : Int, -b < t-D*k ∧ t-D*k < b

theorem fold (D b t : Int) (h : 0 < D) :
    Bad D b t ↔ t%D < b ∨ D < t%D+b := by
  have eu := Int.ediv_add_emod t D
  constructor
  · rintro ⟨k,l,r⟩
    by_cases e : k ≤ t / D
    · have := Int.mul_le_mul_of_nonneg_left e (Int.le_of_lt h)
      omega
    · have := Int.mul_le_mul_of_nonneg_left (show t / D + 1 ≤ k by omega) (Int.le_of_lt h)
      rw [Int.mul_add, Int.mul_one] at this
      omega
  · intro z
    have m := Int.emod_nonneg t (show D ≠ 0 by omega)
    have n := Int.emod_lt_of_pos t h
    rcases z with e|e
    · exact ⟨t / D,by omega,by omega⟩
    · refine ⟨t / D + 1,?_⟩
      rw [Int.mul_add,Int.mul_one]
      omega

theorem scale (D b t h : Int) (pos : 0 < h) :
    Bad (h*D) (h*b) (h*t) ↔ Bad D b t := by
  constructor
  · rintro ⟨k,l,r⟩
    rw [Int.mul_assoc,← Int.mul_sub,← Int.mul_neg] at l
    rw [Int.mul_assoc,← Int.mul_sub] at r
    exact ⟨k,Int.lt_of_mul_lt_mul_left l (by omega),Int.lt_of_mul_lt_mul_left r (by omega)⟩
  · rintro ⟨k,l,r⟩
    refine ⟨k,?_⟩
    rw [Int.mul_assoc,← Int.mul_sub,← Int.mul_neg]
    exact ⟨Int.mul_lt_mul_of_pos_left l pos,Int.mul_lt_mul_of_pos_left r pos⟩

theorem phase (N d x a j k : Int) :
    x*(a+N*j)-N*d*k = x*a+N*(x*j-d*k) := by
  rw [Int.mul_add,Int.mul_left_comm x N j,Int.mul_sub,Int.mul_assoc N d k]
  omega

theorem classes (N d x a j : Int) :
    Bad (N*d) d (x*(a+N*j)) ↔
    ∃ r : Int, -d < x*a+N*r ∧ x*a+N*r < d ∧ d ∣ x*j-r := by
  constructor
  · rintro ⟨k,l,r⟩
    rw [phase] at l r
    exact ⟨x*j-d*k,l,r,⟨k,by omega⟩⟩
  · rintro ⟨r,l,u,k,hk⟩
    refine ⟨k,?_⟩
    rw [phase, show x*j-d*k = r by omega]
    exact ⟨l,u⟩

theorem row_iff (N h d x a j : Int) (pos : 0 < h) :
    Bad (N*(h*d)) (h*d) (h*x*(a+N*j)) ↔
    ∃ r : Int, -d < x*a+N*r ∧ x*a+N*r < d ∧ d ∣ x*j-r := by
  rw [Int.mul_left_comm N h d,Int.mul_assoc h x,scale _ _ _ _ pos,classes]

theorem fixed (N g x a j : Int) (pos : 0 < g) :
    Bad (N*g) g (g*x*(a+N*j)) ↔ N ∣ x*a := by
  have h := row_iff N g 1 x a j pos
  rw [Int.mul_one] at h
  rw [h]
  constructor
  · rintro ⟨r,l,u,_⟩
    refine ⟨-r,?_⟩
    rw [Int.mul_neg]
    omega
  · rintro ⟨k,hk⟩
    refine ⟨-k,?_⟩
    rw [Int.mul_neg]
    exact ⟨by omega,by omega,Int.one_dvd _⟩

theorem anchor (N g x a j k s : Int) (hs : s = 1 ∨ s = -1)
    (e : x*a=s+N*k) (h : 2 ≤ N) (pos : 0 < g) :
    g*x*(a+N*j) - N*g*(k+x*j) = g*s ∧ ¬Bad (N*g) g (g*x*(a+N*j)) := by
  constructor
  · rw [Int.mul_assoc g x,Int.mul_assoc N g (k+x*j),Int.mul_left_comm N g (k+x*j),
        ←Int.mul_sub,Int.mul_add x,Int.mul_left_comm x N j,Int.mul_add N,e]
    have m : s + N*k + N*(x*j) - (N*k + N*(x*j)) = s := by omega
    rw [m]
  · rw [fixed N g x a j pos]
    rintro ⟨t,ht⟩
    by_cases c : t ≤ k
    · have z := Int.mul_le_mul_of_nonneg_left c (show 0 ≤ N by omega)
      by_cases y : t = k
      · subst t
        omega
      · have z' := Int.mul_le_mul_of_nonneg_left (show t+1 ≤ k by omega) (show 0 ≤ N by omega)
        rw [Int.mul_add,Int.mul_one] at z'
        omega
    · have z := Int.mul_le_mul_of_nonneg_left (show k+1 ≤ t by omega) (show 0 ≤ N by omega)
      rw [Int.mul_add,Int.mul_one] at z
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

def prod : List Nat → Nat
  | [] => 1
  | x::xs => x * prod xs

theorem spare (sizes : List Nat) (hits : List (List Nat))
    (budget : (hits.map List.length).sum < (prod sizes)) :
    ∃ j < (prod sizes), ∀ row ∈ hits, j ∉ row := by
  apply Classical.byContradiction
  intro no
  have h : ∀ p < (prod sizes), p ∈ hits.flatMap id := by
    intro p hp
    apply Classical.byContradiction
    intro miss
    exact no ⟨p,hp,fun row hr hm => miss (List.mem_flatMap.mpr ⟨row,hr,hm⟩)⟩
  have r := count _ _ h
  rw [List.length_flatMap] at r
  exact Nat.not_lt_of_ge r budget

#print axioms fold
#print axioms scale
#print axioms phase
#print axioms classes
#print axioms row_iff
#print axioms fixed
#print axioms anchor
#print axioms count
#print axioms spare
end A00K38
