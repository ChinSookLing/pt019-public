import random
from math import gcd, lcm
from fractions import Fraction as F
def veto(N,w,a,D): r=a*w%D; return N*min(r,D-r)<D
def anysafe(N,V):
    for w in V:
        D=N*w
        for k in range(w):
            a=N*k+1
            if 2*a>D: break
            if all(not veto(N,v,a,D) for v in V): return (a,D)
    return None
out=[]
random.seed(11)
# 1 half branch: V = N*U ∪ W, 2k<=N, 2|W|<N, w coprime N
tot=bad=0
for it in range(1500):
    N=random.randint(3,14); k=random.randint(1,N//2); wn=random.randint(0,(N-1)//2)
    if k+wn>N-1: continue
    U=[random.randint(1,random.choice([5,12,40])) for _ in range(k)]
    W=[]
    while len(W)<wn:
        w=random.randint(1,random.choice([40,10**6]))
        if gcd(w,N)==1: W.append(w)
    V=[N*u for u in U]+W
    tot+=1
    # find via the paper's two-step: core time j/G then (t'+s)/N
    G=N*lcm(*U); ok=False
    for j in range(1,G):
        if all(not veto(N,u,j,G) for u in U):
            for s in range(N):
                a,D=j+s*G,N*G
                if all(not veto(N,v,a,D) for v in V): ok=True;break
            break
    if not ok: bad+=1; print('FAIL',N,U,W)
out.append(f'§1 half branch random tables {tot}, two-step (first core time j, s scan) fails {bad}')
# 2 exact count b_w vs brute
tot=bad=0
for it in range(1500):
    N=random.randint(3,12); g=random.randint(2,40)
    U=[random.randint(1,12) for _ in range(random.randint(1,4))]
    # find a U safe time a/D at 1/N
    s=anysafe(N,U)
    if not s: continue
    a,D=s
    w=random.randint(1,500); h=gcd(w,g); p=g//h; u=w//h
    S=N*D; r=(N*a*u+D*p-1)%S; C=2*D*p-1
    bw=h*(-(-max(0,C-r)//S))
    brute=sum(1 for j in range(g) if veto(N,w,a+D*j,D*g))
    tot+=1
    if bw!=brute: bad+=1; print('cnt',N,g,U,a,D,w,bw,brute)
    if bw> h*(-(-2*p//N)): bad+=1; print('bound',N,g,w)
out.append(f'§2 exact count b_w vs brute: {tot} cases, mismatches {bad}')
# 3 example
N=5; V=[2,4,3,33]
out.append(f'§3 example t=1/6 safe: {all(not veto(N,v,1,6) for v in V)}; with 33->3+30k k=1..5: {[all(not veto(N,v,1,6) for v in [2,4,3,3+30*k]) for k in range(1,6)]}')
print('\n'.join(out))
