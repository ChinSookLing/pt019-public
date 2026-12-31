# A03 independent spot checks for RISEZ (does not import solve.py)
import random, sys
from math import gcd, lcm
from fractions import Fraction as Fr
def isprime(s): return s>=2 and all(s%i for i in range(2,int(s**.5)+1))
def ok(n,w,a,D): r=a*w%D; return n*min(r,D-r)>=D
def good(n,V,a,D): return all(ok(n,w,a,D) for w in V)
def cands(n):
    S=n+1
    for d in range(2,n+1):
        yield 1,d
        for k in (2,4): yield k*n+1,k*n*d
        for k in (3,4): yield k*n-1,k*n*d
    for k in range(2,n+1):
        for j in range(k):
            if (S*j+1)%k==0: yield n*j+1,n*k
def find(n,V):
    for a,D in cands(n):
        if 0<a<D and good(n,V,a,D): return a,D
def bnd(n): return max(15*n//7,(9*n-120)//4)
def prime_br(n,V): S=n+1; return len(V)<n and isprime(S) and all(w%S for w in V)
def diff_br(n,V):
    T=set(V); S=n+1
    return n not in T and not any(n//6<=b<n and b+S in T for b in T)
out=[]
if __name__!="__main__": pass
# 1. random tables in each branch, adversarial-ish: include many multiples
random.seed(20261226)
cnt={'prime':0,'diff':0,'fail':0}; tried=0
for it in range(6000):
    n=random.randint(44,160); B=bnd(n); S=n+1
    m=random.choice([n-1, n-1, random.randint(1,n-1), n+20])  # diff branch allows >N-1 rows
    mode=random.random()
    if mode<0.4: pool=list(range(1,B+1))
    elif mode<0.7: pool=[w for w in range(1,B+1) if w>n//2]
    else: pool=[w for w in range(1,B+1) if any(w%d==0 and w//d in (1,2,3) for d in range(max(2,n//3),n+1))]
    V=sorted(set(random.choice(pool) for _ in range(m)))
    if random.random()<0.5:  # repair to diff branch
        V=[w for w in V if w!=n]; T=set(V)
        V=[w for w in V if not (n//6<=w<n and w+S in T)]
    p=prime_br(n,V) and len(V)<=n-1; d=diff_br(n,V)
    if not V or max(V)>B or not (p or d): continue
    tried+=1
    r=find(n,V)
    if r is None: cnt['fail']+=1; out.append(f'FAIL n={n} V={V}')
    else:
        if p: cnt['prime']+=1
        if d: cnt['diff']+=1
        assert r[1]<=4*n*n
out.append(f'random: tried {tried} {cnt}')
# 2. §2 forced residues: prime-branch tables where no shift candidate works must hit all residues 1..N-1
bad=0;seen=0
for it in range(3000):
    n=random.choice([46,52,58,60,66,70,72,78,82,88,96,100,102,106,108]); S=n+1; B=15*n//7
    V=sorted(set(random.randint(1,B) for _ in range(n-1))); V=[w for w in V if w%S]
    sh=[(n*j+1,n*k) for k in range(2,n+1) for j in range(k) if (S*j+1)%k==0]
    if any(good(n,V,a,D) for a,D in sh): continue
    seen+=1
    if set(w%S for w in V)!=set(range(1,n)): bad+=1
out.append(f'sec2 all-shift-fail tables {seen}, residue-miss {bad}')
# 3. §7.1
n=46; V71=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,24,25,26,27,28,30,31,32,34,35,36,37,38,39,40,41,42,46,47,66,79,83,86,87,88,89,90,91,94]
C=list(cands(n))
out.append(f'7.1 len {len(V71)} max {max(V71)} bound {bnd(n)} cands {len(C)} anygood {any(good(n,V71,a,D) for a,D in C)} 5/48 {good(n,V71,5,48)} minres {min(min(5*w%48,48-5*w%48) for w in V71)}')
lo=Fr(3,29)+Fr(1,46*87); hi=Fr(2,19)-Fr(1,46*38)
out.append(f'7.1 farey nbrs det {2*29-3*19} mid in seg {lo<=Fr(5,48)<=hi}')
# 4. §7.2 N=46
S=47; Lp=12*n*lcm(*[d for d in range(1,2*n+1) if d!=S])
V72=[1]+[k*Lp for k in range(1,n-1)]
mains=any(good(n,V72,a,D) for a,D in C)
mids=False
for Q in range(n+1,2*n+1):
    for a in range(1,Q):
        if gcd(a,Q)==1 and good(n,V72,a,Q): mids=True
t=Fr(1,2)+Fr(1,n*Lp); a,D=t.numerator,t.denominator
out.append(f'7.2 len {len(V72)} gcd {gcd(*V72)} Smult {any(w%S==0 for w in V72)} mains {mains} mids {mids} half-time {good(n,V72,a,D)}')
# 5. §8 rows
for nn,V,a,D in [(7,[2,6,8,10,13,14],15,56),(46,list(range(2,47)),2071,2116)]:
    out.append(f'sec8 n={nn} {a}/{D} ok {good(nn,V,a,D)} slack {nn*min(min(a*w%D,D-a*w%D) for w in V)-D}')
# 6. §4/§5 arithmetic for all N 44..5000
badA=0
for N in range(44,5001):
    S=N+1;d=3*N//7;x=3*d-S;B=15*N//7
    if not(2<=x and N//6<=x<N and d<=2*x<=N and B<=4*(N-d) and B<=3*(N-x)): badA+=1
out.append(f'sec4 interval arithmetic N=44..5000 bad {badA}')
badB=0
for N in range(60,20001):
    S=N+1; t=1
    while 30*t*3<=N: t*=3
    z0=-(-2*N//(5*t))
    while (z0-S)%2: z0+=1
    if not(0<z0<=38 and 2*N<=5*t*z0 and 2*t*z0<=N): badB+=1
out.append(f'sec5 seed N=60..20000 bad {badB}')
print('\n'.join(out))
