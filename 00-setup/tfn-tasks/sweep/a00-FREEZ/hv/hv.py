# A03 independent checks for FREEZ (no import of free.py)
import random
from fractions import Fraction as F
from math import gcd, lcm
def ok(N,w,t): x=(w*t)%1; return N*min(x,1-x)>=1
def good(N,V,t): return all(ok(N,w,t) for w in V)
out=[]
random.seed(20261227)
# 1. §1 table: t=1/2+1/(NG)
bad=0;tot=0
for it in range(20000):
    N=random.randint(4,30); G=random.randint(1,500); t=F(1,2)+F(1,N*G)
    typ=random.random()
    if typ<0.4:
        lo=-(-G//2)*2 if G%2 else G
        w=random.randrange(G,(N-1)*G+1)
        if w%2: continue
    elif typ<0.7:
        hi=(N-2)*G//2
        if hi<1: continue
        w=random.randint(1,hi)
        if w%2==0: continue
    else:
        lo=-(-(N+2)*G//2); hi=(3*N-2)*G//2
        w=random.randint(lo,hi)
        if w%2==0: continue
    tot+=1
    # also random congruent replacement mod 2NG
    w2=w+random.randint(0,50)*2*N*G; w3=random.randint(1,50)*2*N*G-w
    for x in (w,w2,w3):
        if x>0 and not ok(N,x,t): bad+=1
out.append(f'sec1 band rows {tot} (x3 incl congruent/anti), fail {bad}')
# boundary check: just outside the bands should sometimes fail (sanity)
# 2. §1 (1) dyadic offsets
bad=0;tot=0
for it in range(3000):
    h=random.randint(0,3); N=random.randint(2*2**h+2,40)
    G=random.randint(N**2,N**3); H=N*G; A=2
    if 2**h*A>=H: continue
    ts=[F(H+2**j*A,2*H) for j in range(h+1)]
    hiE=(N-1)*G//2**h
    if hiE<G: continue
    V=[]
    for _ in range(random.randint(1,N-1-h) if N-1-h>=1 else 0):
        if random.random()<0.5:
            w=random.randrange(G,hiE+1); w+=w%2
            if w>hiE: w-=2
        else:
            w=random.randint(1,max(1,(N-2)*G//2**(h+1))); w|=1
            if 2**(h+1)*w>(N-2)*G: continue
        V.append(w)
    if not all(good(N,V,t) for t in ts): continue  # condition must hold
    ex=[random.randrange(1,10**12)|1 for _ in range(h)]
    tot+=1
    if not any(good(N,V+ex,t) for t in ts): bad+=1
out.append(f'sec1 (1) dyadic: {tot} tables with h free odd rows, fail {bad}')
# 3. §6 family
for N in (7,8,9,10):
    G=12*N*lcm(*range(1,2*N+1)); V=[1]+[G+i for i in range(N-3)]+[N*G//2+1]
    t0=F(1,2)+F(1,N*G); t1=F(1,2)+F(2,N*G)
    out.append(f'sec6 N={N} rows {len(V)} t0 {good(N,V,t0)} t1 {good(N,V,t1)}')
# 4. §4 46-person witness
N=46; U=12*46*lcm(*[j for j in range(1,93) if j!=47])
V=[1,2,3,4,5]
for s,L in [(U,23),(U+1,5),(U+3,4),(U+5,4),(U+7,4)]:
    V+= [s*2**i for i in range(L)]
t=F(5469373668173721935847133753563554329187282443,39724924537261769849837076736408973548820889600)
from functools import reduce
out.append(f'sec4 rows {len(V)} gcd40 {reduce(gcd,V[5:])} mult47 {any(v%47==0 for v in V)} ord2mod47 {min(e for e in range(1,47) if pow(2,e,47)==1)} D3 {good(N,V,t)} slack {min(N*min((t.numerator*w)%t.denominator, t.denominator-(t.numerator*w)%t.denominator)-t.denominator for w in V)}')
# 5. §7 examples
for N,V,t in [(6,[1,1995840,4989605,8981281,9979200],F(3,13)),(5,[1,151200,172804,423365],F(189001,378000))]:
    D=t.denominator;a=t.numerator
    out.append(f'sec7 N={N} {t} D3 {good(N,V,t)} res {[min(a*w%D,D-a*w%D) for w in V]}')
# 6. §7 infinite family N=212: core 1..m-2, extra M, m+1, 4m; only 71/212 survives
m=210;s=70;N=212;M=209
core=list(range(1,m-1)); ext=[M,m+1,4*m]
u=F(s,M); l=u-F(1,M*N); r=u+F(3,M*N*(M-3))
out.append(f'sec7 fam: u safe core@1/(k+1)? {all(N*0+ (min((w*u)%1,1-(w*u)%1)>=F(1,M)) for w in core)} l={l} r={r} r-l={r-l} 71/212 all {good(N,core+ext,F(71,212))} mid of [l,r] all {good(N,core+ext,(l+r)/2)}')
# 7. §3 prefix count vs brute force
def T(P,Fv,y): return Fv*(y//P)+min(Fv,y%P)
def Mc(P,R,x): return T(P,2*R-1,x+R-1)
bad=0
for it in range(3000):
    N=random.randint(2,9); w=random.randint(1,30); R=random.randint(1,6); D=N*w*R; P=N*R
    a=random.randint(0,3*D); b=a+random.randint(0,2*D)
    brute=sum(1 for x in range(a,b) if not ok(N,w,F(x,D)))
    if brute!=Mc(P,R,b)-Mc(P,R,a): bad+=1
out.append(f'sec3 prefix count vs brute 3000 cases, mismatch {bad}')
print('\n'.join(out))
