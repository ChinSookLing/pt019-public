from fractions import Fraction as F
from math import gcd, floor, ceil
L=[]
P=r'''set_option maxRecDepth 100000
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
'''
L.append(P)
n=[0]
import re
def thm(name,expr,comment):
    expr=re.sub(r"(?<![\w)])(-\d+)",r"(\1)",expr)
    L.append(f"-- {comment}\ntheorem {name} : ({expr}) = true := by decide\n")
lst=lambda l:"["+",".join(map(str,l))+"]"
def pt(x): return x.numerator,x.denominator
# 1 Opus A2 CE: N=15, D3={3..33}, E={146,158,170}; 36 label times m/36 gcd(m,12)=1? labels: x=(k/12+i)/3 -> m/36 with gcd(m,12)=1? m coprime to 6 => all 12 times
D3=list(range(3,34,3)); E=[146,158,170]
ms=[m for m in range(36) if gcd(m,12)==1]
thm("opusA2_D_safe",f"{lst(ms)}.all fun m => safeAll 15 36 m {lst(D3)}","Opus A2: D3 rows closed-safe at 1/15 on all 12 times m/36")
thm("opusA2_all_blocked",f"{lst(ms)}.all fun m => blockedSome 15 36 m {lst(E)}","Opus A2: every time m/36 (gcd(m,6)=1) strictly blocked by E")
thm("opusA2_mother_safe",f"safeAll 15 45 1 {lst(D3+E)}","Opus A2: t=1/45 closed-safe for the full list")
thm("opusA2_mother_2_39",f"safeAll 15 39 2 {lst(D3+E)}","A00 §2.3: 2/39 safe for Opus list")
thm("a00A2var_all_blocked",f"{lst(ms)}.all fun m => blockedSome 15 36 m [2,14,26]","A00 §2.3 variant E=(2,14,26) all 12 times blocked")
thm("a00A2var_2_39",f"safeAll 13 39 2 {lst(D3+[2,14,26])}","A00 §2.3 variant: 2/39 min fold ≥1/13")
D3s=[3*k for k in (1,2,3,6,8,9,10,11,13,14,15)]
thm("a00_short_3_22",f"strictAll 12 22 3 {lst(D3s+[2,14,26])}","A00 §2.3 short-component list: 3/22 min fold >1/12 (child not tight)")
# Opus N=12 control
thm("opus_ctrl_199_582","safeAll 12 582 199 [1,49,97,3,6,9,12,15,18,21,24,27,30]" if False else "true","placeholder")
L.pop()
# Sol §4 table at threshold 1/8 (8r>=D pass)
S1=[1,2,4,6,8,181,183]; S2=[1,104,208,312,416,520,2489]
for nm,V,x,blk in [("sol_1_16",S1,F(1,16),[1]),("sol_9_16",S1,F(9,16),[183]),("sol_3_32",S1,F(3,32),[1,181]),("sol_19_32",S1,F(19,32),[]),
                   ("sol_9_56",S2,F(9,56),[2489]),("sol_3199",S2,F(3199,19912),[312]),("sol_3201",S2,F(3201,19912),[416]),("sol_37_56",S2,F(37,56),[])]:
    a,D=pt(x); ok=[v for v in V if v not in blk]
    e=f"safeAll 8 {D} {a} {lst(ok)}"
    if blk: e+=" && "+" && ".join(f"!(safeAll 8 {D} {a} [{b}])" for b in blk)
    thm(nm,e,f"Sol §4: {x} vetoed exactly by {blk}")
# Fable CE intervals
def fable(nm,N,D,E,I,label0,label1):
    lo,hi=I; ex=[]
    for d in D:
        k=floor(d*lo)
        ex.append(f"arcSafe {N} {d} {k} {lo.numerator} {lo.denominator} {hi.numerator} {hi.denominator}")
    for lab,shift,segs in ((0,F(0),label0),(1,F(1,2),label1)):
        # segs: list of (v,k,(a,b))
        for v,k,(a,b) in segs:
            for x in (a,b):
                ex.append(f"nearLe {N} {v} {k} {x.numerator} {x.denominator} {shift.numerator} {shift.denominator}")
        ex.append(f"flt {segs[0][2][0].numerator} {segs[0][2][0].denominator} {lo.numerator} {lo.denominator}")
        for s1,s2 in zip(segs,segs[1:]):
            ex.append(f"flt {s2[2][0].numerator} {s2[2][0].denominator} {s1[2][1].numerator} {s1[2][1].denominator}")
        ex.append(f"flt {hi.numerator} {hi.denominator} {segs[-1][2][1].numerator} {segs[-1][2][1].denominator}")
    thm(nm," && ".join(ex),f"Fable CE {nm}: D rows safe on closed I; both labels covered by open strict relay segments")
fable("fable_N9",9,[4,6,8,10,12],E,(F(113,2997),F(211,2997)),[(1,0,(F(-1,9),F(1,9)))],
      [(37,20,(F(25,666),F(29,666))),(9,5,(F(7,162),F(11,162))),(37,21,(F(43,666),F(47,666)))])
fable("fable_N8",8,[4,6,8,10],E,(F(2143,5040),F(2321,5040)),
      [(35,15,(F(17,40),F(121,280))),(9,4,(F(31,72),F(11,24))),(35,16,(F(127,280),F(129,280)))],[(1,1,(F(3,8),F(5,8)))])
thm("fable_len_N9","flt 92 2997 98 2997 && flt 98 2997 110 2997 && decide (211-113 = 98)","Fable: length 98/2997 between 92 and 110")
thm("fable_len_N8","decide (2321-2143 = 178) && flt 88 2520 89 2520 && flt 89 2520 106 2520","Fable: 178/5040 = 89/2520 between 88 and 106")
thm("fable_mother_N9","safeAll 9 60 17 [1,4,6,8,9,10,12,37]","Fable N9 list has safe time 17/60")
thm("fable_mother_N8","safeAll 8 160 67 [1,4,6,8,9,10,35]","Fable N8 list has safe time 67/160")
# A00 §1.3 ten-person
C10=[2,4,6,8,10,12,14,17]; ev=[v for v in C10 if v%2==0]
thm("a00_T_even_le71",f"(pairs {lst(ev)}).all fun (v,w) => Tle 10 9 v w 71","A00 §1.3: T(v,w) ≤ 71 for all even pairs (N=10,m=9)")
thm("a00_T_even_eq71",f"(pairs {lst(ev)}).any fun (v,w) => Teq 10 9 v w 71","A00 §1.3: max 71 attained")
thm("a00_ten_pts",f"!(safeAll 10 810 89 {lst(C10+[81])}) && !(safeAll 10 810 91 {lst(C10+[81])}) && safeAll 10 18 11 {lst(C10+[81])}","A00 §1.3: 89/810, 91/810 blocked; 11/18 safe")
for mm in (7,9,15,33):
    Dd=list(range(2,2*(mm-2)+1,2))
    thm(f"a00_family_m{mm}",f"(pairs {lst(Dd)}).all fun (v,w) => Tle {mm+1} {mm} v w {mm*mm-mm-1}",f"A00 §1.4: m={mm}, all even pairs T ≤ m²−m−1")
# §3.3
thm("a00_multi_47_84","safeAll 12 84 47 [2,4,6,8,10,12,14,1,181,183,185]","A00 §3.3: 47/84 safe at 1/12")
# §4.2 B*+ values  (N=9,m=8)
for nm,C,val in (("a00_scale_orig",[2,4,6,9,13,15,27],64),("a00_scale_x3",[2,4,6,27,39,45,81],199)):
    thm(nm,f"((pairs {lst(C)}).all fun (v,w) => Tple 9 8 v w {val} 1) && ((pairs {lst(C)}).any fun (v,w) => Tpeq 9 8 v w {val} 1)",f"A00 §4.2: B*+ = {val}")
# Neon guardrails: all unit endpoints j/m ± 1/(N B) fail; 5/12 child > 1/m and mother ≥1/N
for nm,C,B,m in (("neon_m8",[4,18,30,33,35,37,39],256,8),("neon_m9",[1,6,8,10,11,13,14,16],63,9)):
    N=m+1; Dn=m*N*B
    ends=[j*N*B+s for j in range(1,m) if gcd(j,m)==1 for s in (-1,1)]
    thm(nm+"_ends",f"{lst(ends)}.all fun a => blockedSome {N} {Dn} a {lst(C+[B])}",f"Neon {nm}: all unit endpoints j/m±1/(NB) strictly blocked")
    thm(nm+"_nontight",f"strictAll {m} 12 5 {lst(C)} && safeAll {N} 12 5 {lst(C+[B])}",f"Neon {nm}: 5/12 child >1/m, mother safe")
# GLM witness correction
thm("glm_4_6_9_15","!(strictAll 5 100 7 [4,6,9,15]) && strictAll 5 21 13 [4,6,9,15]","A03/A00: 7/100 fails for (4,6,9,15); 13/21 gives >1/5")
open("SweepCert.lean","w").write("\n".join(L))
print(len(L))
# ---- JOIN补件 (A00 SWEEP-JOIN, ac61a56f) ----
L2=[]
def thm2(name,expr,comment):
    expr=re.sub(r"(?<![\w)])(-\d+)",r"(\1)",expr); L2.append(f"-- {comment}\ntheorem {name} : ({expr}) = true := by decide\n")
K=990; Us=[1,2,3,4,5,7,8]; lo,hi=F(10,63),F(8,45)
ex=[]
for u in Us:
    k=floor(u*lo); ex.append(f"arcSafe 9 {u} {k} {lo.numerator} {lo.denominator} {hi.numerator} {hi.denominator}")
thm2("join1_I_safe"," && ".join(ex),"JOIN §1: on closed I=[10/63,8/45] rows 1,2,3,4,5,7,8 have fold ≥1/9")
ex=[]
for e,j,k in ((1,0,0),(5,1,2),(7,2,5)):
    for z in (lo,hi):
        # x=(z+j)/3 ; e*x near k:  |e*(z/3 + j/3) - k|  with p/q=z/3, shift j/3, threshold strict <1/12 -> use N=13 ≤ check? use exact strict via nearLe with N=12 gives ≤; need strict
        ex.append(f"nearLe 12 {e} {k} {z.numerator} {3*z.denominator} {j} 3")
thm2("join1_I_blocked"," && ".join(ex),"JOIN §1: blockers 1,5,7 for labels 0,1,2 at both ends of I (fold ≤1/12; table gives strict bounds 8/135,13/189,11/135)")
thm2("join1_strict_bounds","flt 8 135 1 12 && flt 13 189 1 12 && flt 11 135 1 12","JOIN §1 table bounds <1/12")
thm2("join1_zstar",f"strictAll 9 {6*K*2//gcd(6,2*K)} {(6*K*2//gcd(6,2*K))//6 + (6*K*2//gcd(6,2*K))//(2*K)} [1,2,3,4,5,7,8,{K}]","JOIN §1: z*=1/6+1/(2K) has min fold >1/9 (L=1)")
thm2("join1_mother",f"safeAll 12 1188 119 {lst([3*u for u in Us+[K]]+[1,5,7])}","JOIN §1: t=119/1188 safe (L=1)")
D2=[3*k for k in range(1,12)]
thm2("join2_blocked",f"{lst(ms)}.all fun m => blockedSome 15 36 m [10,70,130]","JOIN §2: E=(10,70,130) blocks all 12 unit times m/36")
thm2("join2_5_36",f"safeAll 12 36 5 {lst(D2+[10,70])} && !(safeAll 15 36 5 [130])","JOIN §2: 5/36 child fold ≥1/12, B=130 fails")
thm2("join2_mother",f"safeAll 15 1950 269 {lst(D2+[10,70,130])} && safeAll 15 1950 271 {lst(D2+[10,70,130])} && safeAll 13 39 2 {lst(D2+[10,70,130])}","JOIN §2: 269/1950, 271/1950 ≥1/15; 2/39 ≥1/13")
V3=D2+[14,19,52]
thm2("join41_pts",f"!(safeAll 15 780 299 {lst(V3)}) && !(safeAll 15 780 301 {lst(V3)}) && safeAll 14 42 1 {lst(V3)}","JOIN §4.1: 299/780, 301/780 blocked; 1/42 min fold 1/14")
open("SweepCert.lean","a").write("\n"+"\n".join(L2))
print(len(L2))
# ---- BOTH (A00 SWEEP-BOTH, f284074b) ----
L3=[]
def thm3(name,expr,comment):
    expr=re.sub(r"(?<![\w)])(-\d+)",r"(\1)",expr); L3.append(f"-- {comment}\ntheorem {name} : ({expr}) = true := by decide\n")
V9=[2,4,6,7,9,10,12,24]
thm3("both21_blocked","!(safeAll 9 8 1 [24]) && !(safeAll 9 8 5 [24]) && !(safeAll 9 108 13 [9]) && !(safeAll 9 54 7 [7]) && safeAll 9 108 13 [2,4,6,7,10,12,24] && safeAll 9 54 7 [2,4,6,9,10,12,24]","BOTH §2.1: 1/8,5/8 vetoed by 24; 13/108 only by 9; 7/54 only by 7")
thm3("both21_safe",f"safeAll 9 108 67 {lst(V9)} && safeAll 9 27 17 {lst(V9)}","BOTH §2.1: 67/108 and 17/27 safe")
A=[32761,65521,98281,131041,196561,229321,262081,294841,360362,7927919,7927921,15855840]
Bb=[32761,65522,98281,131041,196561,229321,229322,294841,360362,7927919,7927921,15855840]
B=15855840; N=13; lo=F(8648641,95135052); hi=F(8648639,95135028)
ex=[f"arcSafe 12 {v} {floor(v*lo)} {lo.numerator} {lo.denominator} {hi.numerator} {hi.denominator}" for v in A[:-1] if v not in (7927919,7927921)]
# tight rows w±: fold ≥1/12 on closed I with equality at ends: w+ near k from above at lo
for v in (7927919,7927921):
    k=floor(v*lo); ex.append(f"arcSafe 12 {v} {k} {lo.numerator} {lo.denominator} {hi.numerator} {hi.denominator}")
thm3("both46_comp_safe"," && ".join(ex),"BOTH §4.6: every row of 甲 C has fold ≥1/12 on the closed component I")
ex=[f"arcSafe 12 {v} {floor(v*lo)} {lo.numerator} {lo.denominator} {hi.numerator} {hi.denominator}" for v in Bb[:-1]]
thm3("both46_comp_safe_B"," && ".join(ex),"BOTH §4.6: same component for 乙 list")
k=round(B*lo)
thm3("both46_B_blocked",f"nearLe 14 {B} {k} {lo.numerator} {lo.denominator} 0 1 && nearLe 14 {B} {k} {hi.numerator} {hi.denominator} 0 1","BOTH §4.6: B within 1/14 (<1/13) of the same integer on all of I")
tm=F(1,11)-F(1,13*B); tp=F(1,11)+F(1,13*B)
def ptchk(L,t,blocked):
    D=t.denominator*2; a=(t+F(1,2)).numerator*(D//(t+F(1,2)).denominator)
    return (f"!(safeAll 13 {D} {a%D} {lst(blocked)})" if blocked else f"safeAll 13 {D} {a%D} {lst(L)}")
thm3("both46_jia",f"{ptchk(A,tm,[65521])} && {ptchk(A,tp,[65521])} && {ptchk(A,tm,[262081])} && {ptchk(A,tp,[262081])}","BOTH §4.6: 甲 half-shifted ends both blocked by 65521 and by 262081")
thm3("both46_yi",f"{ptchk(Bb,tm,[])} && {ptchk(Bb,tp,[])}","BOTH §4.6: 乙 half-shifted ends both safe")
thm3("both46_quarter",f"safeAll 4 4 1 {lst(A[:-1])} && safeAll 4 4 1 {lst(Bb[:-1])}","BOTH §4.5: x′=1/4 child min fold ≥1/4 for both lists")
thm3("both5_13_108","safeAll 9 108 13 [1,4,5,6,7,11,13,24]","BOTH §5: 13/108 safe for (1,4,5,6,7,11,13,24)")
open("SweepCert.lean","a").write("\n"+"\n".join(L3))
# ---- REUSE (A00 SWEEP-REUSE, e32db156) ----
L4=[]
def fd(x):
    x=x%1; return min(x,1-x)
def thm4(name,expr,comment):
    L4.append(f"-- {comment}\ntheorem {name} : ({expr}) = true := by decide\n")
def pt(t):
    return t.denominator, t.numerator % t.denominator
from math import lcm
th=F(1,9); V=[1,4,5,6,7,11,13]
ex=[]
for k in (3,9,15,21):
  for j in (0,1):
    for s in (-1,1):
      t=F(k,24)+s*th/24+F(j,2); D,a=pt(t)
      bl=[v for v in V if fd(v*t)<th]; nb=[v for v in V if v not in bl]
      ex.append(f"blockedSome 9 {D} {a} {lst(bl)}" if bl else f"safeAll 9 {D} {a} {lst(V)}")
      if nb and bl: ex.append(f"safeAll 9 {D} {a} {lst(nb)}")
thm4("reuse1_table"," && ".join(ex),"REUSE §1: N=9 (1,4,5,6,7,11,13,24) directed blocker table at k=3,9,15,21, q=2")
thm4("reuse1_times","safeAll 9 108 13 [1,4,5,6,7,11,13,24] && safeAll 9 108 95 [1,4,5,6,7,11,13,24]","REUSE §1: 13/108 and 95/108 safe")
thm4("reuse1_N8","blockedSome 8 448 287 [3] && safeAll 8 448 287 [1,2,4,5,6,56] && blockedSome 8 448 289 [3] && safeAll 8 448 289 [1,2,4,5,6,56]","REUSE §1: N=8 (1..6,56), 9/14±1/448 blocked only by 3")
l=11;T=25;N=13;L=lcm(*[a for a in range(1,N+1) if a!=l]);B=400*l*l*L*T
low=[2+l*L]+[1+L*(((i-1)*pow(L,-1,l))%l) for i in range(2,l-1)]
V4=low+[B//2-1,B//2+1,B]; t=F(B//l,B)+F(2,3*B); D,a=pt(t)
thm4("reuse4_t",f"strictAll 13 {D} {a} {lst(V4)}","REUSE §4.6: ell=11,T=25: t=5405400001/59459400000 strictly safe")
Q=11;N6=10;B6=lcm(*range(1,2*N6+1));V6=[1,B6]+[B6-d for d in [2]+[1+Q*i for i in range(Q-5)]]
t=F(pow(3,-1,Q),Q)-F(1,N6*B6); D,a=pt(t)
thm4("reuse6_t",f"safeAll 10 {D} {a} {lst(V6)}","REUSE §6: Q=11 family, t=j/Q-1/(NB) safe")
open("SweepCert.lean","a").write("\n"+"\n".join(L4)); print(len(L4))
# ---- AB (A00 SWEEP-AB, bd9e86a3) ----
L5=[]
def thm5(name,expr,comment):
    L5.append(f"-- {comment}\ntheorem {name} : ({expr}) = true := by decide\n")
T=25;B=4324320*T;S=[1,2,-8,4,5,39,7,19,9,32];C=[7]+[B//2+c for c in S];V=C+[B]
t=F(1,11)+F(2,3*B)+F(2,3);D,a=pt(t)
thm5("ab2_t",f"strictAll 13 {D} {a} {lst(V)}","AB §2.2: T=25, t=122850001/162162000 strictly safe")
thm5("ab2_x0",f"strictAll 12 11 1 {lst(C)}","AB §2: x0=1/11 strictly child-safe")
C3=[2,3]+list(range(6,27,2))
thm5("ab33_x","safeAll 14 28 1 "+lst(C3)+" && blockedSome 15 28 1 [29] && blockedSome 15 28 1 [55]","AB §3.3: x=1/28 child-safe; B=29,55 block origin")
ex=[]
for Bv,ends in ((29,((-1,[2]),(1,[26]))),(55,((-1,[]),(1,[26])))):
    k=round(Bv*F(1,28))
    for s,bl in ends:
        tt=(k+F(s,15))/Bv; D,a=pt(tt)
        ex.append(f"blockedSome 15 {D} {a} {lst(bl)}" if bl else f"safeAll 15 {D} {a} {lst(C3+[Bv])}")
thm5("ab33_ends"," && ".join(ex),"AB §3.3: B=29 both ends blocked (2 / 26); B=55 left end 29/825 safe")
thm5("ab33_x2","safeAll 15 28 15 "+lst(C3+[29])+" && safeAll 15 28 15 "+lst(C3+[55]),"AB §3.3: x'=15/28 passes both inputs")
tt=(1+F(1,6))/40; D,a=pt(tt)
thm5("ab33_N6",f"safeAll 5 35 1 [7,8,10,28] && blockedSome 6 35 1 [40] && safeAll 6 {D} {a} [7,8,10,28,40]","AB §3.3: N=6 (7,8,10,28;40) x=1/35, right end 7/240 safe")
thm5("ab43_x","strictAll 10 5670 1279 [3,6,91,92,94,95,97,98] && safeAll 10 5670 1279 [3,6,91,92,94,95,97,98,567]","AB §4.3: m=9 x=1279/5670 child strict, mother safe (B equality)")
open("SweepCert.lean","a").write("\n"+"\n".join(L5)); print(len(L5))
