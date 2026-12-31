/- A00 | DOUBLE D2, integer arithmetic only. -/
import Double
namespace PT019.DoubleCore
open PT019.Double
set_option maxHeartbeats 3000000

-- Standard elementary definition by positive divisors.
def PrimeP (p : Nat) : Prop := 2 ≤ p ∧ ∀ d : Nat, d ∣ p → d = 1 ∨ d = p

theorem gcd_one {p j : Nat} (hp : PrimeP p) (hj : ¬p ∣ j) : Nat.gcd j p = 1 := by
  rcases hp.2 _ (Nat.gcd_dvd_right j p) with h|h
  · exact h
  · exact False.elim (hj (h ▸ Nat.gcd_dvd_left j p))

theorem gcd_pow {p j : Nat} (hp : PrimeP p) (hj : ¬ p ∣ j) (a : Nat) :
    Nat.gcd j (p^a) = 1 := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [Nat.pow_succ]
    apply Nat.eq_one_of_dvd_one
    have h := Nat.gcd_mul_dvd_mul_gcd j (p^a) p
    rw [ih, gcd_one hp hj, Nat.one_mul] at h
    exact h

theorem dvd_gcd_factor {q v x : Int} (h : q ∣ v*x) :
    q ∣ (Int.gcd v q : Int)*x := by
  rw [← Int.natAbs_dvd_natAbs, Int.natAbs_mul] at h
  rw [← Int.natAbs_dvd_natAbs,Int.natAbs_mul,Int.natAbs_ofNat,Int.gcd]
  have s := Nat.gcd_mul_dvd_mul_gcd q.natAbs v.natAbs x.natAbs
  rw [Nat.gcd_eq_left h,Nat.gcd_comm q.natAbs v.natAbs] at s
  exact Nat.dvd_trans s (Nat.mul_dvd_mul_left _ (Nat.gcd_dvd_right _ _))

theorem cancel_shift {p a d : Nat} {v j j' : Int} (hp : PrimeP p) (hd : 1 ≤ d)
    (hj : ¬ (p : Int) ∣ j') (h : (p : Int)^a ∣ v*(j' - (p : Int)^d*j)) :
    (p : Int)^a ∣ v := by
  have nd : ¬p ∣ (j' - (p : Int)^d*j).natAbs := by
    intro h0
    have h1 : (p : Int) ∣ j' - (p : Int)^d*j :=
      Int.dvd_natAbs.mp (Int.ofNat_dvd.mpr h0)
    have h2 : (p : Int) ∣ (p : Int)^d*j := by
      cases d with
      | zero => omega
      | succ b =>
        rw [← Int.natCast_pow, Nat.pow_succ, Int.natCast_mul]
        exact ⟨(p:Int)^b*j, by rw [Int.natCast_pow]; ac_rfl⟩
    exact hj (by have h3 := Int.dvd_add h1 h2; rwa [show j' - (p:Int)^d*j + (p:Int)^d*j = j' by omega] at h3)
  rw [Int.mul_comm] at h
  have h' := dvd_gcd_factor h
  rw [Int.gcd, ← Int.natCast_pow, Int.natAbs_ofNat, gcd_pow hp nd a] at h'
  rw [← Int.natCast_pow]
  simpa using h'

def ph (p : Nat) (μ E v : Int) (l : Nat × Nat) : Int :=
  v * ((p : Int)^l.1 * μ + (l.2 : Int) * E)

-- Comparison of two labels, including two labels in the same layer (z=1).
theorem compareHits {q n E z v j j' b : Int} (hq : 0 < q) (hE : 0 < E)
    (hz : 0 < z) (hn : (1+z)*q ≤ n)
    (h1 : Hit n (q*E) (v*(b+j*E)))
    (h2 : Hit n (q*E) (v*(z*b+j'*E))) :
    q ∣ v*(j'-z*j) := by
  obtain ⟨c,lc,rc⟩ := h1
  obtain ⟨d,ld,rd⟩ := h2
  let Y := v*(j'-z*j)-q*(d-z*c)
  have eq : n*(v*(z*b+j'*E)-q*E*d) - z*(n*(v*(b+j*E)-q*E*c)) = n*E*Y := by
    unfold Y
    simp only [Int.mul_add,Int.mul_sub]
    rw [show n*(v*(z*b))=z*(n*(v*b)) by ac_rfl,
        show n*(v*(j'*E))=n*E*(v*j') by ac_rfl,
        show n*(q*E*d)=n*E*(q*d) by ac_rfl,
        show z*(n*(v*(j*E)))=n*E*(v*(z*j)) by ac_rfl,
        show z*(n*(q*E*c))=n*E*(q*(z*c)) by ac_rfl]
    omega
  have zl := Int.mul_lt_mul_of_pos_left lc hz
  have zr := Int.mul_lt_mul_of_pos_left rc hz
  rw [Int.mul_neg] at zl
  have hb := Int.mul_le_mul_of_nonneg_right hn (by omega : 0 ≤ E)
  rw [Int.add_mul,Int.one_mul,Int.add_mul,Int.mul_assoc z q E] at hb
  have hn' : 0 < n := Int.lt_of_lt_of_le (Int.mul_pos (by omega : 0 < 1+z) hq) hn
  have hnE := Int.mul_pos hn' hE
  have hy : Y = 0 := by
    by_cases h : Y < 0
    · have w := Int.mul_le_mul_of_nonneg_left (show Y ≤ -1 by omega) (Int.le_of_lt hnE)
      rw [Int.mul_neg, Int.mul_one] at w
      omega
    by_cases h' : 0 < Y
    · have w := Int.mul_le_mul_of_nonneg_left (show 1 ≤ Y by omega) (Int.le_of_lt hnE)
      rw [Int.mul_one] at w
      omega
    omega
  exact ⟨d-z*c,by unfold Y at hy; omega⟩

theorem pos_pow {p : Nat} (hp : PrimeP p) (a : Nat) : (0:Int) < (p:Int)^a := by
  have h := hp.1
  have ht : 0 < p^a := Nat.pow_pos (by omega)
  rw [← Int.natCast_pow]
  omega

theorem same {p a : Nat} {n E μ v : Int} {l l' : Nat × Nat} (hp : PrimeP p) (hE : 0 < E)
    (hn : 2 * (p : Int) ^ a ≤ n) (hr : l'.1 = l.1)
    (h1 : Hit n ((p : Int) ^ a * E) (ph p μ E v l))
    (h2 : Hit n ((p : Int) ^ a * E) (ph p μ E v l')) :
    (p : Int) ^ a ∣ v * ((l'.2 : Int) - l.2) := by
  unfold ph at h1 h2
  rw [hr] at h2
  have h := compareHits (j := l.2) (j' := l'.2) (z := 1) (pos_pow hp a) hE
    (by omega) (by simpa using hn) h1 (by rw [Int.one_mul]; exact h2)
  simpa using h

theorem cross {p a d : Nat} {n E μ v : Int} {l l' : Nat × Nat} (hp : PrimeP p) (hE : 0 < E)
    (hd : 1 ≤ d) (hdl : l'.1 = l.1 + d)
    (hn : (1 + (p : Int) ^ d) * (p : Int) ^ a ≤ n) (hj' : ¬ p ∣ l'.2)
    (h1 : Hit n ((p : Int) ^ a * E) (ph p μ E v l))
    (h2 : Hit n ((p : Int) ^ a * E) (ph p μ E v l')) : (p : Int) ^ a ∣ v := by
  unfold ph at h1 h2
  have he : (p : Int)^l'.1 * μ = (p:Int)^d * ((p:Int)^l.1 * μ) := by
    rw [hdl, ← Int.natCast_pow, Nat.pow_add, Int.natCast_mul, Int.natCast_pow, Int.natCast_pow]
    ac_rfl
  rw [he] at h2
  exact cancel_shift (j := l.2) (j' := l'.2) hp hd (fun z => hj' (Int.ofNat_dvd.mp z))
    (compareHits (pos_pow hp a) hE (pos_pow hp d) hn h1 h2)

#print axioms same
#print axioms cross
end PT019.DoubleCore
