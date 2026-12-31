/- PT-019. New local arithmetic only. No analytic hypothesis is discharged here. -/
namespace PT019.Verdict24
-- 1-52/2500 = 612/625. Use c=26/25 after looking back.
theorem lookRatio : 61*625*25 < 60*612*26 := by decide +kernel
theorem fragmentError {n : Nat} (hn : 100 ≤ n) :
    120*(60*n+2*n+1) ≤ 60*128*n := by omega
theorem allowance {n s : Nat} (hn : 100 ≤ n) (hs : 100*s ≤ n) :
    46*52*s ≤ 25*n-52 := by omega
-- E <= b + f, b <= (39/40)M and f <= E/46
theorem reserve {M E b f : Nat} (hb : 40*b ≤ 39*M)
    (hf : 46*f ≤ E) (he : E ≤ b+f) : 300*E ≤ 299*M := by omega
theorem update {n A B C : Nat} (hn : 100 ≤ n) (hc : C ≤ B) (hb : B ≤ A)
    (h : (25*n-52)*(B-C) = 52*(A-B)) :
    (25*n-52)*C + 52*A = 25*n*B := by
  have g : (25*n-52)*B = (25*n-52)*(B-C)+(25*n-52)*C := by
    rw [← Nat.mul_add, Nat.sub_add_cancel hc]
  have k : 25*n*B = (25*n-52)*B+52*B := by
    rw [← Nat.add_mul, Nat.sub_add_cancel (show 52 ≤ 25*n by omega)]
  omega
theorem decay : 2500^100 < 10*2448^100 := by decide +kernel
theorem smallHole {n b : Nat} (h : 160*b ≤ 31*n) :
    16*(40*b+11*n) ≤ 15*20*n ∧ 60*20*b ≤ 240*n := by omega
-- (3/20)(3/125) - 7/4000 - 3/4000 = 11/10000.
theorem weighted : 9*20000 = 2500*(35+15+22) ∧
    11*2*45000 = 10000*99 := by decide +kernel
#print axioms lookRatio
#print axioms fragmentError
#print axioms allowance
#print axioms reserve
#print axioms update
#print axioms decay
#print axioms smallHole
#print axioms weighted
end PT019.Verdict24
