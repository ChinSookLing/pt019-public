/- PT-019. Lean 4.16.0 core. Exact finite selections and local inequalities.
The helper pick is adapted from PT019Spec.PrimeLift.choose (DIRECTED). -/
namespace PT019.Cut
set_option maxHeartbeats 1500000
theorem pick {α : Type} (rows : List α) (S : List Nat) (bad : α → Nat → Prop)
    (nd : S.Nodup) (hs : rows.length < S.length)
    (unique : ∀ i ∈ rows, ∀ j ∈ S, ∀ k ∈ S, bad i j → bad i k → j=k) :
    ∃ k ∈ S, ∀ i ∈ rows, ¬bad i k := by
  induction rows generalizing S with
  | nil =>
    obtain ⟨k,hk⟩ := List.exists_mem_of_ne_nil S (List.ne_nil_of_length_pos hs)
    exact ⟨k,hk,by simp⟩
  | cons i rest ih =>
    rw [List.length_cons] at hs
    by_cases h : ∃ k ∈ S, bad i k
    · obtain ⟨k,hk,hb⟩ := h
      have hlen := List.length_erase_of_mem hk
      obtain ⟨j,hj,hg⟩ := ih (S.erase k) (nd.sublist (List.erase_sublist _ _)) (by omega)
        (fun a ha b hb c hc => unique a (List.mem_cons_of_mem _ ha) b (List.mem_of_mem_erase hb)
          c (List.mem_of_mem_erase hc))
      have hm := List.mem_of_mem_erase hj
      refine ⟨j,hm,?_⟩
      intro a ha
      rcases List.mem_cons.mp ha with rfl | ht
      · intro hn
        have he := unique a (List.mem_cons_self _ _) j hm k hk hn hb
        exact nd.not_mem_erase (he ▸ hj)
      · exact hg a ht
    · obtain ⟨j,hj,hg⟩ := ih S nd (by omega)
        (fun a ha => unique a (List.mem_cons_of_mem _ ha))
      refine ⟨j,hj,?_⟩
      intro a ha
      rcases List.mem_cons.mp ha with rfl | ht
      · exact fun hn => h ⟨j,hj,hn⟩
      · exact hg a ht


theorem twoSlots (n r k : Nat) (slow : List Nat) (cluster : List Int)
    (size : slow.length + r + k + 1 = n) (count : cluster.length = r)
    (dense : n ≤ 2*r) (_spare : 0 < k) :
    ∃ b : Nat, r < b ∧ b ≤ n-k ∧ n < 2*b ∧ b ∉ slow ∧
      ∀ j : Int, ∃ a : Nat, a < b ∧ ∀ v ∈ cluster, (v*j+(a:Int)) % (b:Int) ≠ 0 := by
  let S := List.range' (r+1) (slow.length+1)
  have len : slow.length < S.length := by simp [S]
  obtain ⟨b,hb,hs⟩ := pick slow S (fun i l => i=l)
    (List.nodup_range' _ _) len (by intro i hi x hx y hy h g; exact h.symm.trans g)
  have bounds := List.mem_range'.mp hb
  refine ⟨b, by omega, by omega, by omega, fun a => hs b a rfl, ?_⟩
  intro j
  have lb : cluster.length < (List.range b).length := by rw [List.length_range]; omega
  have unique : ∀ i ∈ cluster, ∀ x ∈ List.range b, ∀ y ∈ List.range b,
      (i*j+(x:Int)) % (b:Int) = 0 → (i*j+(y:Int)) % (b:Int) = 0 → x=y := by
    intro i hi x hx y hy e f
    have ex := List.mem_range.mp hx
    have ey := List.mem_range.mp hy
    have h (z : Nat) (hz : z < b) (g : (i*j+(z:Int)) % (b:Int) = 0) :
        (z:Int) = (-(i*j)) % (b:Int) := by
      have g' : (z:Int) % (b:Int) = (-(i*j)) % (b:Int) := by
        conv => lhs; arg 1; rw [show (z:Int) = i*j+z + -(i*j) by omega]
        rw [Int.add_emod, g, Int.zero_add, Int.emod_emod]
      rw [Int.emod_eq_of_lt (by omega) (by omega)] at g'
      exact g'
    have he := (h x ex e).trans (h y ey f).symm
    omega
  obtain ⟨a,ha,ok⟩ := pick cluster (List.range b)
    (fun i x => (i*j+(x:Int)) % (b:Int) = 0) (List.nodup_range _) lb unique
  exact ⟨a,List.mem_range.mp ha,ok⟩

-- D0 is a common denominator of the phases, scale a nonzero grid residue
-- by m and perturb numerator by x. Assumed drift margin is n*|x| < (n-b)*m.
theorem gapSafe {n b m z x : Int} (hn : 0 < n) (_hb : 0 < b)
    (hm : 0 < m) (hr : 1 ≤ z ∧ z < b)
    (he : -(n-b)*m < n*x ∧ n*x < (n-b)*m) :
    b*m < n*(z*m+x) ∧ n*(z*m+x) < (n-1)*(b*m) := by
  have hx := Int.mul_le_mul_of_nonneg_right hr.1 (Int.le_of_lt hm)
  have hy := Int.mul_le_mul_of_nonneg_right (show z ≤ b-1 by omega) (Int.le_of_lt hm)
  rw [Int.one_mul] at hx
  rw [Int.sub_mul,Int.one_mul] at hy
  have a := Int.mul_le_mul_of_nonneg_left hx (Int.le_of_lt hn)
  have c := Int.mul_le_mul_of_nonneg_left hy (Int.le_of_lt hn)
  rw [Int.mul_sub] at c
  rw [Int.neg_mul,Int.sub_mul] at he
  rw [Int.mul_add, Int.sub_mul,Int.one_mul,← Int.mul_assoc n b m]
  rw [← Int.mul_assoc n b m] at c
  omega

-- If the old phase is z/d and the step is w/d > 1/n,
-- move right in the first half, left in the second.
theorem oneExtra {n d z w : Int} (hn : 0 < n) (_hd : 0 < d) (hz : 0 ≤ z ∧ z ≤ d)
    (hw : d < n*w ∧ 2*(n*w)+2*d < n*d) :
    let u := if 2*z ≤ d then z+w else z-w
    d < n*u ∧ n*u < n*d-d := by
  have a := Int.mul_le_mul_of_nonneg_left hz.1 (Int.le_of_lt hn)
  have b := Int.mul_le_mul_of_nonneg_left hz.2 (Int.le_of_lt hn)
  rw [Int.mul_zero] at a
  dsimp
  split
  next h =>
    have t := Int.mul_le_mul_of_nonneg_left h (Int.le_of_lt hn)
    rw [Int.mul_left_comm n 2 z] at t
    rw [Int.mul_add]; omega
  next h =>
    have t := Int.mul_le_mul_of_nonneg_left (show d ≤ 2*z by omega) (Int.le_of_lt hn)
    rw [Int.mul_left_comm n 2 z] at t
    rw [Int.mul_sub]; omega

-- The k-fold cost 4kc < 1 with c = 1/n + 1/M.
theorem smallCost {n k M : Nat} (hn : 4*k < n) (hm : 16*n*n ≤ M) :
    4*k*(M+n) < n*M := by
  have a := Nat.mul_le_mul_right M (show 4*k+1 ≤ n by omega)
  have b := Nat.mul_le_mul_right n (show 4*k+1 ≤ 16*n by omega)
  rw [Nat.add_mul, Nat.one_mul] at a b
  rw [Nat.mul_add]
  have h : 0 < n := by omega
  omega

-- Interval subdivided into floor(L) full periods and a final remainder.
theorem periodicCost {p q d e k : Nat} (h : 1 ≤ p) (hs : 4*k*d < e)
    (hq : p*e ≤ q) :
    k*(2*d)*(p+1) < q := by
  have a := Nat.mul_lt_mul_of_pos_right hs h
  have b := Nat.mul_le_mul_left (k*(2*d)) (show p+1 ≤ 2*p by omega)
  rw [Nat.mul_comm e p] at a
  have t : k*(2*d)*(2*p) = 4*k*d*p := by
    rw [Nat.mul_left_comm k 2 d,←Nat.mul_assoc _ 2 p,
      Nat.mul_comm (2*(k*d)) 2,←Nat.mul_assoc 2 2, ←Nat.mul_assoc 4 k d]
  omega

-- Fraction estimate for at most 9/20 of the rows; q denotes a common scale.
theorem cutGap {q x y z : Nat} (a : 200*x ≤ q)
    (b : 100*y ≥ 97*(q-x)) (c : 40*z ≤ 37*q) (h : 0 < q) :
    25*z+q < 25*y := by omega

-- Normalized moment comparison for 4k < n, e = error mass.
theorem momentGap {q k e : Nat} (a : (4*k+1)*e < q) :
    4*k*q < (4*k+1)*(q-e) := by
  have he : e ≤ q := by
    have b := Nat.mul_le_mul_right e (show 1 ≤ 4*k+1 by omega)
    omega
  have ee := congrArg (fun x => (4*k+1)*x) (Nat.sub_add_cancel he)
  dsimp at ee
  rw [Nat.mul_add, Nat.add_mul (4*k) 1 q, Nat.one_mul] at ee
  omega

-- AP orientation: all successive cyclic gaps are strictly positive.
theorem gaps {b u m z : Int} (h : 0 < b) (hu : b < 2*u ∧ u < b)
    (_hm : 0 < m) (hz : 0 < z ∧ b*z ≤ 2*m) :
    0 < m + (u-b)*z ∧ m < m+u*z := by
  have a := Int.mul_lt_mul_of_pos_right hu.1 hz.1
  rw [Int.mul_assoc] at a
  have p := Int.mul_pos (show 0 < u by omega) hz.1
  rw [Int.sub_mul]
  omega

theorem covered {b : Nat} (h : 8 ≤ b) :
    (b+3)*(b-1)+3*(b+1) < 2*b*(b-1) := by
  have c := Nat.mul_le_mul_right (b-1) h
  rw [Nat.add_mul,Nat.mul_assoc 2] 
  omega

-- An exceptional row of order d > k forbids strictly less than
-- 1/k of the shifts. z is the number of forbidden points on its grid.
theorem gridCost {n k d z : Nat} (h : 4*k < n) (hd : k < d)
    (hz : n*(z-1) ≤ 2*d) : k*z < d := by
  by_cases hv : z ≤ 1
  · have e := Nat.mul_le_mul_left k hv
    omega
  have e := Nat.mul_le_mul_left k (show z ≤ 2*(z-1) by omega)
  have a := Nat.mul_lt_mul_of_pos_right h (show 0 < z-1 by omega)
  rw [Nat.mul_assoc 4] at a
  rw [←Nat.mul_assoc k, Nat.mul_comm k 2, Nat.mul_assoc 2] at e
  omega

-- If a step reduces the gcd by a factor d < k, propagate the bound.
theorem gcdStep {k d y r : Nat} (hd : d < k) (hy : y ≤ 2*r) :
    d*y ≤ 2*((k-1)*r) := by
  calc
    d*y ≤ (k-1)*(2*r) := Nat.mul_le_mul (by omega) hy
    _ = _ := Nat.mul_left_comm _ _ _

#print axioms gridCost
#print axioms gcdStep

#print axioms pick
#print axioms twoSlots
#print axioms gapSafe
#print axioms oneExtra
#print axioms smallCost
#print axioms periodicCost
#print axioms cutGap
#print axioms momentGap
#print axioms gaps
#print axioms covered
end PT019.Cut
