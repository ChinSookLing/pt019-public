/- PT-019 LOCK. Lean 4.16 core. The analytic loss inequality is an input.
   P is 125*n times the lower envelope of the possible products.
   x r represents floor (500*n*Z_r), with 0 <= r <= n. -/
namespace PT019.Lock

def P (n r : Nat) :=
  max (125*n-250*r) (max (45*n-50*r) (13*n-10*r))

theorem first (n : Nat) : P n 0 = 125*n := by
  unfold P; omega

theorem last {n r : Nat} (hr : r ≤ n) : 3*n ≤ P n r := by
  unfold P; omega

-- If the affine inequality holds at both endpoints, it holds in between.
theorem line {n r k a c : Nat} (cap : 5*k ≤ 2*n)
    (left : a*n ≤ P n r + c*r)
    (right : 5*(a*n) ≤ P n r + 5*(c*r)+2*(c*n)) :
    n*(a*n-c*(r+k)) ≤ (n-2*k)*P n r := by
  have kn : 2*k ≤ n := by omega
  have x := Nat.mul_le_mul_left (2*n-5*k) left
  have y := Nat.mul_le_mul_left k right
  have l := Nat.add_le_add x y
  rw [Nat.mul_sub_right_distrib, Nat.mul_sub_right_distrib] at l
  have l1 := Nat.mul_le_mul_right (a*n) cap
  have l2 := Nat.mul_le_mul_right (P n r + c*r) cap
  simp only [Nat.mul_add, Nat.mul_assoc] at l l1 l2
  rw [show k*(5*(a*n)) = 5*(k*(a*n)) by ac_rfl,
      show k*(5*(c*r)) = 5*(k*(c*r)) by ac_rfl,
      show k*(2*(c*n)) = 2*(n*(c*k)) by ac_rfl] at l
  rw [Nat.mul_sub_left_distrib, Nat.mul_add, Nat.mul_add, Nat.mul_sub_right_distrib]
  have h := Nat.mul_le_mul_right (P n r) kn
  simp only [Nat.mul_assoc] at h ⊢
  omega

theorem stepP {n r k : Nat} (cap : 5*k ≤ 2*n) :
    n * P n (r+k) ≤ (n-2*k)*P n r := by
  have a := line (r:=r) (a:=125) (c:=250) cap
       (by unfold P; omega) (by unfold P; omega)
  have b := line (r:=r) (a:=45) (c:=50) cap
       (by unfold P; omega) (by unfold P; omega)
  have c := line (r:=r) (a:=13) (c:=10) cap
       (by unfold P; omega) (by unfold P; omega)
  unfold P at *
  rcases Nat.le_total (125*n-250*(r+k)) (max (45*n-50*(r+k)) (13*n-10*(r+k))) with h | h
  · rw [Nat.max_eq_right h]
    rcases Nat.le_total (45*n-50*(r+k)) (13*n-10*(r+k)) with g | g
    · rw [Nat.max_eq_right g]; exact c
    · rw [Nat.max_eq_left g]; exact b
  · rw [Nat.max_eq_left h]; exact a

theorem stepX {n r k x y : Nat} (cap : 5*k ≤ 2*n)
    (lower : 4*P n r ≤ x+r)
    (cost : (n-2*k)*(x+r) < n*(y+(r+k)+1)) :
    4*P n (r+k) ≤ y+(r+k) := by
  have q := Nat.mul_le_mul_left 4 (stepP (r:=r) cap)
  rw [show 4*(n*P n (r+k)) = n*(4*P n (r+k)) by ac_rfl,
      show 4*((n-2*k)*P n r) = (n-2*k)*(4*P n r) by ac_rfl] at q
  have m := Nat.lt_of_le_of_lt (Nat.le_trans q (Nat.mul_le_mul_left _ lower)) cost
  have h := Nat.lt_of_mul_lt_mul_left m
  omega

theorem chain (x r k : Nat → Nat) (n m : Nat)
    (init : r 0 = 0 ∧ x 0 = 500*n)
    (size : r m ≤ n)
    (grow : ∀ i, i < m → r (i+1) = r i + k i)
    (cap : ∀ i, i < m → 5*k i ≤ 2*n)
    (cost : ∀ i, i < m →
      (n-2*k i)*(x i+r i) < n*(x (i+1)+r (i+1)+1)) :
    11*n ≤ x m := by
  have go : ∀ i, i ≤ m → 4*P n (r i) ≤ x i+r i := by
    intro i
    induction i with
    | zero => rw [init.1,init.2,first]; omega
    | succ i prev =>
      intro hi
      have hi' : i < m := hi
      have s := cost i hi'
      rw [grow i hi'] at s ⊢
      exact stepX (cap i hi') (prev (by omega)) s
  have p := go m (by omega)
  have t := last size
  omega

theorem leftover {n x : Nat} (hn : 0 < n) (mass : 11*n ≤ x) :
    175*n+30*n+15*n ≤ 20*x ∧ 175*n+30*n < 20*x := by omega

#print axioms first
#print axioms last
#print axioms line
#print axioms stepP
#print axioms stepX
#print axioms chain
#print axioms leftover
-- A convenient ordered minor certificate: at column j no row with i<j
-- contributes; once later coefficients vanish, the diagonal decides row j.
def accum (a : Nat → Int) (H : Nat → Nat → Int) (j : Nat) : Nat → Int
  | 0 => 0
  | m+1 => accum a H j m + a m*H m j

theorem termsZero (a : Nat → Int) (H : Nat → Nat → Int) (j m : Nat)
    (z : ∀ i, i < m → i ≠ j → a i*H i j = 0) :
    accum a H j m = if j < m then a j*H j j else 0 := by
  induction m with
  | zero => simp [accum]
  | succ m ih =>
    have prev := ih (fun i hi => z i (by omega))
    rw [accum, prev]
    by_cases h : m = j
    · subst m; simp
    · rw [z m (by omega) h, Int.add_zero]
      have eq : j < m+1 ↔ j < m := by omega
      simp only [eq]

theorem triangular (a : Nat → Int) (H : Nat → Nat → Int) (m : Nat)
    (diag : ∀ i, i < m → H i i ≠ 0)
    (upper : ∀ i j, i < j → j < m → H i j = 0)
    (zero : ∀ j, j < m → accum a H j m = 0) :
    ∀ i, i < m → a i = 0 := by
  have go : ∀ d i, i < m → i+d ≥ m → a i = 0 := by
    intro d
    induction d with
    | zero => intro i hi hh; omega
    | succ d ih =>
      intro i hi hh
      have t := termsZero a H i m (by
        intro q hq ne
        by_cases l : q < i
        · rw [upper q i l hi, Int.mul_zero]
        · rw [ih q hq (by omega), Int.zero_mul])
      rw [zero i hi, if_pos hi] at t
      exact (Int.mul_eq_zero.mp t.symm).resolve_right (diag i hi)
  intro i hi
  exact go m i hi (by omega)

-- Separation at one digit. q exceeds the coefficient size. A nonzero
-- multiple cannot be canceled by the remainder.
theorem separate {q r a z : Int} (hq : 0 < q)
    (small : -q < r ∧ r < q) (eq : r + q*a = 0)
    (hz : z = r) : z = 0 ∧ a = 0 := by
  subst z
  by_cases hp : 0 < a
  · have w := Int.mul_le_mul_of_nonneg_left (show 1 ≤ a by omega) (show 0 ≤ q by omega)
    rw [Int.mul_one] at w
    omega
  by_cases hn : a < 0
  · have w := Int.mul_le_mul_of_nonneg_left (show a ≤ -1 by omega) (show 0 ≤ q by omega)
    rw [Int.mul_neg, Int.mul_one] at w
    omega
  have h : a = 0 := by omega
  rw [h, Int.mul_zero] at eq
  omega

theorem localBand {N b : Nat} (h : 2*b < N) (hb : 0 < b) :
    0 < N - 2*b ∧ 2*(N-b) > N := by omega

#print axioms termsZero
#print axioms triangular
#print axioms separate
#print axioms localBand
-- A row residue before drift is x in a common denominator D.
-- Its trajectories are x+e*u, 0<u<L, with threshold c.
theorem oriented {D c x e u L : Int} (hc : 0 < c) (hu : 0 < u) (hl : u < L)
    (left : c ≤ x ∧ c ≤ x + e*L)
    (right : x+c ≤ D ∧ x+e*L+c ≤ D) :
    c ≤ (x+e*u)%D ∧ (x+e*u)%D+c ≤ D := by
  have a : c ≤ x+e*u ∧ x+e*u+c ≤ D := by
    by_cases sign : 0 ≤ e
    · have low := Int.mul_nonneg sign (Int.le_of_lt hu)
      have high := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hl) sign
      omega
    · have low := Int.mul_nonneg (show 0 ≤ -e by omega) (Int.le_of_lt hu)
      have high := Int.mul_le_mul_of_nonneg_left (Int.le_of_lt hl) (show 0 ≤ -e by omega)
      rw [Int.neg_mul] at low
      rw [Int.neg_mul,Int.neg_mul] at high
      omega
  rw [Int.emod_eq_of_lt (by omega) (by omega)]
  exact a

-- If s codes q*P*t0-k as s/d then floor(s/d)+1 is the next grid step.
theorem nextGrid {s d : Int} (hd : 0 < d) :
    s < d*(s/d+1) ∧ d*(s/d+1) ≤ s+d := by
  have r := Int.emod_nonneg s (show d ≠ 0 by omega)
  have r' := Int.emod_lt_of_pos s hd
  have a := Int.emod_add_ediv s d
  rw [Int.mul_add,Int.mul_one]
  omega

theorem thinBound {n : Nat} (hn : 4096 ≤ n) :
    42*5*n*17000+4*256*9 < 4*256*(n*n) := by
  have h := Nat.mul_le_mul_right n hn
  omega

#print axioms oriented
#print axioms nextGrid
#print axioms thinBound
end PT019.Lock
