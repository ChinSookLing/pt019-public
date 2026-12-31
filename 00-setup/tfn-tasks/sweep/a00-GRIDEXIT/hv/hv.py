from fractions import Fraction as F
import itertools, random
def nd(x): x%=1; return min(x,1-x)
def ok(N,V,t): return all(N*nd(v*t)>=1 for v in V)
N=7;C=[1,4,5,6,7];B=11
print('4/13 safe for full table:',ok(7,C+[B],F(4,13)),' folds',[min(v*4%13,13-v*4%13) for v in C+[B]])
# segments
def segs(V,n):
    iv=[(F(0),F(1,2))]
    for w in V:
        new=[]
        for j in range(w):
            lo,hi=F(n*j+1,n*w),F(n*j+n-1,n*w)
            for a,b in iv:
                L,R=max(a,lo),min(b,hi)
                if L<=R:new.append((L,R))
        iv=new
    return iv
print('X (1/6) left half:',segs(C,6)); print('Y (1/7) left half:',segs(C,7))
print('Z full:',[s for s in segs(C+[B],7)])
# Theorem B: N>=5, p=2N-1 prime, rows <=3N-4, no row = p, N-1 distinct positive -> solution among: missing class or 5 unit fractions
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
def reader(N,V):
    p=2*N-1
    cls={min(v%p,p-v%p) for v in V}
    for c in range(1,N):
        if c not in cls:
            a=pow(c,-1,p)
            for s in (a,p-a):
                if ok(N,V,F(s,p)): return F(s,p)
    for d in (N,N-1,3*N,2*N,2*N-2):
        if ok(N,V,F(1,d)): return F(1,d)
    return None
bad=n=0; random.seed(3)
for N in range(5,40):
    p=2*N-1
    if not isprime(p): continue
    pool=[w for w in range(1,3*N-3) if w!=p]
    for it in range(3000):
        V=random.sample(pool,N-1); n+=1
        if reader(N,V) is None: bad+=1
print('Theorem B random tables',n,'reader None',bad)
# Theorem A unbounded random with collision
bad=n=0
for N in range(5,40):
    p=2*N-1
    if not isprime(p): continue
    for it in range(1000):
        V=[random.randint(1,10**9) for _ in range(N-1)]
        V=[v for v in V if v%p]
        if len(V)<N-1: continue
        cls=[min(v%p,p-v%p) for v in V]
        if len(set(cls))==len(cls): continue
        n+=1
        if reader(N,V) is None: bad+=1
print('Theorem A random collision tables',n,'fail',bad)
print('guard B=13:',reader(7,C+[13]),' 4/11 ok:',ok(7,C+[13],F(4,11)))
