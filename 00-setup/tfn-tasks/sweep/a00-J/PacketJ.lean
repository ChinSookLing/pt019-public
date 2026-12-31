-- Lean 4.16.0 core. Integer consequences after denominators are cleared.
-- No statement here formalizes the volume argument or the full classification.
namespace PacketJ

-- n stands for either N or N-1, P for n^h. h+1 is written as H.
theorem threshold (n k P w D H : Int)
    (h : H * (P * n) * k ≤ w * D) :
    (H * P) * (n * k) ≤ D * w := by
  rw [Int.mul_comm w D] at h
  rw [← Int.mul_assoc H P n, Int.mul_assoc (H*P) n k] at h
  exact h

-- Intercomparison for x in (0,a). D=N-2k, L=l/r in (10).
theorem slope (D w k l r n : Int)
    (bound : l * (D*w) < 2*k*r) (hn : 0 < n) :
    n * (l * (D*w)) < n * (2*k*r) :=
  Int.mul_lt_mul_of_pos_left bound hn

-- α = a/2, ε₀=1/(2N), m=N-1. Upper bound at the left endpoint
-- puts the displacement below 1-1/N, as needed for the integer case.
theorem window (a k N : Int) (ha : 0 < a) (hk : 1 ≤ k)
    (hw : a*(k+1) < 8*(N-1)) : a < 4*(N-1) := by
  have hh := Int.mul_le_mul_of_nonneg_left (show 2 ≤ k+1 by omega) (Int.le_of_lt ha)
  omega

-- Half-integer step, then the right endpoint of the SAME open band.
theorem half_lower (a N : Int) (h : 2*(N-2) < a) : 2*N-3 ≤ a := by omega

theorem right_end (N k a : Int) (hN : 5 ≤ N) (hk : 1 ≤ k)
    (lo : 2*N-3 ≤ a) (hi : a*(N+k) < 2*((N-1)*(N+2))) :
    k = 1 ∨ k = 2 := by
  have h := Int.mul_le_mul_of_nonneg_right lo (show 0 ≤ N+k by omega)
  by_cases e : 3 ≤ k
  · have m := Int.mul_le_mul_of_nonneg_left e (show 0 ≤ 2*N-3 by omega)
    rw [Int.mul_add (2*N-3) N k, Int.sub_mul (2*N) 3 N, Int.mul_assoc 2 N N] at h
    rw [Int.sub_mul N 1 (N+2), Int.one_mul, Int.mul_add N N 2] at hi
    omega
  · omega

theorem six (B : Int) (lo : 8 < B) (hi : 8*B < 80) : B = 9 := by omega

-- No test depends on an approximation to a real number.
theorem ceiling_examples : 3 * (10:Nat)^3 * 2 = 1000*(10-4) ∧
    3 * (9:Nat)^3 * 2 = 729*(10-4) := by decide

theorem equality_kept : 1501 > (100:Nat)*15 ∧ 1500 < (1501:Nat) := by decide

end PacketJ
#print axioms PacketJ.threshold
#print axioms PacketJ.slope
#print axioms PacketJ.window
#print axioms PacketJ.half_lower
#print axioms PacketJ.right_end
#print axioms PacketJ.six
#print axioms PacketJ.ceiling_examples
#print axioms PacketJ.equality_kept

namespace PacketJ
-- If u=U/D and t=U/(D+a*U), both signed residual numerators agree.
theorem residual (v a A U D : Int) :
    v*U-A*(D+a*U) = (v-a*A)*U-A*D := by
  rw [Int.mul_add, Int.sub_mul, Int.mul_comm a A, Int.mul_assoc A a U]
  omega

-- m=N-1. T=D+a*U, r is the absolute residual.
-- Both tests include the closed endpoint.  A negative signed residual
-- uses D-r, T-r in place of r and the preceding turn.
theorem return_both (m D T r : Int) (hm : 0 ≤ m) (hr : r ≤ D) (hD : D ≤ T)
    (h1 : D ≤ m*r) (h2 : m*r ≤ m*D-D) (h3 : T ≤ (m+1)*r) :
    D ≤ m*r ∧ D ≤ m*(D-r) ∧ T ≤ (m+1)*r ∧ T ≤ (m+1)*(T-r) := by
  have h := Int.mul_le_mul_of_nonneg_left hD hm
  rw [Int.mul_sub, Int.mul_sub, Int.add_mul m 1 T, Int.one_mul, Int.add_mul m 1 r, Int.one_mul]
  rw [Int.add_mul, Int.one_mul] at h3
  omega
end PacketJ
#print axioms PacketJ.residual
#print axioms PacketJ.return_both
