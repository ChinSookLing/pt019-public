-- PT-019. Lean 4.16.0 core. Integer implications only.
namespace Sift

theorem vanish (d z : Int) (hd : d ∣ z) (lo : -d < z) (hi : z < d) : z = 0 := by
  by_cases h : 0 < z
  · have := Int.le_of_dvd h hd
    omega
  by_cases k : 0 < -z
  · have := Int.le_of_dvd k (Int.dvd_neg.mpr hd)
    omega
  omega

-- w = b (N-a'), N = d+a,   r = -w*j mod d,  j*s=-1 mod d.
theorem residue (d a a' b r s j w N : Int)
    (hw : w = b*(N-a')) (hn : N = d+a)
    (h1 : d ∣ r+w*j) (h2 : d ∣ j*s+1) :
    d ∣ r*s-b*(a-a') := by
  obtain ⟨k,hk⟩ := h1
  obtain ⟨l,hl⟩ := h2
  have h3 : r*s-w=d*(k*s-w*l) := by
    have u := congrArg (fun z : Int => z*s) hk
    have v := congrArg (fun z : Int => w*z) hl
    simp only [Int.add_mul, Int.mul_add, Int.mul_one, Int.mul_assoc] at u v
    rw [Int.mul_sub d, ← Int.mul_assoc d k s, Int.mul_left_comm d w l]
    rw [Int.mul_assoc d k s]
    omega
  have h4 : w=d*b+b*(a-a') := by
    rw [hw, hn, Int.add_sub_assoc, Int.mul_add, Int.mul_comm b d]
  refine ⟨k*s-w*l+b, ?_⟩
  rw [Int.mul_add d]
  omega

-- D>0 a common denominator. 0 < X/D < b and |r-X/D|<1.
theorem hitRange (D X r b : Int) (hd : 0<D) (hx : 0<X) (hu : X < D*b)
    (hl : X-D < D*r) (hr : D*r < X+D) :
    0 ≤ r ∧ r ≤ b := by
  constructor
  · apply Classical.byContradiction
    intro h
    have t := Int.mul_le_mul_of_nonneg_left (show r ≤ -1 by omega) (show 0 ≤ D by omega)
    rw [Int.mul_neg, Int.mul_one] at t
    omega
  · apply Classical.byContradiction
    intro h
    have t := Int.mul_le_mul_of_nonneg_left (show b+1 ≤ r by omega) (show 0 ≤ D by omega)
    rw [Int.mul_add, Int.mul_one] at t
    omega

theorem unwrap (a a' b r s d : Int) (hd : d ∣ r*s-b*(a-a'))
    (ha : 0≤a) (ha' : 0≤a') (hb : 0<b) (hs : 0<s)
    (hr : 0≤r ∧ r≤b) (hlo : b*a<d) (hhi : b*(s+a')<d) :
    r*s=b*(a-a') := by
  have rs0 := Int.mul_nonneg hr.1 (show 0≤s by omega)
  have rs1 := Int.mul_le_mul_of_nonneg_right hr.2 (show 0≤s by omega)
  have ba := Int.mul_nonneg (show 0≤b by omega) ha
  have ba' := Int.mul_nonneg (show 0≤b by omega) ha'
  rw [Int.mul_add] at hhi
  rw [Int.mul_sub] at hd ⊢
  have h := vanish d _ hd (by omega) (by omega)
  omega

theorem smallBounds (a a' s b K U d : Int) (ha : a≤4*K) (ha' : a'≤4*K)
    (hs : s≤5*K) (hb : 0<b) (hU : b≤U) (hk : 0<K) (hd : 9*(U*K)<d) :
    b*a < d ∧ b*(s+a') < d := by
  have h := Int.mul_le_mul_of_nonneg_right hU (show 0≤K by omega)
  have h0 := Int.mul_nonneg (show 0≤b by omega) (show 0≤K by omega)
  have h1 := Int.mul_le_mul_of_nonneg_left ha (show 0≤b by omega)
  have h2 := Int.mul_le_mul_of_nonneg_left (show s+a'≤9*K by omega) (show 0≤b by omega)
  rw [Int.mul_left_comm b 4 K] at h1
  rw [Int.mul_left_comm b 9 K] at h2
  omega

theorem positiveDifference (a a' b r s : Int) (hne : a≠a')
    (hb : 0<b) (hs : 0<s) (hr : 0≤r) (eq : r*s=b*(a-a')) :
    0 < a-a' := by
  have nonneg := Int.mul_nonneg hr (show 0≤s by omega)
  by_cases h : a-a'<0
  · have := Int.mul_neg_of_pos_of_neg hb h
    omega
  omega

-- The common exclusion. The coprimality input is a Bezout identity.
theorem exclude (a a' b r s d K U X Y : Int)
    (ha : 0<a ∧ a≤4*K) (ha' : 0<a' ∧ a'≤4*K) (hne : a≠a')
    (hs : a<s ∧ s≤5*K) (hb : 0<b ∧ b≤U) (hk : 0<K) (hd : 9*(U*K)<d)
    (hr : 0≤r ∧ r≤b) (cop : X*s+Y*b=1) :
    ¬ d ∣ r*s-b*(a-a') := by
  intro dv
  have h := smallBounds a a' s b K U d ha.2 ha'.2 hs.2 hb.1 hb.2 hk hd
  have eq := unwrap a a' b r s d dv (by omega) (by omega) hb.1 (by omega) hr h.1 h.2
  have pos := positiveDifference a a' b r s hne hb.1 (by omega) hr.1 eq
  have div : s ∣ a-a' := by
    refine ⟨X*(a-a')+Y*r, ?_⟩
    have t := congrArg (fun z : Int => z*(a-a')) cop
    simp only [Int.add_mul, Int.one_mul, Int.mul_assoc] at t
    rw [← eq, Int.mul_comm r s] at t
    rw [Int.mul_add, Int.mul_left_comm s X, Int.mul_left_comm s Y]
    exact t.symm
  have := Int.le_of_dvd pos div
  omega

-- Prime band: if s divides b, write b=t*s. At lambda=1 put
-- Z = m*(a-a')-s, a nonzero integer. The scaled error bounds force t≤m.
theorem bandWeight (m t Z N P : Int) (ht : 0<t) (hn : 0<N)
    (hp : 0<P ∧ P<N) (hz : Z≠0)
    (hl : -(N*m)≤N*(t*Z)+P) (hr : N*(t*Z)+P≤N*m) :
    t≤m := by
  have nn := show 0≤N by omega
  by_cases h : 0<Z
  · have u := Int.mul_le_mul_of_nonneg_left (show 1≤Z by omega) (show 0≤t by omega)
    rw [Int.mul_one] at u
    have v := Int.mul_le_mul_of_nonneg_left u nn
    have w := Int.le_of_mul_le_mul_left (show N*t≤N*m by omega) hn
    exact w
  · have u := Int.mul_le_mul_of_nonneg_left (show Z≤ -1 by omega) (show 0≤t by omega)
    rw [Int.mul_neg, Int.mul_one] at u
    have v := Int.mul_le_mul_of_nonneg_left u nn
    rw [Int.mul_neg] at v
    have w := Int.lt_of_mul_lt_mul_left (show N*t < N*(m+1) by rw [Int.mul_add, Int.mul_one]; omega) nn
    omega

theorem bandStep (s m a a' t b : Int) (hs : 0<s) (hm : 0<m) (ha : 2≤a' ∧ a'<a)
    (ht : 1≤t ∧ t≤m) (eq : b=t*s) :
    2*s ≤ b*a' ∧ b*a' < s*(m*a) := by
  have h := Int.mul_le_mul_of_nonneg_right ht.1 (show 0≤s by omega)
  rw [Int.one_mul, ← eq] at h
  have l := Int.mul_le_mul_of_nonneg_right h (show 0≤a' by omega)
  have l' := Int.mul_le_mul_of_nonneg_left ha.1 (show 0≤s by omega)
  rw [Int.mul_comm s 2] at l'
  have u := Int.mul_le_mul_of_nonneg_right ht.2 (show 0≤s by omega)
  rw [← eq, Int.mul_comm m s] at u
  have w := Int.mul_le_mul_of_nonneg_right u (show 0≤a' by omega)
  have w' := Int.mul_lt_mul_of_pos_left ha.2 (show 0<s*m from Int.mul_pos hs hm)
  rw [← Int.mul_assoc s m a]
  omega

#print axioms vanish
#print axioms residue
#print axioms hitRange
#print axioms unwrap
#print axioms smallBounds
#print axioms positiveDifference
#print axioms exclude
#print axioms bandWeight
#print axioms bandStep
end Sift
