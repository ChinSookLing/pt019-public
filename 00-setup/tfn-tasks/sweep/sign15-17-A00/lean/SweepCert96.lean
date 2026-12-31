set_option maxRecDepth 100000
-- PT019 SWEEP finite certificates (A03 Hesper, 2026-12-25). Core Lean only, no imports, no native_decide.
-- Time x = a/D. fold residue mn = min (v*a % D) (D - v*a % D). Closed-safe at 1/N: N*mn ≥ D. Strictly blocked: N*mn < D.
def mn (D a v : Nat) : Nat := min ((v*a) % D) (D - (v*a) % D)
def safeAll (N D a : Nat) (vs : List Nat) : Bool := vs.all fun v => decide (N * mn D a v ≥ D)
def strictAll (N D a : Nat) (vs : List Nat) : Bool := vs.all fun v => decide (N * mn D a v > D)
def blockedSome (N D a : Nat) (vs : List Nat) : Bool := vs.any fun v => decide (N * mn D a v < D)
-- linear row check: |v*(p/q + sn/sd) - k| ≤ 1/N  (q,sd>0)
def nearLe (N : Nat) (v k p q sn sd : Int) : Bool :=
  let num := v*(p*sd + sn*q) - k*q*sd
  decide ((N:Int) * num.natAbs ≤ q*sd)
-- d*[p1/q1,p2/q2] inside [k+1/N, k+1-1/N]
def arcSafe (N : Nat) (d k p1 q1 p2 q2 : Int) : Bool :=
  decide ((N:Int)*(d*p1 - k*q1) ≥ q1) && decide ((N:Int)*(k*q2 + q2 - d*p2) ≥ q2)
-- a/b < c/d   (b,d>0)
def flt (a b c d : Int) : Bool := decide (a*d < c*b)
def c0 (m v w : Nat) : Nat := let g := Nat.gcd v w; g * ((v + w + m*g - 1) / (m*g))
def cplus (m v w : Nat) : Nat := let g := Nat.gcd v w; g * ((v + w) / (m*g) + 1)
-- T(v,w) ≤ bound  ⇔  2vw - v - w ≤ bound*(N c - v - w), with positive denominator
def Tle (N m v w bound : Nat) : Bool :=
  let den := (N:Int) * c0 m v w - v - w
  decide (den > 0) && decide ((2*v*w:Int) - v - w ≤ (bound:Int) * den)
def Teq (N m v w bound : Nat) : Bool :=
  let den := (N:Int) * c0 m v w - v - w
  decide ((2*v*w:Int) - v - w = (bound:Int) * den)
def Tple (N m v w num den0 : Nat) : Bool :=
  let den := (N:Int) * cplus m v w - v - w
  decide (den > 0) && decide (((2*v*w:Int) - v - w) * den0 ≤ (num:Int) * den)
def Tpeq (N m v w num den0 : Nat) : Bool :=
  let den := (N:Int) * cplus m v w - v - w
  decide (((2*v*w:Int) - v - w) * den0 = (num:Int) * den)
def pairs (l : List Nat) : List (Nat × Nat) := l.flatMap fun v => l.map fun w => (v, w)

-- Opus A2: D3 rows closed-safe at 1/15 on all 12 times m/36
theorem opusA2_D_safe : ([1,5,7,11,13,17,19,23,25,29,31,35].all fun m => safeAll 15 36 m [3,6,9,12,15,18,21,24,27,30,33]) = true := by decide

-- Opus A2: every time m/36 (gcd(m,6)=1) strictly blocked by E
theorem opusA2_all_blocked : ([1,5,7,11,13,17,19,23,25,29,31,35].all fun m => blockedSome 15 36 m [146,158,170]) = true := by decide

-- Opus A2: t=1/45 closed-safe for the full list
theorem opusA2_mother_safe : (safeAll 15 45 1 [3,6,9,12,15,18,21,24,27,30,33,146,158,170]) = true := by decide

-- A00 §2.3: 2/39 safe for Opus list
theorem opusA2_mother_2_39 : (safeAll 15 39 2 [3,6,9,12,15,18,21,24,27,30,33,146,158,170]) = true := by decide

-- A00 §2.3 variant E=(2,14,26) all 12 times blocked
theorem a00A2var_all_blocked : ([1,5,7,11,13,17,19,23,25,29,31,35].all fun m => blockedSome 15 36 m [2,14,26]) = true := by decide

-- A00 §2.3 variant: 2/39 min fold ≥1/13
theorem a00A2var_2_39 : (safeAll 13 39 2 [3,6,9,12,15,18,21,24,27,30,33,2,14,26]) = true := by decide

-- A00 §2.3 short-component list: 3/22 min fold >1/12 (child not tight)
theorem a00_short_3_22 : (strictAll 12 22 3 [3,6,9,18,24,27,30,33,39,42,45,2,14,26]) = true := by decide

-- Sol §4: 1/16 vetoed exactly by [1]
theorem sol_1_16 : (safeAll 8 16 1 [2,4,6,8,181,183] && !(safeAll 8 16 1 [1])) = true := by decide

-- Sol §4: 9/16 vetoed exactly by [183]
theorem sol_9_16 : (safeAll 8 16 9 [1,2,4,6,8,181] && !(safeAll 8 16 9 [183])) = true := by decide

-- Sol §4: 3/32 vetoed exactly by [1, 181]
theorem sol_3_32 : (safeAll 8 32 3 [2,4,6,8,183] && !(safeAll 8 32 3 [1]) && !(safeAll 8 32 3 [181])) = true := by decide

-- Sol §4: 19/32 vetoed exactly by []
theorem sol_19_32 : (safeAll 8 32 19 [1,2,4,6,8,181,183]) = true := by decide

-- Sol §4: 9/56 vetoed exactly by [2489]
theorem sol_9_56 : (safeAll 8 56 9 [1,104,208,312,416,520] && !(safeAll 8 56 9 [2489])) = true := by decide

-- Sol §4: 3199/19912 vetoed exactly by [312]
theorem sol_3199 : (safeAll 8 19912 3199 [1,104,208,416,520,2489] && !(safeAll 8 19912 3199 [312])) = true := by decide

-- Sol §4: 3201/19912 vetoed exactly by [416]
theorem sol_3201 : (safeAll 8 19912 3201 [1,104,208,312,520,2489] && !(safeAll 8 19912 3201 [416])) = true := by decide

-- Sol §4: 37/56 vetoed exactly by []
theorem sol_37_56 : (safeAll 8 56 37 [1,104,208,312,416,520,2489]) = true := by decide

-- Fable CE fable_N9: D rows safe on closed I; both labels covered by open strict relay segments
theorem fable_N9 : (arcSafe 9 4 0 113 2997 211 2997 && arcSafe 9 6 0 113 2997 211 2997 && arcSafe 9 8 0 113 2997 211 2997 && arcSafe 9 10 0 113 2997 211 2997 && arcSafe 9 12 0 113 2997 211 2997 && nearLe 9 1 0 (-1) 9 0 1 && nearLe 9 1 0 1 9 0 1 && flt (-1) 9 113 2997 && flt 211 2997 1 9 && nearLe 9 37 20 25 666 1 2 && nearLe 9 37 20 29 666 1 2 && nearLe 9 9 5 7 162 1 2 && nearLe 9 9 5 11 162 1 2 && nearLe 9 37 21 43 666 1 2 && nearLe 9 37 21 47 666 1 2 && flt 25 666 113 2997 && flt 7 162 29 666 && flt 43 666 11 162 && flt 211 2997 47 666) = true := by decide

-- Fable CE fable_N8: D rows safe on closed I; both labels covered by open strict relay segments
theorem fable_N8 : (arcSafe 8 4 1 2143 5040 2321 5040 && arcSafe 8 6 2 2143 5040 2321 5040 && arcSafe 8 8 3 2143 5040 2321 5040 && arcSafe 8 10 4 2143 5040 2321 5040 && nearLe 8 35 15 17 40 0 1 && nearLe 8 35 15 121 280 0 1 && nearLe 8 9 4 31 72 0 1 && nearLe 8 9 4 11 24 0 1 && nearLe 8 35 16 127 280 0 1 && nearLe 8 35 16 129 280 0 1 && flt 17 40 2143 5040 && flt 31 72 121 280 && flt 127 280 11 24 && flt 2321 5040 129 280 && nearLe 8 1 1 3 8 1 2 && nearLe 8 1 1 5 8 1 2 && flt 3 8 2143 5040 && flt 2321 5040 5 8) = true := by decide

-- Fable: length 98/2997 between 92 and 110
theorem fable_len_N9 : (flt 92 2997 98 2997 && flt 98 2997 110 2997 && decide (211-113 = 98)) = true := by decide

-- Fable: 178/5040 = 89/2520 between 88 and 106
theorem fable_len_N8 : (decide (2321-2143 = 178) && flt 88 2520 89 2520 && flt 89 2520 106 2520) = true := by decide

-- Fable N9 list has safe time 17/60
theorem fable_mother_N9 : (safeAll 9 60 17 [1,4,6,8,9,10,12,37]) = true := by decide

-- Fable N8 list has safe time 67/160
theorem fable_mother_N8 : (safeAll 8 160 67 [1,4,6,8,9,10,35]) = true := by decide

-- A00 §1.3: T(v,w) ≤ 71 for all even pairs (N=10,m=9)
theorem a00_T_even_le71 : ((pairs [2,4,6,8,10,12,14]).all fun (v,w) => Tle 10 9 v w 71) = true := by decide

-- A00 §1.3: max 71 attained
theorem a00_T_even_eq71 : ((pairs [2,4,6,8,10,12,14]).any fun (v,w) => Teq 10 9 v w 71) = true := by decide

-- A00 §1.3: 89/810, 91/810 blocked; 11/18 safe
theorem a00_ten_pts : (!(safeAll 10 810 89 [2,4,6,8,10,12,14,17,81]) && !(safeAll 10 810 91 [2,4,6,8,10,12,14,17,81]) && safeAll 10 18 11 [2,4,6,8,10,12,14,17,81]) = true := by decide

-- A00 §1.4: m=7, all even pairs T ≤ m²−m−1
theorem a00_family_m7 : ((pairs [2,4,6,8,10]).all fun (v,w) => Tle 8 7 v w 41) = true := by decide

-- A00 §1.4: m=9, all even pairs T ≤ m²−m−1
theorem a00_family_m9 : ((pairs [2,4,6,8,10,12,14]).all fun (v,w) => Tle 10 9 v w 71) = true := by decide

-- A00 §1.4: m=15, all even pairs T ≤ m²−m−1
theorem a00_family_m15 : ((pairs [2,4,6,8,10,12,14,16,18,20,22,24,26]).all fun (v,w) => Tle 16 15 v w 209) = true := by decide

-- A00 §1.4: m=33, all even pairs T ≤ m²−m−1
theorem a00_family_m33 : ((pairs [2,4,6,8,10,12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,54,56,58,60,62]).all fun (v,w) => Tle 34 33 v w 1055) = true := by decide

-- A00 §3.3: 47/84 safe at 1/12
theorem a00_multi_47_84 : (safeAll 12 84 47 [2,4,6,8,10,12,14,1,181,183,185]) = true := by decide

-- A00 §4.2: B*+ = 64
theorem a00_scale_orig : (((pairs [2,4,6,9,13,15,27]).all fun (v,w) => Tple 9 8 v w 64 1) && ((pairs [2,4,6,9,13,15,27]).any fun (v,w) => Tpeq 9 8 v w 64 1)) = true := by decide

-- A00 §4.2: B*+ = 199
theorem a00_scale_x3 : (((pairs [2,4,6,27,39,45,81]).all fun (v,w) => Tple 9 8 v w 199 1) && ((pairs [2,4,6,27,39,45,81]).any fun (v,w) => Tpeq 9 8 v w 199 1)) = true := by decide

-- Neon neon_m8: all unit endpoints j/m±1/(NB) strictly blocked
theorem neon_m8_ends : ([2303,2305,6911,6913,11519,11521,16127,16129].all fun a => blockedSome 9 18432 a [4,18,30,33,35,37,39,256]) = true := by decide

-- Neon neon_m8: 5/12 child >1/m, mother safe
theorem neon_m8_nontight : (strictAll 8 12 5 [4,18,30,33,35,37,39] && safeAll 9 12 5 [4,18,30,33,35,37,39,256]) = true := by decide

-- Neon neon_m9: all unit endpoints j/m±1/(NB) strictly blocked
theorem neon_m9_ends : ([629,631,1259,1261,2519,2521,3149,3151,4409,4411,5039,5041].all fun a => blockedSome 10 5670 a [1,6,8,10,11,13,14,16,63]) = true := by decide

-- Neon neon_m9: 5/12 child >1/m, mother safe
theorem neon_m9_nontight : (strictAll 9 12 5 [1,6,8,10,11,13,14,16] && safeAll 10 12 5 [1,6,8,10,11,13,14,16,63]) = true := by decide

-- A03/A00: 7/100 fails for (4,6,9,15); 13/21 gives >1/5
theorem glm_4_6_9_15 : (!(strictAll 5 100 7 [4,6,9,15]) && strictAll 5 21 13 [4,6,9,15]) = true := by decide

-- JOIN §1: on closed I=[10/63,8/45] rows 1,2,3,4,5,7,8 have fold ≥1/9
theorem join1_I_safe : (arcSafe 9 1 0 10 63 8 45 && arcSafe 9 2 0 10 63 8 45 && arcSafe 9 3 0 10 63 8 45 && arcSafe 9 4 0 10 63 8 45 && arcSafe 9 5 0 10 63 8 45 && arcSafe 9 7 1 10 63 8 45 && arcSafe 9 8 1 10 63 8 45) = true := by decide

-- JOIN §1: blockers 1,5,7 for labels 0,1,2 at both ends of I (fold ≤1/12; table gives strict bounds 8/135,13/189,11/135)
theorem join1_I_blocked : (nearLe 12 1 0 10 189 0 3 && nearLe 12 1 0 8 135 0 3 && nearLe 12 5 2 10 189 1 3 && nearLe 12 5 2 8 135 1 3 && nearLe 12 7 5 10 189 2 3 && nearLe 12 7 5 8 135 2 3) = true := by decide

-- JOIN §1 table bounds <1/12
theorem join1_strict_bounds : (flt 8 135 1 12 && flt 13 189 1 12 && flt 11 135 1 12) = true := by decide

-- JOIN §1: z*=1/6+1/(2K) has min fold >1/9 (L=1)
theorem join1_zstar : (strictAll 9 1980 331 [1,2,3,4,5,7,8,990]) = true := by decide

-- JOIN §1: t=119/1188 safe (L=1)
theorem join1_mother : (safeAll 12 1188 119 [3,6,9,12,15,21,24,2970,1,5,7]) = true := by decide

-- JOIN §2: E=(10,70,130) blocks all 12 unit times m/36
theorem join2_blocked : ([1,5,7,11,13,17,19,23,25,29,31,35].all fun m => blockedSome 15 36 m [10,70,130]) = true := by decide

-- JOIN §2: 5/36 child fold ≥1/12, B=130 fails
theorem join2_5_36 : (safeAll 12 36 5 [3,6,9,12,15,18,21,24,27,30,33,10,70] && !(safeAll 15 36 5 [130])) = true := by decide

-- JOIN §2: 269/1950, 271/1950 ≥1/15; 2/39 ≥1/13
theorem join2_mother : (safeAll 15 1950 269 [3,6,9,12,15,18,21,24,27,30,33,10,70,130] && safeAll 15 1950 271 [3,6,9,12,15,18,21,24,27,30,33,10,70,130] && safeAll 13 39 2 [3,6,9,12,15,18,21,24,27,30,33,10,70,130]) = true := by decide

-- JOIN §4.1: 299/780, 301/780 blocked; 1/42 min fold 1/14
theorem join41_pts : (!(safeAll 15 780 299 [3,6,9,12,15,18,21,24,27,30,33,14,19,52]) && !(safeAll 15 780 301 [3,6,9,12,15,18,21,24,27,30,33,14,19,52]) && safeAll 14 42 1 [3,6,9,12,15,18,21,24,27,30,33,14,19,52]) = true := by decide

-- BOTH §2.1: 1/8,5/8 vetoed by 24; 13/108 only by 9; 7/54 only by 7
theorem both21_blocked : (!(safeAll 9 8 1 [24]) && !(safeAll 9 8 5 [24]) && !(safeAll 9 108 13 [9]) && !(safeAll 9 54 7 [7]) && safeAll 9 108 13 [2,4,6,7,10,12,24] && safeAll 9 54 7 [2,4,6,9,10,12,24]) = true := by decide

-- BOTH §2.1: 67/108 and 17/27 safe
theorem both21_safe : (safeAll 9 108 67 [2,4,6,7,9,10,12,24] && safeAll 9 27 17 [2,4,6,7,9,10,12,24]) = true := by decide

-- BOTH §4.6: every row of 甲 C has fold ≥1/12 on the closed component I
theorem both46_comp_safe : (arcSafe 12 32761 2978 8648641 95135052 8648639 95135028 && arcSafe 12 65521 5956 8648641 95135052 8648639 95135028 && arcSafe 12 98281 8934 8648641 95135052 8648639 95135028 && arcSafe 12 131041 11912 8648641 95135052 8648639 95135028 && arcSafe 12 196561 17869 8648641 95135052 8648639 95135028 && arcSafe 12 229321 20847 8648641 95135052 8648639 95135028 && arcSafe 12 262081 23825 8648641 95135052 8648639 95135028 && arcSafe 12 294841 26803 8648641 95135052 8648639 95135028 && arcSafe 12 360362 32760 8648641 95135052 8648639 95135028 && arcSafe 12 7927919 720719 8648641 95135052 8648639 95135028 && arcSafe 12 7927921 720720 8648641 95135052 8648639 95135028) = true := by decide

-- BOTH §4.6: same component for 乙 list
theorem both46_comp_safe_B : (arcSafe 12 32761 2978 8648641 95135052 8648639 95135028 && arcSafe 12 65522 5956 8648641 95135052 8648639 95135028 && arcSafe 12 98281 8934 8648641 95135052 8648639 95135028 && arcSafe 12 131041 11912 8648641 95135052 8648639 95135028 && arcSafe 12 196561 17869 8648641 95135052 8648639 95135028 && arcSafe 12 229321 20847 8648641 95135052 8648639 95135028 && arcSafe 12 229322 20847 8648641 95135052 8648639 95135028 && arcSafe 12 294841 26803 8648641 95135052 8648639 95135028 && arcSafe 12 360362 32760 8648641 95135052 8648639 95135028 && arcSafe 12 7927919 720719 8648641 95135052 8648639 95135028 && arcSafe 12 7927921 720720 8648641 95135052 8648639 95135028) = true := by decide

-- BOTH §4.6: B within 1/14 (<1/13) of the same integer on all of I
theorem both46_B_blocked : (nearLe 14 15855840 1441440 8648641 95135052 0 1 && nearLe 14 15855840 1441440 8648639 95135028 0 1) = true := by decide

-- BOTH §4.6: 甲 half-shifted ends both blocked by 65521 and by 262081
theorem both46_jia : (!(safeAll 13 412251840 243603358 [65521]) && !(safeAll 13 412251840 243603362 [65521]) && !(safeAll 13 412251840 243603358 [262081]) && !(safeAll 13 412251840 243603362 [262081])) = true := by decide

-- BOTH §4.6: 乙 half-shifted ends both safe
theorem both46_yi : (safeAll 13 412251840 243603358 [32761,65522,98281,131041,196561,229321,229322,294841,360362,7927919,7927921,15855840] && safeAll 13 412251840 243603362 [32761,65522,98281,131041,196561,229321,229322,294841,360362,7927919,7927921,15855840]) = true := by decide

-- BOTH §4.5: x′=1/4 child min fold ≥1/4 for both lists
theorem both46_quarter : (safeAll 4 4 1 [32761,65521,98281,131041,196561,229321,262081,294841,360362,7927919,7927921] && safeAll 4 4 1 [32761,65522,98281,131041,196561,229321,229322,294841,360362,7927919,7927921]) = true := by decide

-- BOTH §5: 13/108 safe for (1,4,5,6,7,11,13,24)
theorem both5_13_108 : (safeAll 9 108 13 [1,4,5,6,7,11,13,24]) = true := by decide

-- REUSE §1: N=9 (1,4,5,6,7,11,13,24) directed blocker table at k=3,9,15,21, q=2
theorem reuse1_table : (safeAll 9 108 13 [1,4,5,6,7,11,13] && blockedSome 9 54 7 [7] && safeAll 9 54 7 [1,4,5,6,11,13] && blockedSome 9 108 67 [5,13] && safeAll 9 108 67 [1,4,6,7,11] && blockedSome 9 27 17 [11] && safeAll 9 27 17 [1,4,5,6,7,13] && blockedSome 9 27 10 [11] && safeAll 9 27 10 [1,4,5,6,7,13] && blockedSome 9 108 41 [5,13] && safeAll 9 108 41 [1,4,6,7,11] && blockedSome 9 54 47 [7] && safeAll 9 54 47 [1,4,5,6,11,13] && safeAll 9 108 95 [1,4,5,6,7,11,13] && blockedSome 9 108 67 [5,13] && safeAll 9 108 67 [1,4,6,7,11] && blockedSome 9 27 17 [11] && safeAll 9 27 17 [1,4,5,6,7,13] && safeAll 9 108 13 [1,4,5,6,7,11,13] && blockedSome 9 54 7 [7] && safeAll 9 54 7 [1,4,5,6,11,13] && blockedSome 9 54 47 [7] && safeAll 9 54 47 [1,4,5,6,11,13] && safeAll 9 108 95 [1,4,5,6,7,11,13] && blockedSome 9 27 10 [11] && safeAll 9 27 10 [1,4,5,6,7,13] && blockedSome 9 108 41 [5,13] && safeAll 9 108 41 [1,4,6,7,11]) = true := by decide

-- REUSE §1: 13/108 and 95/108 safe
theorem reuse1_times : (safeAll 9 108 13 [1,4,5,6,7,11,13,24] && safeAll 9 108 95 [1,4,5,6,7,11,13,24]) = true := by decide

-- REUSE §1: N=8 (1..6,56), 9/14±1/448 blocked only by 3
theorem reuse1_N8 : (blockedSome 8 448 287 [3] && safeAll 8 448 287 [1,2,4,5,6,56] && blockedSome 8 448 289 [3] && safeAll 8 448 289 [1,2,4,5,6,56]) = true := by decide

-- REUSE §4.6: ell=11,T=25: t=5405400001/59459400000 strictly safe
theorem reuse4_t : (strictAll 13 59459400000 5405400001 [360362,196561,32761,229321,65521,262081,98281,294841,131041,19819799999,19819800001,39639600000]) = true := by decide

-- REUSE §6: Q=11 family, t=j/Q-1/(NB) safe
theorem reuse6_t : (safeAll 10 2327925600 846518399 [1,232792560,232792558,232792559,232792548,232792537,232792526,232792515,232792504]) = true := by decide

-- AB §2.2: T=25, t=122850001/162162000 strictly safe
theorem ab2_t : (strictAll 13 162162000 122850001 [7,54054001,54054002,54053992,54054004,54054005,54054039,54054007,54054019,54054009,54054032,108108000]) = true := by decide

-- AB §2: x0=1/11 strictly child-safe
theorem ab2_x0 : (strictAll 12 11 1 [7,54054001,54054002,54053992,54054004,54054005,54054039,54054007,54054019,54054009,54054032]) = true := by decide

-- AB §3.3: x=1/28 child-safe; B=29,55 block origin
theorem ab33_x : (safeAll 14 28 1 [2,3,6,8,10,12,14,16,18,20,22,24,26] && blockedSome 15 28 1 [29] && blockedSome 15 28 1 [55]) = true := by decide

-- AB §3.3: B=29 both ends blocked (2 / 26); B=55 left end 29/825 safe
theorem ab33_ends : (blockedSome 15 435 14 [2] && blockedSome 15 435 16 [26] && safeAll 15 825 29 [2,3,6,8,10,12,14,16,18,20,22,24,26,55] && blockedSome 15 825 31 [26]) = true := by decide

-- AB §3.3: x'=15/28 passes both inputs
theorem ab33_x2 : (safeAll 15 28 15 [2,3,6,8,10,12,14,16,18,20,22,24,26,29] && safeAll 15 28 15 [2,3,6,8,10,12,14,16,18,20,22,24,26,55]) = true := by decide

-- AB §3.3: N=6 (7,8,10,28;40) x=1/35, right end 7/240 safe
theorem ab33_N6 : (safeAll 5 35 1 [7,8,10,28] && blockedSome 6 35 1 [40] && safeAll 6 240 7 [7,8,10,28,40]) = true := by decide

-- AB §4.3: m=9 x=1279/5670 child strict, mother safe (B equality)
theorem ab43_x : (strictAll 10 5670 1279 [3,6,91,92,94,95,97,98] && safeAll 10 5670 1279 [3,6,91,92,94,95,97,98,567]) = true := by decide


-- WEAVE §2.2: T=1, t=1/11+4/(5B)+2/5 strictly safe
theorem weave22_t1 : (strictAll 13 5405400 2653561 [7, 2162161, 2162162, 2162152, 2162164, 2162165, 2162199, 2162178, 2162179, 2162169, 2162192, 4324320]) = true := by decide

-- WEAVE §2.1: T=1, x_i strictly in X
theorem weave21_x1 : (strictAll 12 11 1 [7, 2162161, 2162162, 2162152, 2162164, 2162165, 2162199, 2162178, 2162179, 2162169, 2162192] && strictAll 12 2162160 196561 [7, 2162161, 2162162, 2162152, 2162164, 2162165, 2162199, 2162178, 2162179, 2162169, 2162192]) = true := by decide

-- WEAVE §2.3: T=1, witness 1/11+2/(5B)+2/5 strictly safe
theorem weave23_t1 : (strictAll 13 10810800 5307121 [7, 4323661, 4323662, 4323652, 4323664, 4324160, 4323699, 4323678, 4323679, 4323669, 4323692, 4324320]) = true := by decide

-- WEAVE §2.2: T=2, t=1/11+4/(5B)+2/5 strictly safe
theorem weave22_t2 : (strictAll 13 10810800 5307121 [7, 4324321, 4324322, 4324312, 4324324, 4324325, 4324359, 4324338, 4324339, 4324329, 4324352, 8648640]) = true := by decide

-- WEAVE §2.1: T=2, x_i strictly in X
theorem weave21_x2 : (strictAll 12 11 1 [7, 4324321, 4324322, 4324312, 4324324, 4324325, 4324359, 4324338, 4324339, 4324329, 4324352] && strictAll 12 4324320 393121 [7, 4324321, 4324322, 4324312, 4324324, 4324325, 4324359, 4324338, 4324339, 4324329, 4324352] && strictAll 12 2162160 196561 [7, 4324321, 4324322, 4324312, 4324324, 4324325, 4324359, 4324338, 4324339, 4324329, 4324352]) = true := by decide

-- WEAVE §2.3: T=2, witness 1/11+2/(5B)+2/5 strictly safe
theorem weave23_t2 : (strictAll 13 1965600 964931 [7, 8647981, 8647982, 8647972, 8647984, 8648480, 8648019, 8647998, 8647999, 8647989, 8648012, 8648640]) = true := by decide

-- CLASH §7: N=5, V={D}∪{1+iD}, t=(D+1)/(ND) safe
theorem clash7_N5 : (safeAll 5 12600 2521 [2520, 1, 2521, 5041]) = true := by decide

-- CLASH §7: N=6, V={D}∪{1+iD}, t=(D+1)/(ND) safe
theorem clash7_N6 : (safeAll 6 166320 27721 [27720, 1, 27721, 55441, 83161]) = true := by decide

-- CLASH §7: N=7, V={D}∪{1+iD}, t=(D+1)/(ND) safe
theorem clash7_N7 : (safeAll 7 2522520 360361 [360360, 1, 360361, 720721, 1081081, 1441441]) = true := by decide

-- CLASH §7: N=8, V={D}∪{1+iD}, t=(D+1)/(ND) safe
theorem clash7_N8 : (safeAll 8 5765760 720721 [720720, 1, 720721, 1441441, 2162161, 2882881, 3603601]) = true := by decide


-- ORBIT §4: m=27 alt scale s=270000, T=90001/2430000 strictly safe
theorem orbit4_alt : (strictAll 28 2430000 90001 [270001, 270002, 270004, 270005, 270007, 270008, 270010, 270011, 270013, 270014, 270016, 270017, 270019, 270020, 270022, 270023, 270025, 270026, 3, 6, 9, 12, 15, 18, 21, 24, 729000]) = true := by decide

-- ORBIT §8.3: m=35 witness T=(1+(7-1/36)/t)/35 safe
theorem orbit83_T : (safeAll 36 3038248936348375137581309548952520000000 86807112467096432502323129970072000251 [2411308679641567569508975832502000002, 2411308679641567569508975832502000003, 2411308679641567569508975832502000004, 2411308679641567569508975832502000005, 2411308679641567569508975832502000006, 2411308679641567569508975832502000008, 2411308679641567569508975832502000009, 2411308679641567569508975832502000010, 2411308679641567569508975832502000011, 2411308679641567569508975832502000012, 2411308679641567569508975832502000013, 2411308679641567569508975832502000015, 2411308679641567569508975832502000016, 2411308679641567569508975832502000017, 2411308679641567569508975832502000018, 2411308679641567569508975832502000019, 2411308679641567569508975832502000020, 2411308679641567569508975832502000022, 2411308679641567569508975832502000023, 2411308679641567569508975832502000024, 2411308679641567569508975832502000025, 2411308679641567569508975832502000026, 2411308679641567569508975832502000027, 2411308679641567569508975832502000029, 2411308679641567569508975832502000030, 2411308679641567569508975832502000031, 2411308679641567569508975832502000032, 2411308679641567569508975832502000033, 2411308679641567569508975832502000034, 4822617359283135139017951665004000001, 4822617359283135139017951665004000002, 2411308679641567569508975832501999986, 2411308679641567569508975832501999979, 84, 84395803787454864932814154137570000000]) = true := by decide

-- ORBIT §5: m=27 family, height-6 witness safe
theorem orbit5_T27 : (safeAll 28 24440876166053991556985488416000 905217635779777465073536608167 [32329201277849195181197736001, 32329201277849195181197736002, 32329201277849195181197736004, 32329201277849195181197736005, 32329201277849195181197736007, 32329201277849195181197736008, 32329201277849195181197736010, 32329201277849195181197736011, 32329201277849195181197736013, 32329201277849195181197736014, 32329201277849195181197736016, 32329201277849195181197736017, 32329201277849195181197736019, 32329201277849195181197736020, 32329201277849195181197736022, 32329201277849195181197736023, 32329201277849195181197736025, 32329201277849195181197736026, 22630440894494436626838415197, 22630440894494436626838415194, 22630440894494436626838415188, 22630440894494436626838415185, 22630440894494436626838415179, 22630440894494436626838415176, 9, 18, 872888434501928269892338872000]) = true := by decide


-- RATIO §7.3: G=4 example, q=5 time 4/45 strictly safe
theorem ratio73 : (strictAll 10 45 4 [3, 15, 184, 188, 196, 200, 208, 212, 1638]) = true := by decide

-- RATIO §7.1: G=34 new time 1/9+2/G strictly safe
theorem ratio71 : (strictAll 10 153 26 [3, 102, 238, 272, 340, 374, 442, 476, 2106]) = true := by decide

-- RATIO §7.2: m=27 family, new time 1/m+1/G safe (equality)
theorem ratio72_m27 : (safeAll 28 164249358725037825439200 6083309582408808349627 [119743865820134983553526400, 119749949129717392361876000, 119762115748882209978575200, 119768199058464618786924800, 119780365677629436403624000, 119786448987211845211973600, 119798615606376662828672800, 119804698915959071637022400, 119816865535123889253721600, 119822948844706298062071200, 119835115463871115678770400, 119841198773453524487120000, 119853365392618342103819200, 119859448702200750912168800, 119871615321365568528868000, 119877698630947977337217600, 119889865250112794953916800, 119895948559695203762266400, 9, 36499857494452850097600, 54749786241679275146400, 72999714988905700195200, 91249643736132125244000, 109499572483358550292800, 127749501230584975341600, 145999429977811400390400, 3117458694649743821044067400]) = true := by decide


-- ARCS §2.2: ten-person list, time 2/15 strictly safe
theorem arcs22_n10 : (strictAll 10 15 2 [3,6,10,11,13,14,16,17,81]) = true := by decide

-- ARCS §2.2/§6: fifty-person list, time 1/64 strictly safe
theorem arcs22_n50 : (strictAll 50 64 1 [393,394,395,396,397,398,400,401,402,403,404,405,406,407,408,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,424,425,426,427,428,429,430,431,432,433,434,435,436,437,438,439,440,7,19208]) = true := by decide


-- SPLIT §4: four N=10 lists with explicit strictly safe times
theorem split_jia : (strictAll 10 17 4 [1,2,15,28,100,198,1001,2048,9000]) = true := by decide

theorem split_yi : (strictAll 10 51840 4951 [3,6,64,65,67,68,70,71,567]) = true := by decide

theorem split_bing : (strictAll 10 200 101 [1,30,130,131,133,134,136,137,1161]) = true := by decide

theorem split_ding : (strictAll 10 18 5 [1,6,14,16,17,19,20,22,117]) = true := by decide


-- TREE §1: safe numerators on the named tables
theorem tree_yi_K15 : (strictAll 10 15 1 [3,6,64,65,67,68,70,71,567]) = true := by decide

theorem tree_bing_K22 : (strictAll 10 22 7 [1,30,130,131,133,134,136,137,1161]) = true := by decide


-- SIEVE §6 second ten-person list: t=17/32
theorem sieve_list2 : (strictAll 10 32 17 [1,232792560,232792592,232792848,232794000,232802640,232903440,234234000,257297040]) = true := by decide

-- SIEVE §4 first ten-person list: t=(L+1)/(4L)
theorem sieve_list1 : (strictAll 10 5028319296000 1257079824001 [1,1257079824000,1257079824028,1257079824840,1257079851720,1257080766480,1257115638240,1258476579360,1298982484800]) = true := by decide


-- PEEL §6.2 three 50-person lists: x=(floor(T/4)+1/49)/T
theorem peel_list1 : (strictAll 50 1320550 330114 [1,26950,53900,80850,107800,134750,161700,188650,215600,242550,269500,296450,323400,350350,377300,404250,431200,458150,485100,512050,539000,565950,592900,619850,646800,673750,700700,727650,754600,781550,808500,835450,862400,889350,916300,943250,970200,997150,1024100,1051050,1078000,1104950,1131900,1158850,1185800,19436744250,2886021600,8983,17966]) = true := by decide

theorem peel_list2 : (strictAll 50 960400 240101 [1,19600,39200,58800,78400,98000,117600,137200,156800,176400,196000,215600,235200,254800,274400,294000,313600,333200,352800,372400,392000,411600,431200,450800,470400,490000,509600,529200,548800,568400,588000,607600,627200,646800,666400,686000,705600,725200,744800,764400,784000,803600,823200,842800,862400,14135814000,2098924800,9799,9801]) = true := by decide

theorem peel_list3 : (strictAll 50 3361400 840351 [1,68600,137200,205800,274400,343000,411600,480200,548800,617400,686000,754600,823200,891800,960400,1029000,1097600,1166200,1234800,1303400,1372000,1440600,1509200,1577800,1646400,1715000,1783600,1852200,1920800,1989400,2058000,2126600,2195200,2263800,2332400,2401000,2469600,2538200,2606800,2675400,2744000,2812600,2881200,2949800,3018400,49475349000,7346236800,34299,34399]) = true := by decide

-- PEEL §7.3 N=12: u+3z = 1/11+15/12
theorem peel_73_N12 : (strictAll 12 44 15 [12,24,36,48,60,72,84,96,67,43,143]) = true := by decide
