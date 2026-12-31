from itertools import combinations
from math import gcd
def trial(v):
    n=len(v);N=n+1
    cells=set();hits=0
    for w in v:
        for a in range(1,N*w,N):
            D=N*w
            if 2*a>D:break
            if all(w<=x*a%D<=n*w for x in v):
                hits+=1
                C=[x*a//D for x in v]
                # edges blocking a stricter threshold 1/n
                edges=[(i,j) for i,x in enumerate(v) for j,y in enumerate(v) if n*(x*(C[j]+1)-y*C[i])<x+y]
                if not edges or set.intersection(*map(set,edges)):return True
                cells.add((tuple(C),tuple(edges)))
    assert hits
    print(N,v,hits,len(cells),list(sorted(cells))[:3],flush=True)
    return False
if __name__=='__main__':
 for n,W in [(3,24),(4,24),(5,22),(6,20),(7,20),(8,18)]:
    c=0
    for v in combinations(range(1,W+1),n):
        if gcd(*v)!=1:continue
        c+=1
        if not trial(v):break
    print(n,W,c,flush=True)
