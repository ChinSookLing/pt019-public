-- PT-019 SWEEP-JUMP. Lean 4.16.0, core only.
-- Local facts. The finite sets, the density estimate and the circle are on paper.
namespace Jump
def bad (N q r : Int) : Prop := N * r < q ∨ N * (q-r) < q

theorem radius (N q r j : Int) (hn : 0 < N) (hb : bad N q r)
    (hq : q ≤ N*j) : r < j ∨ q-r < j := by
  unfold bad at hb
  by_cases a : r < j
  · exact Or.inl a
  by_cases b : q-r < j
  · exact Or.inr b
  have h := Int.mul_le_mul_of_nonneg_left (show j ≤ r by omega) (show 0 ≤ N by omega)
  have k := Int.mul_le_mul_of_nonneg_left (show j ≤ q-r by omega) (show 0 ≤ N by omega)
  omega

theorem weakRadius (N q r j : Int) (hn : 0 < N) (hb : N * r ≤ q ∨ N * (q-r) ≤ q)
    (hq : q < N*j) : r < j ∨ q-r < j := by
  by_cases a : r < j
  · exact Or.inl a
  by_cases b : q-r < j
  · exact Or.inr b
  have h := Int.mul_le_mul_of_nonneg_left (show j ≤ r by omega) (show 0 ≤ N by omega)
  have k := Int.mul_le_mul_of_nonneg_left (show j ≤ q-r by omega) (show 0 ≤ N by omega)
  omega

theorem wrap (v q : Int) (hv : 1 ≤ v) (h : v < 2*q) :
    v = v % q ∨ v = v % q + q := by
  by_cases t : v < q
  · exact Or.inl (Int.emod_eq_of_lt (by omega) t).symm
  have eq : (v-q)%q = v-q := Int.emod_eq_of_lt (by omega) (by omega)
  have f : v%q = (v-q)%q := by
    have g : (v-q+q)%q = (v-q)%q := Int.add_emod_self
    rw [Int.sub_add_cancel] at g
    exact g
  omega

-- ±1 after undoing multiplication by the unit, 0 included.
def hit (v q s : Int) : Prop := v%q=0 ∨ v%q=s ∨ v%q=q-s

theorem three (N q s v : Int) (hq : N < q) (hs : 0 < s) (ht : s < q)
    (hv : 1 ≤ v) (hu : v ≤ 2*N) (hr : hit v q s)
    (he : 2*N < q+s) (hf : 2*N < 2*q-s) : v=q ∨ v=s ∨ v=q-s := by
  have h := wrap v q hv (by omega)
  unfold hit at hr
  omega

-- ±1, ±2 after undoing the unit in the pair b,d, with s=d-b missing.
theorem edge (N b d v : Int) (hb : N < b) (hd : b < d) (hv : 1 ≤ v)
    (hu : v ≤ 2*N) (hs : v ≠ d-b)
    (hr : hit v (b+d) b ∨ hit v (b+d) (d-b)) : v=b ∨ v=d := by
  have h : v%(b+d) = v := Int.emod_eq_of_lt (by omega) (by omega)
  unfold hit at hr
  omega

theorem label (N s e : Int) (hn : 12 ≤ N) (lo : N < 2*s)
    (hi : 3*s < 2*N) (even : s%2=0) (he : e=1 ∨ e= -1) :
    3*N < 2*(3*s+e) ∧ 3*s+e < 2*N ∧ N ≤ 2*s+e ∧
    2*(2*s+e) < 3*N ∧ 2*N < (3*s+e)+s ∧ 2*N < 2*(3*s+e)-s ∧
    (3*s+e)%2=1 ∧ (2*s+e)%2=1 ∧ (3*s+e)%3 ≠ 0 := by
  omega

theorem disjoint (s t e f : Int) (ha : s%2=0) (hb : t%2=0)
    (he : e=1 ∨ e= -1) (hf : f=1 ∨ f= -1)
    (same : 2*s+e=2*t+f ∨ 3*s+e=3*t+f) : s=t ∧ e=f := by
  omega

theorem charge (a D H W F n : Int) 
    (size : H+n ≤ a+D) (covered : D ≤ H-W+F)
    (cost : 2*F-n ≤ W) : F ≤ a ∧ W+n ≤ 2*a := by
  omega

theorem middle (N s d u w : Int) (hs : 0 < s) (ha : 5*s<N)
    (low : 4*N+s < 3*d) (up : 2*d+s < 3*N)
    (xu : 2*u=d-s) (xw : 2*w=d+s) :
    N < d-s ∧ d+s < 2*N ∧ 2*d < 3*N ∧ N < 2*u ∧ N < 2*w ∧
    u < w ∧ w < N ∧ d=u+w ∧ 2*N < d+u ∧ 2*N < 2*d-u := by
  omega

theorem tail (N s d u w : Int) (hs : 0 < s) (ha : 2*s ≤ N)
    (low : 2*N-s < d) (up : d < 2*N)
    (xu : 2*u=d-s) (xw : 2*w=d+s) (res : (d+s)%4 = 2) :
    3*N < 2*d ∧ N < d-s ∧ 2*N < d+s ∧ 2*N < 2*d-s ∧
    N < 2*u ∧ u < N ∧ d=u+w ∧ 2*N < d+u ∧ 2*N < 2*d-u ∧
    N < w ∧ 4*w ≤ 5*N ∧ w%2 = 1 := by
  omega

-- A separate arithmetic budget, conditional on the moment estimate in the text.
theorem mix (R W A N s : Int) (hm : N-5*s ≤ 36*W*R+36*A*R)
    (ht : s ≤ 12*W*R+12*A*R) : N ≤ 96*W*R+96*A*R := by
  have a : N-5*s ≤ 36*(W*R)+36*(A*R) := by
    simpa only [Int.mul_assoc] using hm
  have b : s ≤ 12*(W*R)+12*(A*R) := by
    simpa only [Int.mul_assoc] using ht
  have c : N ≤ 96*(W*R)+96*(A*R) := by omega
  simpa only [Int.mul_assoc] using c

end Jump

#print axioms Jump.radius
#print axioms Jump.weakRadius
#print axioms Jump.wrap
#print axioms Jump.three
#print axioms Jump.edge
#print axioms Jump.label
#print axioms Jump.disjoint
#print axioms Jump.charge
#print axioms Jump.middle
#print axioms Jump.tail
#print axioms Jump.mix
