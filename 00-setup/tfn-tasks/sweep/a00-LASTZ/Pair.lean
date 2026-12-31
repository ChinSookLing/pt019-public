import Owners
namespace Cross
open ZBridge
variable {N d e j f w k a D : Nat}

-- The interval [a/D] stays outside the two largest concentric open arcs.
theorem between (pd : 0<d) (dn : d≤N) (en : e≤N) (left : j*D≤a*d) (right : a*e≤f*D)
    (outL : d*k=j*w → N*k*D+D≤N*a*w)
    (outR : e*k=f*w → N*a*w+D≤N*k*D)
    (hit : Arc N w k a D) : j*w<d*k ∧ e*k<f*w := by
  unfold Arc at hit
  constructor
  · rcases Nat.lt_trichotomy (j*w) (d*k) with h|h|h
    · exact h
    · have := outL h.symm; omega
    · have s := Nat.mul_le_mul_left (N*D) (show d*k+1≤j*w by omega)
      rw [Nat.mul_add,Nat.mul_one] at s
      have t := Nat.mul_le_mul_left (N*w) left
      have u := Nat.mul_lt_mul_of_pos_right hit.2 pd
      rw [Nat.add_mul] at u
      have b := Nat.mul_le_mul_right D dn
      simp only [Nat.mul_comm,Nat.mul_left_comm,Nat.mul_assoc] at s t u b
      omega
  · rcases Nat.lt_trichotomy (e*k) (f*w) with h|h|h
    · exact h
    · have := outR h; omega
    · have s := Nat.mul_le_mul_left (N*D) (show f*w+1≤e*k by omega)
      rw [Nat.mul_add,Nat.mul_one] at s
      have t := Nat.mul_le_mul_left (N*w) right
      have u := Nat.mul_lt_mul_of_pos_right hit.1 (show 0<e by
        by_cases z : e=0
        · simp [z] at h
        · omega)
      rw [Nat.add_mul] at u
      have b := Nat.mul_le_mul_right D en
      simp only [Nat.mul_comm,Nat.mul_left_comm,Nat.mul_assoc] at s t u b
      omega

theorem split (det : d*f=j*e+1) (l : j*w<d*k) (u : e*k<f*w) :
    w=(d*k-j*w)*e+(f*w-e*k)*d := by
  have x := congrArg (fun b => b*w) det
  dsimp at x
  rw [Nat.add_mul,Nat.one_mul] at x
  have y := Nat.mul_le_mul_right e (Nat.le_of_lt l)
  have z := Nat.mul_le_mul_right d (Nat.le_of_lt u)
  rw [Nat.mul_sub_right_distrib,Nat.mul_sub_right_distrib]
  simp only [Nat.mul_comm,Nat.mul_left_comm,Nat.mul_assoc] at x y z ⊢
  omega

theorem pair_high (det : d*f=j*e+1) (wide : N<d+e)
    (l : j*w<d*k) (u : e*k<f*w) : ¬Low N w k := by
  rintro ⟨q,b,g,_,h,_,rfl,rfl⟩
  rw [← Nat.mul_assoc,← Nat.mul_assoc] at l u
  have i := Nat.lt_of_mul_lt_mul_right l
  have m := Nat.lt_of_mul_lt_mul_right u
  have t := split det i m
  have x := Nat.mul_le_mul_right e (show 1≤d*b-j*q by omega)
  have y := Nat.mul_le_mul_right d (show 1≤f*q-e*b by omega)
  rw [Nat.one_mul] at x y
  omega

theorem pair_win {I : Type} {V : I → Nat} (pd : 0<d) (dn : d≤N) (en : e≤N)
    (det : d*f=j*e+1) (pa : 0<a) (ad : a<D) (left : j*D≤a*d) (right : a*e≤f*D)
    (outL : ∀ i k, d*k=j*V i → N*k*D+D≤N*a*V i)
    (outR : ∀ i k, e*k=f*V i → N*a*V i+D≤N*k*D)
    (absent : ∀ i r h, 0<r → 0<h → V i≠r*e+h*d) :
    Win N V := by
  refine ⟨a,D,pa,ad,fun i => (ok_iff_outside (by omega)).mpr ?_⟩
  intro k
  have no : ¬ Arc N (V i) k a D := by
    intro hit
    obtain ⟨l,u⟩ := between pd dn en left right (outL i k) (outR i k) hit
    exact absent i _ _ (Nat.sub_pos_of_lt l) (Nat.sub_pos_of_lt u) (split det l u)
  unfold Arc at no
  rw [Nat.add_mul,Nat.one_mul]
  omega

theorem seven : Win 7 (fun i : Fin 6 => [2,6,8,10,13,14][i.val]'(by simp)) := by
  refine ⟨3,11,by decide,by decide,?_⟩
  unfold ok
  decide
end Cross

namespace Cross
-- The three rational comparisons after clearing denominators.
theorem dense_case {d n f r : Nat} (enough : d ≤ 4096*f) (few : 200000*r≤n)
    (pos : 0<n*f) : 100*(48*(r*d)) < 99*(n*f) := by
  have a := Nat.mul_le_mul_left r enough
  rw [Nat.mul_left_comm] at a
  have b := Nat.mul_le_mul_right f few
  rw [Nat.mul_assoc] at b
  omega

theorem large_case {n r e j : Nat} (big : n ≤ 5400*(6*j+6*e))
    (tiny : 10000000*e ≤ n) (pos : 0<n) (few : 200000*r≤n) :
    100*(6*r) < 99*j := by omega

theorem sparse_case {x y z b : Nat} (low : 4096*x ≤ 6*b)
    (tail : 5400*y ≤ 90*b) (err : 480*z ≤ b) (pos : 0<b) :
    100*(48*(x+y+z)) < 99*b := by omega
end Cross
#print axioms Cross.between
#print axioms Cross.split
#print axioms Cross.pair_high
#print axioms Cross.pair_win
#print axioms Cross.seven
#print axioms Cross.dense_case
#print axioms Cross.large_case
#print axioms Cross.sparse_case
