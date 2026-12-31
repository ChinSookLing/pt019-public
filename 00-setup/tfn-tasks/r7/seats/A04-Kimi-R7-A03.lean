import Slices

namespace PT019Spec.R6Slice

theorem projectionSweep_of_dual_radius
    {L U Z g X D R j : Int}
    (hg : 0 < g) (hD : 0 < D)
    (hdual : Z = g * j)
    (houter : L ≤ Z ∧ Z ≤ U)
    (hrad : -(R * D) < D * j - X ∧ D * j - X < R * D) :
    let c := X / D
    let lo := max (-((-L) / g)) (c - R - 1)
    let hi := min (U / g) (c + R + 1)
    lo ≤ j ∧ j ≤ hi ∧ ∃ i, 0 ≤ i ∧ i ≤ 2 * (hi - lo) ∧
      pick (mid lo hi c) i = j := by
  apply projectionSweep hg hD
  · subst hdual; exact houter
  · have h := hrad
    rw [Int.mul_comm R D] at h
    constructor
    · rw [Int.sub_mul, Int.mul_comm j D, Int.mul_comm R D] 
      omega
    · rw [Int.add_mul, Int.mul_comm j D, Int.mul_comm R D] 
      omega

end PT019Spec.R6Slice
#print axioms PT019Spec.R6Slice.projectionSweep_of_dual_radius
