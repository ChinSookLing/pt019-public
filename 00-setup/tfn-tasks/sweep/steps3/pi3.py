from g import *
import sys
def pi3(V):
    N=len(V)+1; th=Fr(1,N); be=Fr(1,N-1)
    A=tuple(round(Fr(v,3)) for v in V)
    E=[3*a-v for a,v in zip(A,V)]
    mixed = (1 in E) and (-1 in E)
    for c,d in [(0,1),(1,-1),(1,-2)]:
        Z=tuple(c*v+d*a for v,a in zip(V,A))
        if min(Z)<=0 or len(set(Z))==len(Z): continue
        for n in comps(Z,be):
            L,R=LR(V,A,n,th)
            if ceil(L)<=floor(R): return mixed,True
    return mixed,False
H=int(sys.argv[2]); N=int(sys.argv[1])
cnt=0;mix=0;fail=[]
for V in combinations(range(1,H+1),N-1):
    g=0
    for v in V: g=gcd(g,v)
    if g!=1 or all(v%2 for v in V): continue
    if not all(any(v%q==0 for v in V) for q in range(2,N)): continue
    m=M(V)
    if not (Fr(1,N)<=m<Fr(1,N-1)): continue
    cnt+=1; mx,ok=pi3(V)
    if mx:
        mix+=1
        if not ok: fail.append(V)
print('N',N,'H',H,'tight',cnt,'mixed',mix,'Pi3 fail',len(fail),fail[:6])
