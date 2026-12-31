import Cover
namespace Rise
open Chain Cross ZBridge
variable {N m x y w l : Nat} {V : Fin m → Nat}

theorem plus_two (yn : y≤N) (pw : 0<w)
    (small : 4*w≤9*N) (lim : w+1<3*y)
    (hit : Arc N w l (2*N+1) (2*N*y)) :
    w=y ∨ w+1=y ∨ w+1=2*y := by
  have a : N*l*(2*N*y)=N*((2*N)*(y*l)) := by
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  have b : N*(2*N+1)*w=N*(2*N*w+w) := by
    rw [Nat.mul_assoc,Nat.add_mul,Nat.one_mul]
  have c : 2*N*y=N*(2*y) := by
    simp only [Nat.mul_assoc,Nat.mul_comm,Nat.mul_left_comm]
  unfold Arc at hit
  rw [a,b,c,← Nat.mul_add,← Nat.mul_add] at hit
  have f := Nat.lt_of_mul_lt_mul_left hit.1
  have g := Nat.lt_of_mul_lt_mul_left hit.2
  have le : w≤y*l := by
    by_cases h : y*l<w
    · have s := Nat.mul_le_mul_left (2*N) (show y*l+1≤w by omega)
      rw [Nat.mul_add,Nat.mul_one] at s
      omega
    · omega
  have u : y*l≤w+2 := by
    by_cases h : w+3≤y*l
    · have s := Nat.mul_le_mul_left (2*N) h
      rw [Nat.mul_add,Nat.mul_comm _ 3] at s; omega
    · omega
  have two : y*l=w+2 → 4*N<w+2*y := by
    intro h
    rw [h,Nat.mul_add,Nat.mul_two] at f
    omega
  have zero : y*l=w → w<2*y := by
    intro h; rw [h] at g; omega
  have xl : y*l=y ∨ y*l=2*y ∨ 3*y≤y*l := by
    by_cases h : 3≤l
    · have s := Nat.mul_le_mul_left y h
      rw [Nat.mul_comm y 3] at s; omega
    · have z : l=0 ∨ l=1 ∨ l=2 := by omega
      rcases z with rfl|rfl|rfl
      · simp at le; omega
      · simp
      · rw [Nat.mul_two]; omega
  by_cases q : y*l=w+2
  · have := two q; omega
  · by_cases h : y*l=w
    · have := zero h; omega
    · omega

theorem even_step (yn : y≤N) (py : 1<y) (bad : ¬Found N V)
    (pv : Pos V) (cap : ∀ i, V i<3*y) (my : ¬Has V y) : Has V (2*y) := by
  obtain ⟨i,l,_,h⟩ := blocked bad (.unit y py yn) (by decide) py
  unfold Arc at h
  rw [Nat.mul_one,Nat.mul_assoc N l y] at h
  have q : V i=l*y := by
    rcases Nat.lt_trichotomy (V i) (l*y) with z|z|z
    · have a := Nat.mul_le_mul_left N (show V i+1≤l*y by omega)
      rw [Nat.mul_add,Nat.mul_one] at a; omega
    · exact z
    · have a := Nat.mul_le_mul_left N (show l*y+1≤V i by omega)
      rw [Nat.mul_add,Nat.mul_one] at a; omega
  have t := cap i
  have l3 : l<3 := Nat.lt_of_mul_lt_mul_right (q ▸ t : l*y<3*y)
  have ne : V i≠y := fun h => my ⟨i,h⟩
  have pi := pv i
  have z : l=0 ∨ l=1 ∨ l=2 := by omega
  rcases z with rfl|rfl|rfl
  · simp at q; omega
  · simp at q; omega
  · exact ⟨i,q⟩

theorem odd_step (yn : y≤N) (py : 1<y) (bad : ¬Found N V)
    (pv : Pos V) (small : ∀ i, 4*V i≤9*N) (cap : ∀ i, V i+1<3*y)
    (my : ¬Has V y) (mx : ¬Has V (y-1)) : Has V (2*y-1) := by
  have u := Nat.mul_le_mul_left (2*N) (show 2≤y by omega)
  rw [Nat.mul_two] at u
  obtain ⟨i,l,_,hit⟩ := blocked bad (.plus 2 y (Or.inl rfl) py yn) (by omega) (by omega)
  rcases plus_two yn (pv i) (small i) (cap i) hit with h|h|h
  · exact False.elim (my ⟨i,h⟩)
  · exact False.elim (mx ⟨i,by omega⟩)
  · exact ⟨i,by omega⟩
end Rise
#print axioms Rise.plus_two
#print axioms Rise.even_step
#print axioms Rise.odd_step
