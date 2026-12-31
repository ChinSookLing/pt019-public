from common import *
from functools import lru_cache

# Inspect all attained parent components, not just one. 
@lru_cache(maxsize=None)
def reps(V,n):
    return tuple(support(V,n)) if valid(V,n) else ()

def valid(V,n):
    A,E,U,lam,r=coordinates(V)
    m=len(V)
    L=[];R=[]
    for i,j in permutations(range(m),2):
        K=U[j]*E[i]-U[i]*E[j]
        H=V[i]*(1+n[j])-V[j]*n[i]
        num=V[i]+V[j]-m*H
        if K:(L if K>0 else R).append(F(num,m*K))
        elif num>0: return False
    return max(L)<=min(R)

def classify(V,n):
    P=reps(V,n)
    if not P:return 'empty'
    stop='miss'
    for c,d,l,k,h,D,W in normal(V):
        Z=[l*z-k*x for x,z in P]
        if hits(min(Z),max(Z)) is None:continue
        stop='parity'
        if hits(min(Z),max(Z),h) is not None:
            return 'join'
    return stop
def parent(V,N=None):
    if N is None: N=len(V)+1
    return [(F(a,b),n,classify(V,n)) for a,b,n in words(V,N)]
def bigcheck():
    counts=Counter(); shapes=Counter()
    first={}
    for V in narrow():
        row=parent(V)
        C=Counter(c for a,n,c in row)
        assert C['join']
        counts.update(C)
        shapes[tuple(sorted(C))]+=1
        for a,n,c in row:
            if c not in first:first[c]=(V,a,n)
        reached=set()
        A=closest(V)
        for c,d,W,n,L,R in block(V,A):
            for b in range(ceil(L),floor(R)+1):
                t=max((p+F(1,len(V)+1)-b*f)/v for p,f,v in zip(n,A,V))
                reached.add(tuple(p-b*f-floor(t)*v for p,f,v in zip(n,A,V)))
        assert reached=={n for a,n,c in row if c=='join'}
    print('auxiliary line test before separating all parity losses',counts,'shapes',shapes)
    print('first',first)
    for V in [(1,3,4,7), (1,2,3,4,5), Y, (1,5,6,7)]:
        print('test',V,parent(V))
if __name__=='__main__':bigcheck()
