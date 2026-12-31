# Hesper exact spot checks, AB batch 4 (Sc 301-349). Fractions only; finite checks of stated numbers.
from fractions import Fraction as F
from math import gcd, floor, ceil, factorial, prod
import itertools
res=[]
def ok(tag,cond,info=''):
    res.append((tag,bool(cond),info)); print(('PASS ' if cond else 'FAIL ')+tag+(' | '+str(info) if info else ''))
def nd(x): x=x-floor(x); return min(x,1-x)
def safe_set(V,N,lo=F(0),hi=F(1)):
    """closed components of {t in [lo,hi]: all ||vt||>=1/N} (covered set = union of open arcs)."""
    iv=[]
    for v in V:
        for k in range(floor(v*lo)-1, ceil(v*hi)+2):
            a,b=F(N*k-1,N*v),F(N*k+1,N*v)
            if b>lo and a<hi: iv.append((a,b))
    iv.sort(); comps=[]; cur=lo
    # sweep: open intervals (a,b); uncovered points are closed
    reach=lo; started=False
    pts=[]
    x=lo
    for a,b in iv:
        if a>=x:   # [x,a] uncovered (closed, a itself uncovered since open)
            comps.append((x,min(a,hi)))
        x=max(x,b) if b>x else x
        if a>=x: pass
    if x<=hi: comps.append((x,hi))
    # x after interval is b (uncovered since open) -> handled by comps start at x
    return [c for c in comps if c[0]<=c[1]]
def safe(V,N,t): return all(nd(v*t)>=F(1,N) for v in V)
V8=[2,6,7,9,12,16,20]
# Sc303
T=[F(1,5),F(21,80),F(3,10),F(4,11),F(9,32)]; A=[2,6,9,12,16]
ok('303 A-min',[min(nd(v*t) for v in A) for t in T]==[F(1,5),F(3,20),F(1,5),F(2,11),F(5,16)])
d7=[nd(7*(T[(i+1)%5]-T[i])) for i in range(5)]; d20=[nd(20*(T[(i+1)%5]-T[i])) for i in range(5)]
ok('303 shifts', d7==[F(7,16),F(21,80),F(49,110),F(149,352),F(69,160)] and d20==[F(1,4),F(1,4),F(3,11),F(31,88),F(3,8)],(d7,d20))
E_=[(i,j) for i,j in itertools.combinations(range(5),2) if nd(7*(T[j]-T[i]))>=F(1,4) and nd(20*(T[j]-T[i]))>=F(1,4)]
ok('303 conflict graph = exactly C5 (triangle-free)', sorted(E_)==sorted([(0,1),(1,2),(2,3),(3,4),(0,4)]),E_)
ok('303 info: times 21/80 and 4/11 are real V8 safe times (argument is under the permanent hypothesis; consistent)', [safe(V8,8,t) for t in T]==[False,True,False,True,False])
# Sc306
R1=[F(1,12),F(1,3),F(7,12),F(5,6)]; R2=[F(1,6),F(5,12),F(2,3),F(11,12)]
ok('306 speed 8 at 1/3 on all 8 times',all(nd(8*t)==F(1,3) for t in R1+R2))
# Sc313
I=(F(5,27),F(26,135)); L=I[1]-I[0]
ok('313 L=1/135, vL',L==F(1,135) and [v*L for v in (15,17,19)]==[F(1,9),F(17,135),F(19,135)])
# Sc314 standard8 isolated safe points 1/8,5/8 (half circle 1/8 only; 5/8 mirror of 3/8)
S8=safe_set(range(1,8),8)
ok('314 standard8 safe set = isolated points', S8==[(F(1,8),F(1,8)),(F(3,8),F(3,8)),(F(5,8),F(5,8)),(F(7,8),F(7,8))] or all(a==b for a,b in S8),S8)
# Sc318
I=(F(7,18),F(113,270)); ok('318 L=4/135, cuts inside', I[1]-I[0]==F(4,135) and I[0]<F(2,5)<I[1] and I[0]<F(7,17)<I[1])
ok('318 W15=4/135', F(2*2,9*15)==F(4,135))
ok('318 89/2907 and diff 43/43605', F(5,171)+F(4,2907)==F(89,2907) and F(89,2907)-F(4,135)==F(43,43605))
ok('318 5/171 = gamma_19 = (N-2p)/(N*19)', F(9-4,9*19)==F(5,171))
# Sc320
I1=(F(17,80),F(15,64)); I2=(F(17,64),F(23,80))
ok('320 lengths 7/320, L=3/40, G=1/32', I1[1]-I1[0]==F(7,320)==I2[1]-I2[0] and I2[1]-I1[0]==F(3,40) and I2[0]-I1[1]==F(1,32))
ok('320 gamma_9=1/18 (min of 1/14,1/18); 1/9>1/16', F(4,8*9)==F(1,18) and F(1,9)>F(1,16))
SV=safe_set(V8,8)
def inter(a,b): return [(max(a,c),min(b,d)) for c,d in SV if max(a,c)<=min(b,d)]
ok('320 common origin: real times (x+1)/2 have safe components for x in I1 and I2', inter((I1[0]+1)/2,(I1[1]+1)/2)==[(F(97,160),F(79,128))] and inter((I2[0]+1)/2,(I2[1]+1)/2)==[(F(81,128),F(103,160))])
# Sc324
c=lambda a: F(a,15)
off=F(1,12)-F(1,15)+F(10,17)-F(7,12)
ok('324 centre offsets 28->12 identical (1/84) and shifted by 1/2', F(1,12)-F(2,28)==F(7,12)-F(16,28)==F(1,84) and F(16,28)-F(2,28)==F(1,2)==F(7,12)-F(1,12))
ok('324 15d-17a = 255*off = 11/2', 255*off==F(11,2))
# Sc333
bad=[(N,q,r,k) for N in range(2,121) for q in range(N//2+1,N+1) for r in range(q+1,N+1) for k in range(1,4*N) if (k*q)%r==0 and k*(N-q)<N]
ok('333 N/2<q<r<=N, r|kq => k(N-q)>=N (N<=120)', not bad, bad[:3])
# Sc335
ok('335 gap 33/160..5/24 length 1/480', F(5,24)-F(33,160)==F(1,480))
SV8=safe_set(V8,8,F(0),F(1,2))
ok('335 [33/160,5/24] is a V8 safe component', (F(33,160),F(5,24)) in SV8, SV8)
# Sc342/345
ok('342 13/32 isolated V8 safe point', (F(13,32),F(13,32)) in SV8)
ok('342 12t,20t', 12*F(13,32)==5-F(1,8) and 20*F(13,32)==8+F(1,8))
ok('342 supply 7/24', F(1,24)+F(1,8)+F(1,8)==F(7,24) and F(1,2)>F(7,24) and F(41,112)<=F(63,112))
K=(F(13,32),F(23,56)); ok('345 |K|=1/224, uncovered in K only left endpoint', K[1]-K[0]==F(1,224) and [c for c in SV8 if c[1]>=K[0] and c[0]<=K[1]]==[(F(13,32),F(13,32))])
ok('345 K ends 2/5+1/(8*20), 3/7-1/(8*7)', K==(F(2,5)+F(1,160),F(3,7)-F(1,56)))
# Sc343
ok('343 (5,6) t=1/15 safe, 1/3,2/5', nd(5*F(1,15))==F(1,3) and nd(6*F(1,15))==F(2,5) and safe([5,6],3,F(1,15)))
V2=[1,5,6,7,8,11,13]; S2=safe_set(V2,8,F(0),F(1,2))
ok('343 N=8 table: half-circle safe set = [49/104,23/48], len 5/624', S2==[(F(49,104),F(23,48))] and F(23,48)-F(49,104)==F(5,624), S2)
# Sc346 N=4 V=(12,13,48): gap counts per K
V3=[12,13,48]; S3=safe_set(V3,4,F(0),F(1,2))
for (a,b,G) in [(F(1,48),F(11,48),5),(F(13,48),F(5,16),1),(F(17,48),F(23,48),1)]:
    ok(f'346 K=[{a},{b}] G={G}', len([cc for cc in S3 if cc[1]>=a and cc[0]<=b])==G, [cc for cc in S3 if cc[1]>=a and cc[0]<=b])
# Sc348
V6=[180,254,311,402,1080]
ok('348 401/1524, 437/1524 safe; K ends', safe(V6,6,F(401,1524)) and safe(V6,6,F(437,1524)) and (F(1,4)+F(1,6*180),F(1,3)-F(1,6*180))==(F(271,1080),F(359,1080)))
# Sc341
N=10**6; pr=[2,3,5,7,11,13,17]
ok('341 primorial 510510<=1e6<9699690', prod(pr)==510510<=N<510510*19)
hb=F(N,16)*prod(F(p-1,p) for p in pr); ok('341 h>192000000/17017 => h>=11283', hb==F(192000000,17017) and ceil(hb)==11283 and hb!=11283, hb)
def primes(n): return [p for p in range(2,n+1) if all(p%d for d in range(2,int(p**.5)+1))]
P=primes(200); badw=[]
for n in list(range(2,5000))+[10**6,10**9]:
    m=0;pp=1;prd=F(1)
    while m<len(P) and pp*P[m]<=n: pp*=P[m]; prd*=F(P[m]-1,P[m]); m+=1
    lg=n.bit_length()-1
    if prd < F(1,1+lg): badw.append(n)
ok('341 weak form prod>=1/(1+floor log2 N)', not badw, badw[:5])
# Sc349 N=32 family
N=32;Lc=1
for i in range(1,N+1): Lc=Lc*i//gcd(Lc,i)
P_=1475739525940236026870400; D=2**32; M=P_*P_; B=2*N
ok('349 lcm(1..32)=144403552893600, P multiple, P>=1e4 N^7 D, P minimal', Lc==144403552893600 and P_%Lc==0 and P_>=10000*N**7*D and P_-Lc<10000*N**7*D)
Vf=[M,B*M]+[(2*B*i+1)*M+i*P_+1 for i in range(1,N-2)]
ok('349 31 distinct speeds, gcd 1, all >N', len(set(Vf))==31==N-1 and gcd(M,(2*B+1)*M+P_+1)==1 and min(Vf)>N)
S=sum(Vf); ok('349 S matches ceiling.csv, S<1e54<bound', S==121465015896106060791005039699264706595347899116464029 and S<10**54 and S< F(factorial(N)*factorial(N-1),2**(N-1)))
th=F(B+1,2*B); Z=P_//(16*N)
for k,l in [(0,0),(Z-1,Z-1),(0,Z-1),(Z-1,0),(Z//2,Z//3)]:
    t=F(k*P_+l,1)/M+th/M
    ok(f'349 lonely t_(k,l) k={k if k<10 else "Z-1/~"} safe & <1/2', 0<t<F(1,2) and safe(Vf,N,t))
ok('349 size32/multiple32 Lean constants', 1475739525940236026870400%144403552893600==0 and 10000*32**7*4294967296<=1475739525940236026870400)
print(sum(r[1] for r in res),'/',len(res),'PASS')
