import random
from fractions import Fraction as F
from math import gcd
def ok(N,w,t): x=(w*t)%1; return N*min(x,1-x)>=1
def good(N,V,t): return all(ok(N,w,t) for w in V)
def anysafe(N,V):
    for w in V:
        for k in range(w):
            if good(N,V,F(N*k+1,N*w)): return True
    return False
def solvable(n,C):
    return anysafe(n,C)
random.seed(27)
out=[]
# 1. Y6
tot={'gen':0,'g1':0,'eta0':0}; bad=0
for it in range(6000):
    N=random.randint(5,12); g=random.choice([1,1,2,3,4,6,12,30,60,random.randint(2,200)])
    n=random.choice([N,random.randint(2,N)])
    Cp=sorted(set(random.randint(1,8) for _ in range(random.randint(1,3))))
    if not solvable(n,Cp): continue
    C=[g*c for c in Cp]; B=max(C); eta=F(N-n,n*N*B)
    W=[random.randint(1,1200) for _ in range(random.randint(1,(N-1)//2))]
    s=sum(F(2,N)+F(gcd(w,g),g)*(min(F(1),1/(N*w*eta)) if eta>0 else 1) for w in W)
    if s>=1: continue
    kind='eta0' if eta==0 else ('g1' if g==1 else 'gen'); tot[kind]+=1
    if not anysafe(N,C+W): bad+=1; print('Y6 FAIL',N,g,n,Cp,W)
out.append(f'Y6 tables meeting condition {tot}, fail {bad}')
# 2. Y7
bad=0;cnt=0
for it in range(800):
    N=random.choice([6,8,10,12]); k=N//2
    g=random.randint(N*(N-2)//4+1, N*(N-2)//4+60)
    Cp=random.sample(range(1,15),k)
    W=[]
    while len(W)<N//2-1:
        w=random.randint(1,600)
        if gcd(w,g)==1: W.append(w)
    cnt+=1
    if not anysafe(N,[g*c for c in Cp]+W): bad+=1; print('Y7 FAIL',N,g,Cp,W)
out.append(f'Y7 tables {cnt}, fail {bad}')
# 3. Y8 first item
viol=0;checked=0
for N in range(5,13):
    pre=list(range(1,N-1)); M=N-1
    segs=[]
    for j in range(1,M):
        if gcd(j,M)!=1: continue
        v1=pow(j,-1,M); v2=M-v1
        segs.append((F(j,M)-F(1,N*M*v1),F(j,M)+F(1,N*M*v2)))
    for a in range(2,N-1):
        if gcd(a,N)!=1: continue
        checked+=1
        assert good(N,pre,F(a,N))
        if any(l<=F(a,N)<=r for l,r in segs): viol+=1; print('Y8 in seg',N,a)
out.append(f'Y8 a/N cases {checked} (all safe for prefix), inside a relaxed segment {viol}')
print('\n'.join(out))
