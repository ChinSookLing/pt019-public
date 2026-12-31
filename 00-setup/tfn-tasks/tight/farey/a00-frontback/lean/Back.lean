/- PT-019. Arithmetic parts of the front/back argument.
   Lean 4.16.0 core only. No analytic or global coverage theorem is assumed here. -/
namespace PT019.FrontBack

theorem oneMultiplier {N y i j : Nat} (hi : N ≤ i*N - y)
    (hi' : i*N - y < 2*N) (hj : N ≤ j*N - y) (hj' : j*N - y < 2*N)
    (_hN : 0 < N) : i = j := by
  rcases Nat.lt_trichotomy i j with h | h | h
  · have t := Nat.mul_le_mul_right N (Nat.succ_le_of_lt h)
    rw [Nat.succ_mul] at t
    omega
  · exact h
  · have t := Nat.mul_le_mul_right N (Nat.succ_le_of_lt h)
    rw [Nat.succ_mul] at t
    omega

theorem oneHole {N y i j b c : Nat} (hi : N ≤ i*N - y)
    (hi' : i*N - y < 2*N) (hj : N ≤ j*N - y) (hj' : j*N - y < 2*N)
    (hN : 0 < N) (iy : i*b = y) (jy : j*c = y) (ip : 0 < i) : b = c := by
  have r := oneMultiplier hi hi' hj hj' hN
  subst j
  exact Nat.eq_of_mul_eq_mul_left ip (iy.trans jy.symm)

theorem medium {N y b m : Nat} (_n : 0 < N) (hy : y ≤ 2*N)
    (half : N ≤ 2*b) (hm : 2 ≤ m) (lo : N ≤ m*N-y)
    (hi : m*N-y < 2*N) (v : m*b = y) :
    (m = 2 ∧ y = N ∧ 2*b = N) ∨ (m = 3 ∧ y = 3*b) := by
  rcases Nat.lt_or_ge m 4 with s|s
  · have t : m = 2 ∨ m = 3 := by omega
    rcases t with p|p
    · subst m
      exact Or.inl ⟨rfl,by omega,by omega⟩
    · exact Or.inr ⟨p,by rw [← p]; exact v.symm⟩
  · have t := Nat.mul_le_mul_right N s
    exfalso
    omega

theorem shortBand {N y b : Nat} (touch : 6*N-b < 3*y)
    (upper : y ≤ 2*N) : 3*(2*N-y) < b := by omega

theorem oddLift {a b y u : Int} (hb : 0 < b) (hy : y < 2*(a+b))
    (hu : 2*a ≤ u) (eqv : ∃ j : Int, y = u + 2*b*j) : y ≤ u := by
  obtain ⟨j, hj⟩ := eqv
  by_cases s : 1 ≤ j
  · have t := Int.mul_le_mul_of_nonneg_left s (show 0 ≤ 2*b by omega)
    rw [Int.mul_one] at t
    omega
  · have t := Int.mul_le_mul_of_nonneg_left (show j ≤ 0 by omega) (show 0 ≤ 2*b by omega)
    rw [Int.mul_zero] at t
    omega

theorem tailCost {b q phi : Nat} (hb : b > 0)
    (total : phi*b ≤ 24*q*b) : phi ≤ 24*q := by
  rw [Nat.mul_comm phi, Nat.mul_comm (24*q)] at total
  exact Nat.le_of_mul_le_mul_left total hb

theorem exceptionSize {N q e : Nat} (hN : 0 < N) (cap : 1000*q ≤ N)
    (estimate : e*N ≤ 16128*(q*q)) : 50*e ≤ N := by
  have t := Nat.mul_le_mul cap cap
  have eq : 1000*q*(1000*q) = 1000000*(q*q) := by
    rw [Nat.mul_mul_mul_comm]
  rw [eq] at t
  apply Nat.le_of_mul_le_mul_left _ hN
  rw [Nat.mul_comm N (50*e)]
  rw [Nat.mul_assoc]
  omega

theorem smallExc {N q e : Nat} (hN : 0 < N) (cap : 15000*q ≤ N)
    (estimate : e*N ≤ 16128*(q*q)) : 10000*e ≤ N := by
  have t := Nat.mul_le_mul cap cap
  have eq : 15000*q*(15000*q) = 225000000*(q*q) := by
    rw [Nat.mul_mul_mul_comm]
  rw [eq] at t
  apply Nat.le_of_mul_le_mul_left _ hN
  rw [Nat.mul_comm N (10000*e), Nat.mul_assoc]
  omega

theorem contradiction3 {N f c e q : Nat} (hf : 4*f ≤ N) (he : 10000*e ≤ N)
    (hc : c ≤ f+e) (hq : 15000*q ≤ N) (hq1 : 1 ≤ q)
    (occupy : 19*N ≤ 72*(c+10+160*q)) : False := by omega

theorem check1a :
    2*(5997-4004)*999*3000 > (5997+4004)*2000*(500+60+3+3) := by decide

theorem check1b :
    2*(3*7993*40001^2+7993^3)*3999*24000 >
    3*40001^3*8000*(4800+25+6+6) := by decide

theorem unitBound :
    (2*(7*47^2*3+7^3))*10 > 3*3*47^3 ∧
    640*48 > 7*640 + 9*60*48 := by decide

#print axioms oneMultiplier
#print axioms oneHole
#print axioms medium
#print axioms shortBand
#print axioms oddLift
#print axioms tailCost
#print axioms exceptionSize
#print axioms smallExc
#print axioms contradiction3
#print axioms check1a
#print axioms check1b
#print axioms unitBound
end PT019.FrontBack
