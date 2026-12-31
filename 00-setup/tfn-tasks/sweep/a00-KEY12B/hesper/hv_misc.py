"""A03 Hesper: KEY-12B checks (1) H(N) values, (3) (1,2,37) example, (4) named-table first children,
(5) endpoint completeness by exact interval complement, (6) box counts. Own code, exact."""
from fractions import Fraction as Fr
from math import gcd
from itertools import product
from functools import reduce
def F(x,d): r=x%d; return min(r,d-r)
def d3(n,W,a,d): return all(n*F(a*w,d)>=d for w in W)
out=[]
# (1)
txt={2:1,3:3,4:36,5:1000,6:50625,7:4084101,8:481890304}
H={N:(N*(N-1)//2)**(N-2) for N in range(2,9)}
U={N:(N*(N-1))**(N-2) for N in (4,5,6)}
out.append(f"(1) H(N)=(N(N-1)/2)^(N-2): {H}; matches text: {H==txt}; uniform Q=N(N-1): {U} (text 144, 8000, 810000: {U=={4:144,5:8000,6:810000}})")
# streaming pigeonhole, author's tie conventions (p = first max, j = first min ratio)
def split(W,Q,early=4096):
    m=len(W); M=max(W); box=Q**(m-1); p=W.index(M)
    lim=box+1 if M>box else min(M,early)
    seen={}
    for y in range(lim):
        code=tuple(Q*(y*w%M)//M for k,w in enumerate(W) if k!=p)
        if code in seen: x=seen[code]; break
        seen[code]=y
    else: return None
    Uv=[y*w%M-x*w%M for w in W]
    if max(Uv)<=0: x,y=y,x; Uv=[-u for u in Uv]
    b=y-x
    cand=[k for k in range(m) if Uv[k]>0]
    j=min(cand,key=lambda k:Fr(Uv[k],W[k]))
    P=M+W[j]; R=Uv[j]; V=[P*u-R*w for u,w in zip(Uv,W)]
    C=[abs(v)//M for k,v in enumerate(V) if k!=j]
    return dict(M=M,box=box,x=x,y=y,b=b,U=Uv,j=j,P=P,R=R,V=V,C=C,guaranteed=M>box)
def lift(W,s,a,d):
    c=(2*a*s['P']+d)//(2*d); E=c*d-a*s['P']; D=s['M']*d; T=c*s['b']*d-a*s['R']
    return T%D,D,c,E
# (3)
W=[1,2,37]; s=split(W,6)
A,D,c,E=lift(W,s,1,3)
out.append(f"(3) (1,2,37) Q=6: x,y={s['x']},{s['y']} U={s['U']} j={s['j']} P={s['P']} R={s['R']} V={s['V']} C={s['C']}; child 1/3 folds {[F(x,3) for x in s['C']]} (3*F>=3: {d3(3,s['C'],1,3)}); c={c} A={A} D={D} parent folds {[F(A*w,D) for w in W]} min 4F-D={min(4*F(A*w,D)-D for w in W)}")
# (4)
named={
'X':[1,1182266884102822267511361600,1182266884102822267511361602,2364533768205644535022723200,2364533768205644535022723203,3546800652308466802534084805,4729067536411289070045446407],
'M7':[164249358725037825439200,328498717450075650878400,492748076175113476317610,656997434900151301756802,1149745511075264778074402,1149745511075264778074405],
'M8':[1182266884102822267511361600,1182266884102822267511361623,2364533768205644535022723200,2364533768205644535022723216,4729067536411289070045446425,5911334420514111337556808017,8275868188719755872579531216],
'Neon9':[12252240,24504480,36756722,61261201,73513443,85765684,98017923,110270162],
'Puck10':[232792560,465585120,931170241,1163962801,1396755366,1629547926,1862340485,2095133044,2327925603]}
listed={'X':[5,9,18,3,2,1],'M7':[15,30,40,85,55],'M8':[33,243,66,126,168,39],'Neon9':[5,10,19,8,21,33,11],'Puck10':[7,14,9,16,72,65,39,13]}
for name,W in named.items():
    g=reduce(gcd,W); Wp=[w//g for w in W]; n=len(W)+1
    for mode,Q in (('small',n*(n-1)//2),('uniform',n*(n-1))):
        s=split(Wp,Q)
        C=s['C']; gc=reduce(gcd,C); Ct=[c//gc for c in C]
        out.append(f"(4) {name} {mode}: N={n} gcd(W)={g} M>box={s['guaranteed']} (box {s['box']}) x,y={s['x']},{s['y']} b={s['b']} j={s['j']} child rows {len(C)} all<M {max(C)<s['M']} raw child C {C} == listed (author column = raw C of outermost step) {C==listed[name]}; gcd(C)={gc}")
# (5)+(6) exact safe set as complement of open unsafe intervals
def safe_exists(n,W):
    iv=[]
    for w in W:
        for k in range(0,w+1):
            iv.append((Fr(k,w)-Fr(1,n*w),Fr(k,w)+Fr(1,n*w)))
    iv.sort()
    cur=Fr(0)   # everything < cur (and cur itself if covered strictly) handled
    # covered open set union; find a point in (0,1) not in union
    lo=None
    reach=Fr(-1); 
    for a,b in iv:
        if a>=reach and reach>=0 and reach<1 and reach>0:
            return True  # reach is a point not covered (open intervals), reach in (0,1)
        if a>reach and reach<1 and a>0 and reach>=0: return True
        reach=max(reach,b)
    return False
def endpoint_exists(n,W):
    for w in sorted(set(W)):
        for k in range(w):
            if 2*(n*k+1)>n*w: break
            if d3(n,W,n*k+1,n*w): return True
    return False
def brute_small_den(n,W,dmax):
    return any(d3(n,W,a,d) for d in range(2,dmax+1) for a in range(1,d))
mism=0; tot=0; nos=0
for W in product(range(1,37),repeat=3):
    tot+=1
    e=endpoint_exists(4,W); s_=safe_exists(4,W)
    if e!=s_: mism+=1
    if not s_: nos+=1
out.append(f"(5) N=4, all ordered tables in [1,36]^3: {tot}; endpoint-time exists vs exact interval-complement safe set nonempty: mismatches {mism}; tables with no safe time {nos} (equivalence vacuous here since all pass)")
# non-vacuous stress: thresholds 1/n with more rows than n-1 (some tables fail)
for n,rows,Hh in ((5,3,24),(6,3,20),(4,4,14),(5,4,10)):
    mm=0; t2=0; fail=0
    for W in product(range(1,Hh+1),repeat=rows):
        if list(W)!=sorted(W): continue
        t2+=1; e=endpoint_exists(n,W); s_=safe_exists(n,W)
        mm+=(e!=s_); fail+=(not s_)
    out.append(f"(5b) threshold 1/{n}, {rows} rows, sorted tables in [1,{Hh}]: {t2}; safe set empty for {fail}; endpoint vs interval mismatches {mm}")
for n,Hn in ((2,1),(3,3)):
    allp=all(safe_exists(n,W) and endpoint_exists(n,W) for W in product(range(1,Hn+1),repeat=n-1))
    out.append(f"(6) N={n} box [1,{Hn}]^{n-1}: {Hn**(n-1)} ordered tables, all have a D3 time (interval method + endpoint): {allp}")
out.append(f"(6) N=4 box [1,36]^3: 46656 ordered tables = 36^3 {36**3==46656}; all have a safe time: {nos==0}")
print("\n".join(out))
