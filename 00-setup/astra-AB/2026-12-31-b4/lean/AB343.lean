import Std

/- PT-019, scenes 343–349. Arithmetic checks for Lean 4.16.0.
   Source draft only. The interval and asymptotic arguments are in the report. -/
namespace PT019.AB343

def safeAt (n a d v : Nat) : Bool :=
  let r := (a*v)%d
  decide (d ≤ n * min r (d-r))

theorem soleTestMiss :
    [5,6].all (safeAt 3 1 15) = true := by decide

theorem v8Singleton :
    [2,6,7,9,12,16,20].all (safeAt 8 13 32) = true := by decide

theorem v8Ends :
    (12:Nat)*13+4=5*32 ∧ (20:Nat)*13=8*32+4 := by decide

theorem v8Length : (23:Nat)*32*224 = 13*56*224 + 56*32 := by decide

-- C components of the union and bL+bR covered endpoints give G+C' = C+1,
-- where C' = bL+bR. Here both endpoints are covered.
theorem extraImpliesGap (c g x : Nat) (many : 1+x ≤ c)
    (balance : g+2=c+1) : x ≤ g := by omega

theorem rootBound (m incoming root missing : Nat) (a : m ≤ incoming+missing)
    (b : root ≤ missing) : m-incoming-root ≤ missing-root := by omega

theorem relayFour : (10:Nat)=1+2+7 ∧ (9:Nat)=2+1+6 ∧
    (2:Nat)>1+0 := by decide

theorem oddGroup : (10:Nat)>9+0 := by decide

def six : List Nat := [180,254,311,402,1080]
theorem odd67 : six.all (safeAt 6 401 1524) = true := by decide
theorem odd73 : six.all (safeAt 6 437 1524) = true := by decide

theorem ratios (n : Nat) (h : 7 ≤ n) : 8*n < 15*(n-3) := by omega
theorem errorSlack (a p : Nat) (ha : 0 < a) (hp : 10000*a ≤ p) :
    8*364*a < p := by omega

-- These constant checks concern the scale comparison only.
theorem size32 :
    (121465015896106060791005039699264706595347899116464029 : Nat)
      < 1007543139646091952354853841009892983921869209600000000000000 := by decide
theorem multiple32 :
    (1475739525940236026870400 : Nat)%144403552893600=0 ∧
    10000*32^7*4294967296 ≤ (1475739525940236026870400 : Nat) := by decide

end PT019.AB343
