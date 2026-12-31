-- PT-019 5E-2. Local integer inequalities, Lean core only.
namespace Change
-- k/D is the peak value in [1/N,1/(N-1)). D <= 4N-1.
theorem window (N D k : Int) (hn : 12 ≤ N) (hd : 1 ≤ D)
    (hi : D ≤ 4*N-1) (ha : D ≤ N*k) (hb : (N-1)*k < D) :
    1 ≤ k ∧ k ≤ 4 ∧ 1 ≤ D-(N-1)*k ∧ D-(N-1)*k ≤ 3 ∧
    (D = N ∨ 2*N-1 ≤ D) := by
  have hh : 1 ≤ k := by
    apply Decidable.byContradiction
    intro h
    have a := Int.mul_le_mul_of_nonneg_left (show k ≤ 0 by omega) (show 0 ≤ N by omega)
    omega
  have hh' : k ≤ 4 := by
    apply Decidable.byContradiction
    intro h
    have a := Int.mul_le_mul_of_nonneg_left (show 5 ≤ k by omega) (show 0 ≤ N-1 by omega)
    rw [Int.sub_mul,Int.one_mul] at hb a
    rw [Int.mul_comm N 5, Int.sub_mul, Int.one_mul] at a
    omega
  rw [Int.sub_mul,Int.one_mul] at hb ⊢
  have bound : k = 4 → D-N*k+k ≤ 3 := by
    intro h
    subst k
    rw [Int.mul_comm N 4]
    omega
  have alt : k=1 ∨ 2 ≤ k := by omega
  have low : D=N ∨ 2*N-1 ≤ D := by
    cases alt with
    | inl e =>
      subst k
      rw [Int.mul_one] at ha hb
      omega
    | inr e =>
      have a := Int.mul_le_mul_of_nonneg_left e (show 0 ≤ N-1 by omega)
      rw [Int.sub_mul,Int.one_mul,Int.mul_comm N 2, Int.sub_mul, Int.one_mul] at a
      omega
  have b : D-N*k+k ≤ 3 := by
    by_cases e : k = 4
    · exact bound e
    · omega
  omega

theorem tied (N D v w : Int) (hd : 2*N-1 ≤ D)
    (hv : 1 ≤ v) (hw : w ≤ 2*N) (he : D ≤ w-v) :
    D=2*N-1 ∧ v=1 ∧ w=2*N := by omega

theorem opposite (N D w v : Int) (hd : 2*N-1 ≤ D)
    (hs : D ≤ v+w) (hw : v ≤ w) : N ≤ w := by omega

theorem margin (N l w c : Int) (hn : 12 ≤ N) (hl : l ≤ 3)
    (hw : N ≤ w) (hc : 0 < c) (hb : c ≤ 2*N) :
    l*(w+c) < (N-1)*w := by
  have a := Int.mul_le_mul_of_nonneg_right hl (show 0 ≤ w+c by omega)
  have b := Int.mul_le_mul_of_nonneg_right hn (show 0 ≤ w by omega)
  rw [Int.sub_mul, Int.one_mul]
  omega

theorem duplicate (N c : Int) (hn : 12 ≤ N) (hc : c ≤ 2*N) :
    c < 2*(N-1)+3 ∧ c < 3*(N-1) := by omega

-- Endpoint blocker inequalities after clearing positive denominators.
theorem blocks (N b y : Int) (hy : 2*(N-b)<y) : 2*N-y < 2*b := by omega

theorem inside (N r y : Int) (hn : 12 ≤ N) (hr : 3*r < N) (hy : 2*r+1 ≤ y) :
    N*(2*r-2) < (N-1)*y := by
  have a := Int.mul_le_mul_of_nonneg_left hy (show 0 ≤ N-1 by omega)
  rw [Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_one, Int.sub_mul, Int.one_mul] at a
  rw [Int.mul_sub, Int.mul_comm N 2, Int.sub_mul, Int.one_mul]
  omega
end Change
#print axioms Change.window
#print axioms Change.tied
#print axioms Change.opposite
#print axioms Change.margin
#print axioms Change.duplicate
#print axioms Change.blocks
#print axioms Change.inside
