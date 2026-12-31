-- PT019 A00, supplementary integer implications only (Lean 4.16.0 core).
namespace ReviewH

-- If du=a/Q and d-du lie strictly in the same integer gap, its midpoint is d/2.
theorem mirror (Q a d j : Int) (pos : 0<Q)
    (h0 : j*Q < a) (h1 : a < (j+1)*Q)
    (h2 : j*Q < d*Q-a) (h3 : d*Q-a < (j+1)*Q) :
    d = 2*j+1 := by
  rw [Int.add_mul, Int.one_mul] at h1 h3
  have s : 2*j < d := by
    by_cases h : 2*j < d
    · exact h
    have g := Int.mul_le_mul_of_nonneg_right (show d ≤ 2*j by omega) (show 0 ≤ Q by omega)
    rw [Int.mul_assoc] at g
    omega
  have t : d < 2*(j+1) := by
    by_cases h : d < 2*(j+1)
    · exact h
    have g := Int.mul_le_mul_of_nonneg_right (show 2*(j+1) ≤ d by omega) (show 0 ≤ Q by omega)
    rw [Int.mul_assoc, Int.add_mul j 1 Q, Int.one_mul] at g
    omega
  omega

-- s=3c+d, 1<=s<=2, same d implies same c.
theorem merge_unique (c c' d : Int)
    (a : 1 ≤ 3*c+d) (b : 3*c+d ≤ 2) (a' : 1 ≤ 3*c'+d) (b' : 3*c'+d ≤ 2) :
    c = c' := by omega

-- H/(v+w) in [1/N, 1/(N-1)). The upper endpoint is excluded.
theorem strip (N H S : Int) :
   (S ≤ N*H ∧ (N-1)*H < S) ↔
   (1 ≤ S-(N-1)*H ∧ S-(N-1)*H ≤ H) := by
  rw [Int.sub_mul, Int.one_mul]
  omega

-- Sign and strictness after clearing denominators, with delta=(du-b)*D.
theorem charge (N Q S H delta : Int) (q : 0<Q) (n : 2 ≤ N)
    (child : S*Q ≤ (N-1)*(H*Q+delta))
    (loss : (N-1)*H < S) : 0 < delta := by
  have k := Int.mul_lt_mul_of_pos_right loss q
  rw [Int.mul_assoc] at k
  by_cases h : 0 < delta
  · exact h
  have p := Int.mul_le_mul_of_nonneg_left (show H*Q+delta ≤ H*Q by omega)
    (show 0 ≤ N-1 by omega)
  omega
end ReviewH
#print axioms ReviewH.mirror
#print axioms ReviewH.merge_unique
#print axioms ReviewH.strip
#print axioms ReviewH.charge
