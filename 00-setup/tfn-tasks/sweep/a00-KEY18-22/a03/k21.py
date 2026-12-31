import random, json
from fractions import Fraction as F
from math import gcd, floor, ceil
from functools import reduce
def d3(V,a,d,N):
    if not(0<a<d): return False
    return all(N*min((v*a)%d,d-(v*a)%d)>=d for v in V)
def G_of(W,D):
    h=W[0]; return h,[w-h*d for w,d in zip(W,D)], reduce(gcd,[abs(w-h*d) for w,d in zip(W,D)])
def brute(W,D,N):
    h,dl,G=G_of(W,D)
    return [k for k in range(G) if d3(W,2*k+1,2*G,N)]
def leftend(W,D,N):
    h,dl,G=G_of(W,D)
    e=[(x//G)%2 for x in dl]
    hits=set()
    hinv=pow(h%G,-1,G) if G>1 else 0
    for i,d in enumerate(D):
        for j in range(d):
            x=((F(1,N)-F(e[i],2)+j)/d)%1
            l=ceil(2*G*x)
            if (l-h)%2: l+=1
            k=(hinv*((l-h)//2))%G if G>1 else 0
            if d3(W,2*k+1,2*G,N): hits.add(k)
    return sorted(hits)
TEMPL=[[1,2,3,4,5,6,7],[1,2,3,4,5,7,12],[1,4,5,6,7,11,13],[1,2,3,4,5,6,7,8],[1,2,3,4,5,6,7,8,9],[1,2,3,4,7],[1,2,3,4],[1,2,3,4,5]]
R=random.Random(21); trials=0; agree=0; succ=0; bad=[]
while trials<20000:
    D=R.choice(TEMPL); N=len(D)+1
    G0=R.randint(1,40); h=R.choice([1,-1])*R.randint(1,10**6)
    W=[h]+[h*d+G0*R.randint(-50,50) for d in D[1:]]
    if 0 in W or reduce(gcd,map(abs,W))!=1: continue
    h_,dl,G=G_of(W,D)
    if G==0: continue
    trials+=1
    b=brute(W,D,N); l=leftend(W,D,N)
    # left-end method claims: nonempty brute <=> nonempty leftend
    if bool(b)==bool(l): agree+=1
    else: bad.append((W,D,G,b[:5],l[:5]))
    succ+=bool(b)
# N=6 examples
ex=[]
for W in [(2,7,9,11,14),(1,5,6,7,13)]:
    D=[1,2,3,4,7]; h,dl,G=G_of(list(W),D)
    ex.append(dict(W=W,G=G,grid=brute(list(W),D,6),t14=d3(W,1,4,6),t16=d3(W,1,6,6)))
U=[1,2,3,4,5,6,1007]; h,dl,G=G_of(U,[1,2,3,4,5,6,7])
print(json.dumps(dict(trials=trials,agree=agree,success=succ,mismatches=bad[:5],n6=ex,U=dict(G=G,t=d3(U,251,2000,8),brute_first=brute(U,[1,2,3,4,5,6,7],8)[:3]))))
