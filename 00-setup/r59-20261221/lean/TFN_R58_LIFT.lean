/-
PT-019 TF-N · R58 conditional lift lemma + R59 counterexample finite facts
A03 Hesper · 2026-12-21 (+08)
Status: Lean-checked (formal check only; PROOF status is ruled by A00 alone).

Source: R58-E §2 (eqs. (2)–(4)) and A00 R58-RULING (PROOF of R58 (1)–(5));
R59-E (certificate idx 145: V=(1,4,5,6,7,11), D=18, N=7, Z={1,4,5,6,7}, C=6, u*=13/36).

Integer/rational form, no reals.
  * child time u with D*u = k + λ, 0 < λ < 1;
  * child-safe for row z (threshold 1/C):  ∀ j : ℤ, 1 ≤ C * |z*u - j|   (over ℚ);
  * blocked lattice points: P = r*k - D*m, Q = s*(k+1) - D*n, |P| ≤ H_r, |Q| ≤ H_s;
  * N*H_z < D  (from H_z = g_z ⌊(D-1)/(N g_z)⌋);
  * ⌈(r+s)/(C g)⌉ written as (r+s+C*g-1)/(C*g) (Int division, positive operands).
-/
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Int.GCD
import Mathlib.Algebra.Order.Ring.Abs
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace TFN.R58

/-- (4) middle identity: the λ-free combination. -/
theorem lam_cancel (r s D k m n P Q : ℤ)
    (hP : P = r * k - D * m) (hQ : Q = s * (k + 1) - D * n) :
    s * P - r * Q + r * s = D * (r * n - s * m) := by
  subst hP; subst hQ; ring

/-- Sign step for the left row r (eq. (3), first half):
child-safe at r relative to the integer m forces the positive side. -/
theorem side_r (N D C r k m P H : ℤ) (lam u : ℚ)
    (hC : 0 < C) (hCN : C < N) (hr : 0 < r) (hH0 : 0 ≤ H) (hH : N * H < D)
    (hlam0 : 0 < lam) (hu : (D : ℚ) * u = k + lam)
    (hP : P = r * k - D * m) (hPb : |P| ≤ H)
    (hsafe : (1 : ℚ) ≤ C * |r * u - m|) :
    (D : ℚ) ≤ C * (P + r * lam) := by
  have hD : (0 : ℤ) < D := by nlinarith
  have hDq : (0 : ℚ) < D := by exact_mod_cast hD
  have hCq : (0 : ℚ) < C := by exact_mod_cast hC
  have hx : (D : ℚ) * (r * u - m) = P + r * lam := by
    have : (P : ℚ) = r * k - D * m := by exact_mod_cast hP
    rw [this]; linear_combination (r : ℚ) * hu
  -- lower bound: C*(P + r λ) > -D
  have hPl : -H ≤ P := (abs_le.mp hPb).1
  have hCH : C * H ≤ N * H := Int.mul_le_mul_of_nonneg_right hCN.le hH0
  have hlow : -(D : ℤ) < C * P := by nlinarith
  have hlowq : -(D : ℚ) < C * P := by exact_mod_cast hlow
  have hrl : (0 : ℚ) < r * lam := by
    have : (0 : ℚ) < r := by exact_mod_cast hr
    positivity
  have hlow2 : -(D : ℚ) < C * (P + r * lam) := by nlinarith
  -- |C*(P + rλ)| ≥ D
  have habs : (D : ℚ) ≤ |C * (P + r * lam)| := by
    rw [← hx, abs_mul, abs_mul, abs_of_pos hCq, abs_of_pos hDq]
    nlinarith [abs_nonneg ((r : ℚ) * u - m)]
  rcases le_abs.mp habs with h | h
  · exact h
  · linarith

/-- Sign step for the right row s (eq. (3), second half). -/
theorem side_s (N D C s k n Q H : ℤ) (lam u : ℚ)
    (hC : 0 < C) (hCN : C < N) (hs : 0 < s) (hH0 : 0 ≤ H) (hH : N * H < D)
    (hlam1 : lam < 1) (hu : (D : ℚ) * u = k + lam)
    (hQ : Q = s * (k + 1) - D * n) (hQb : |Q| ≤ H)
    (hsafe : (1 : ℚ) ≤ C * |s * u - n|) :
    (D : ℚ) ≤ C * (-Q + s * (1 - lam)) := by
  have hD : (0 : ℤ) < D := by nlinarith
  have hDq : (0 : ℚ) < D := by exact_mod_cast hD
  have hCq : (0 : ℚ) < C := by exact_mod_cast hC
  have hy : (D : ℚ) * (s * u - n) = -(-Q + s * (1 - lam)) := by
    have : (Q : ℚ) = s * (k + 1) - D * n := by exact_mod_cast hQ
    rw [this]; linear_combination (s : ℚ) * hu
  have hQu : Q ≤ H := (abs_le.mp hQb).2
  have hCH : C * H ≤ N * H := Int.mul_le_mul_of_nonneg_right hCN.le hH0
  have hup : C * Q < D := by nlinarith
  have hupq : (C : ℚ) * Q < D := by exact_mod_cast hup
  have hsl : (0 : ℚ) < s * (1 - lam) := by
    have : (0 : ℚ) < s := by exact_mod_cast hs
    have : (0 : ℚ) < 1 - lam := by linarith
    positivity
  have hlow2 : -(D : ℚ) < C * (-Q + s * (1 - lam)) := by nlinarith
  have habs : (D : ℚ) ≤ |C * (-Q + s * (1 - lam))| := by
    have : (C : ℚ) * (-Q + s * (1 - lam)) = -((C : ℚ) * ((D : ℚ) * (s * u - n))) := by
      rw [hy]; ring
    rw [this, abs_neg, abs_mul, abs_mul, abs_of_pos hCq, abs_of_pos hDq]
    nlinarith [abs_nonneg ((s : ℚ) * u - n)]
  rcases le_abs.mp habs with h | h
  · exact h
  · linarith

/-- (4) lower half, as integers: D(r+s) ≤ C·D·(rn − sm). -/
theorem lower_bound (D C r s k m n P Q : ℤ) (lam : ℚ)
    (hr : 0 < r) (hs : 0 < s)
    (hP : P = r * k - D * m) (hQ : Q = s * (k + 1) - D * n)
    (h1 : (D : ℚ) ≤ C * (P + r * lam))
    (h2 : (D : ℚ) ≤ C * (-Q + s * (1 - lam))) :
    D * (r + s) ≤ C * D * (r * n - s * m) := by
  have hrq : (0 : ℚ) ≤ r := by exact_mod_cast hr.le
  have hsq : (0 : ℚ) ≤ s := by exact_mod_cast hs.le
  have e : s * P - r * Q + r * s = D * (r * n - s * m) := lam_cancel r s D k m n P Q hP hQ
  have eq : ((s * P - r * Q + r * s : ℤ) : ℚ) = ((D * (r * n - s * m) : ℤ) : ℚ) := by
    rw [e]
  push_cast at eq
  have a1 := mul_le_mul_of_nonneg_left h1 hsq
  have a2 := mul_le_mul_of_nonneg_left h2 hrq
  have key : (C : ℚ) * (s * P - r * Q + r * s) = C * D * (r * n - s * m) := by
    rw [eq]; ring
  have : (D : ℚ) * (r + s) ≤ C * D * (r * n - s * m) := by
    linarith [a1, a2, key]
  exact_mod_cast this

/-- (4) upper half. -/
theorem upper_bound (D r s k m n P Q Hr Hs : ℤ)
    (hr : 0 < r) (hs : 0 < s)
    (hP : P = r * k - D * m) (hQ : Q = s * (k + 1) - D * n)
    (hPb : |P| ≤ Hr) (hQb : |Q| ≤ Hs) :
    D * (r * n - s * m) ≤ s * Hr + r * Hs + r * s := by
  rw [← lam_cancel r s D k m n P Q hP hQ]
  have h1 : P ≤ Hr := (abs_le.mp hPb).2
  have h2 : -Hs ≤ Q := (abs_le.mp hQb).1
  nlinarith

/-- ⌈x/y⌉ ≤ u whenever x ≤ y*u (positive y), with ⌈x/y⌉ = (x+y-1)/y. -/
theorem ceil_le_of_le_mul (x y u : ℤ) (hy : 0 < y) (h : x ≤ y * u) :
    (x + y - 1) / y ≤ u := by
  have : (x + y - 1) / y < u + 1 := by
    rw [Int.ediv_lt_iff_lt_mul hy]; nlinarith
  omega

/-- Same row (r = s): two-sided blocking is impossible (no criterion needed). -/
theorem same_row_false (N D C r k m n P Q Hr Hs : ℤ) (lam u : ℚ)
    (hN : 5 ≤ N) (hC : 2 ≤ C) (hCN : C < N) (hr : 0 < r) (h2r : 2 * r ≤ D)
    (hHr0 : 0 ≤ Hr) (hHs0 : 0 ≤ Hs) (hHr : N * Hr < D) (hHs : N * Hs < D)
    (hlam0 : 0 < lam) (hlam1 : lam < 1) (hu : (D : ℚ) * u = k + lam)
    (hP : P = r * k - D * m) (hQ : Q = r * (k + 1) - D * n)
    (hPb : |P| ≤ Hr) (hQb : |Q| ≤ Hs)
    (hsafe_r : ∀ j : ℤ, (1 : ℚ) ≤ C * |r * u - j|) :
    False := by
  have hC0 : 0 < C := by omega
  have h1 := side_r N D C r k m P Hr lam u hC0 hCN hr hHr0 hHr hlam0 hu hP hPb (hsafe_r m)
  have h2 := side_s N D C r k n Q Hs lam u hC0 hCN hr hHs0 hHs hlam1 hu hQ hQb (hsafe_r n)
  have lo := lower_bound D C r r k m n P Q lam hr hr hP hQ h1 h2
  have hi := upper_bound D r r k m n P Q Hr Hs hr hr hP hQ hPb hQb
  have hD : 0 < D := by omega
  -- t = r*(n-m) ; D*2r ≤ C*D*t  ⇒ t > 0 ⇒ n - m ≥ 1
  have ht : 0 < r * n - r * m := by
    by_contra hneg
    push_neg at hneg
    have : C * D * (r * n - r * m) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by positivity) hneg
    nlinarith
  have hnm : 1 ≤ n - m := by
    have : 0 < r * (n - m) := by linarith [mul_sub r n m]
    have := pos_of_mul_pos_right this hr.le
    omega
  -- D*r ≤ D*r*(n-m) ≤ r*(Hr+Hs+r) ⇒ D ≤ Hr+Hs+r, but 10(Hr+Hs+r) < 10 D
  have hDr : 0 ≤ D * r := by positivity
  have h3a : D * r * 1 ≤ D * r * (n - m) := mul_le_mul_of_nonneg_left hnm hDr
  have h3 : r * D ≤ r * (Hr + Hs + r) := by linarith [h3a, hi]
  have h4 : D ≤ Hr + Hs + r := le_of_mul_le_mul_left h3 hr
  have h5r : 5 * Hr ≤ N * Hr := mul_le_mul_of_nonneg_right hN hHr0
  have h5s : 5 * Hs ≤ N * Hs := mul_le_mul_of_nonneg_right hN hHs0
  linarith

/-- MAIN (R58 §2 construction proposition, pair form):
if the pair (r,s) satisfies criterion (2), the child time u cannot be blocked
on the left by r and on the right by s.  (Holds for r = s as well.) -/
theorem lift_pair_criterion (N D C r s k m n P Q Hr Hs : ℤ) (lam u : ℚ)
    (hC : 2 ≤ C) (hCN : C < N) (hD : 2 ≤ D) (hr : 0 < r) (hs : 0 < s)
    (hHr0 : 0 ≤ Hr) (hHs0 : 0 ≤ Hs) (hHr : N * Hr < D) (hHs : N * Hs < D)
    (hlam0 : 0 < lam) (hlam1 : lam < 1) (hu : (D : ℚ) * u = k + lam)
    (hP : P = r * k - D * m) (hQ : Q = s * (k + 1) - D * n)
    (hPb : |P| ≤ Hr) (hQb : |Q| ≤ Hs)
    (hsafe_r : ∀ j : ℤ, (1 : ℚ) ≤ C * |r * u - j|)
    (hsafe_s : ∀ j : ℤ, (1 : ℚ) ≤ C * |s * u - j|)
    (hcrit : r * s + s * Hr + r * Hs
        < D * (Int.gcd r s : ℤ) * ((r + s + C * (Int.gcd r s : ℤ) - 1) / (C * (Int.gcd r s : ℤ)))) :
    False := by
  have hC0 : 0 < C := by omega
  have hD0 : 0 < D := by omega
  have h1 := side_r N D C r k m P Hr lam u hC0 hCN hr hHr0 hHr hlam0 hu hP hPb (hsafe_r m)
  have h2 := side_s N D C s k n Q Hs lam u hC0 hCN hs hHs0 hHs hlam1 hu hQ hQb (hsafe_s n)
  have lo := lower_bound D C r s k m n P Q lam hr hs hP hQ h1 h2
  have hi := upper_bound D r s k m n P Q Hr Hs hr hs hP hQ hPb hQb
  have hgpos0 : (0 : ℤ) < (Int.gcd r s : ℤ) := by
    have : 0 < Int.gcd r s := Int.gcd_pos_of_ne_zero_left s hr.ne'
    exact_mod_cast this
  have hgr : (Int.gcd r s : ℤ) ∣ r := Int.gcd_dvd_left
  have hgs : (Int.gcd r s : ℤ) ∣ s := Int.gcd_dvd_right
  set g : ℤ := (Int.gcd r s : ℤ) with hg
  set t : ℤ := r * n - s * m with htdef
  have hgpos : 0 < g := hgpos0
  have hgt : g ∣ t := by
    obtain ⟨a, ha⟩ := hgr
    obtain ⟨b, hb⟩ := hgs
    exact ⟨a * n - b * m, by linear_combination htdef + n * ha - m * hb⟩
  obtain ⟨w, hw⟩ := hgt
  -- C*t ≥ r+s
  have hCt : r + s ≤ C * t := by
    have : D * (r + s) ≤ D * (C * t) := by nlinarith
    exact le_of_mul_le_mul_left this hD0
  have hcw : r + s ≤ (C * g) * w := by rw [hw] at hCt; nlinarith
  have hceil := ceil_le_of_le_mul (r + s) (C * g) w (by positivity) hcw
  have hDg : 0 ≤ D * g := by positivity
  have : D * g * ((r + s + C * g - 1) / (C * g)) ≤ D * g * w :=
    mul_le_mul_of_nonneg_left hceil hDg
  have : D * g * w = D * t := by rw [hw]; ring
  linarith

/-- MAIN, row-set form: if every pair of distinct rows of a finite set Z meets (2),
then for rows r,s ∈ Z the two-sided blocking is impossible (r = s handled by `same_row_false`). -/
theorem lift_rows (N D C r s k m n P Q Hr Hs : ℤ) (lam u : ℚ)
    (hN : 5 ≤ N) (hC : 2 ≤ C) (hCN : C < N) (hD : 2 ≤ D) (hr : 0 < r) (hs : 0 < s)
    (h2r : 2 * r ≤ D) (h2s : 2 * s ≤ D)
    (hHr0 : 0 ≤ Hr) (hHs0 : 0 ≤ Hs) (hHr : N * Hr < D) (hHs : N * Hs < D)
    (hlam0 : 0 < lam) (hlam1 : lam < 1) (hu : (D : ℚ) * u = k + lam)
    (hP : P = r * k - D * m) (hQ : Q = s * (k + 1) - D * n)
    (hPb : |P| ≤ Hr) (hQb : |Q| ≤ Hs)
    (hsafe_r : ∀ j : ℤ, (1 : ℚ) ≤ C * |r * u - j|)
    (hsafe_s : ∀ j : ℤ, (1 : ℚ) ≤ C * |s * u - j|)
    (hcrit : r ≠ s → r * s + s * Hr + r * Hs
        < D * (Int.gcd r s : ℤ) * ((r + s + C * (Int.gcd r s : ℤ) - 1) / (C * (Int.gcd r s : ℤ)))) :
    False := by
  by_cases hrs : r = s
  · subst hrs
    exact same_row_false N D C r k m n P Q Hr Hs lam u hN hC hCN hr h2r hHr0 hHs0 hHr hHs
      hlam0 hlam1 hu hP hQ hPb hQb hsafe_r
  · exact lift_pair_criterion N D C r s k m n P Q Hr Hs lam u hC hCN hD hr hs hHr0 hHs0 hHr hHs
      hlam0 hlam1 hu hP hQ hPb hQb hsafe_r hsafe_s (hcrit hrs)

end TFN.R58

/-! ## R59 counterexample finite facts (certificate idx 145)
V = (1,4,5,6,7,11), D = 18, N = 7, Z = {1,4,5,6,7}, C = 6, u* = 13/36, Du* = 6.5 → p ∈ {6,7}. -/
namespace TFN.R59

/-- [x]_D = min(x mod D, (-x) mod D) (R58-E §1). -/
def fold (x D : ℤ) : ℤ := min (x % D) ((-x) % D)

/-- H_z = g_z ⌊(D-1)/(N g_z)⌋, g_z = gcd(z,D). -/
def Hz (z D N : ℤ) : ℤ := (Int.gcd z D : ℤ) * ((D - 1) / (N * (Int.gcd z D : ℤ)))

/-- Acceptance at lattice point p for row z: N·[z p]_D ≥ D. -/
def accepts (z p D N : ℤ) : Prop := D ≤ N * fold (z * p) D

instance (z p D N : ℤ) : Decidable (accepts z p D N) := by unfold accepts; infer_instance

theorem fold_6_6 : fold (6 * 6) 18 = 0 := by decide
theorem fold_5_7 : fold (5 * 7) 18 = 1 := by decide
theorem N_fold_5_7 : 7 * fold (5 * 7) 18 = 7 := by decide
theorem reject_p6_speed6 : ¬ accepts 6 6 18 7 := by decide
theorem reject_p7_speed5 : ¬ accepts 5 7 18 7 := by decide
theorem H6 : Hz 6 18 7 = 0 := by decide
theorem H5 : Hz 5 18 7 = 2 := by decide
/-- failure ⇔ [zp]_D ≤ H_z, on both blocked points. -/
theorem blocked_by_H : fold (6 * 6) 18 ≤ Hz 6 18 7 ∧ fold (5 * 7) 18 ≤ Hz 5 18 7 := by decide

/-- Criterion (2) fails for the pair (r,s) = (6,5): LHS 42, RHS 36 (g = 1, C = 6, ⌈11/6⌉ = 2). -/
theorem criterion_fails_6_5 :
    ¬ (6 * 5 + 5 * Hz 6 18 7 + 6 * Hz 5 18 7
        < 18 * (Int.gcd 6 5 : ℤ) * ((6 + 5 + 6 * (Int.gcd 6 5 : ℤ) - 1) / (6 * (Int.gcd 6 5 : ℤ)))) := by
  decide
theorem criterion_values_6_5 :
    6 * 5 + 5 * Hz 6 18 7 + 6 * Hz 5 18 7 = 42 ∧
    18 * (Int.gcd 6 5 : ℤ) * ((6 + 5 + 6 * (Int.gcd 6 5 : ℤ) - 1) / (6 * (Int.gcd 6 5 : ℤ))) = 36 := by
  decide

/-- Coverage: every x ∈ [0, 13/36) lies in an open forbidden zone
C·|z x − n| < 1 for one of the six rows (z,n) = (1,0),(6,1),(5,1),(4,1),(7,2),(6,2), C = 6. -/
theorem coverage (x : ℚ) (h0 : 0 ≤ x) (h1 : x < 13 / 36) :
    ∃ zn ∈ ([(1, 0), (6, 1), (5, 1), (4, 1), (7, 2), (6, 2)] : List (ℚ × ℚ)),
      6 * |zn.1 * x - zn.2| < 1 := by
  by_cases a : x < 1 / 6
  · refine ⟨(1, 0), by simp, ?_⟩
    show (6 : ℚ) * |(1 : ℚ) * x - 0| < 1
    have h : |(1 : ℚ) * x - 0| < 1 / 6 := abs_lt.mpr ⟨by linarith, by linarith⟩
    linarith
  by_cases b : x < 7 / 36
  · refine ⟨(6, 1), by simp, ?_⟩
    show (6 : ℚ) * |(6 : ℚ) * x - 1| < 1
    have h : |(6 : ℚ) * x - 1| < 1 / 6 := abs_lt.mpr ⟨by linarith, by linarith⟩
    linarith
  by_cases c : x < 7 / 30
  · refine ⟨(5, 1), by simp, ?_⟩
    show (6 : ℚ) * |(5 : ℚ) * x - 1| < 1
    have h : |(5 : ℚ) * x - 1| < 1 / 6 := abs_lt.mpr ⟨by linarith, by linarith⟩
    linarith
  by_cases d : x < 7 / 24
  · refine ⟨(4, 1), by simp, ?_⟩
    show (6 : ℚ) * |(4 : ℚ) * x - 1| < 1
    have h : |(4 : ℚ) * x - 1| < 1 / 6 := abs_lt.mpr ⟨by linarith, by linarith⟩
    linarith
  by_cases e : x < 13 / 42
  · refine ⟨(7, 2), by simp, ?_⟩
    show (6 : ℚ) * |(7 : ℚ) * x - 2| < 1
    have h : |(7 : ℚ) * x - 2| < 1 / 6 := abs_lt.mpr ⟨by linarith, by linarith⟩
    linarith
  · refine ⟨(6, 2), by simp, ?_⟩
    show (6 : ℚ) * |(6 : ℚ) * x - 2| < 1
    have h : |(6 : ℚ) * x - 2| < 1 / 6 := abs_lt.mpr ⟨by linarith, by linarith⟩
    linarith

end TFN.R59
