from fractions import Fraction as F
from math import gcd
from itertools import combinations
def slides(V,j):
    n=len(V);N=n+1;w=V[j];other=V[:j]+V[j+1:]
    for v in other:
        b=n*v
        for a in range(1,b//2+1,n):
            if any(min(x*a%b,-x*a%b)<v for x in other):continue
            f=tuple(x*a//b for x in other)
            def cell(q):
                return (max(F(q*k+1,q*x) for k,x in zip(f,other)),min(F(q*k+q-1,q*x) for k,x in zip(f,other)))
            A,B=cell(n);L,R=cell(N)
            if A!=F(a,b):continue
            h=int(w*A+F(1,2))
            blocked=F(N*h-1,N*w)<L and R<F(N*h+1,N*w)
            yield A,B,L,R,not blocked
def one(V):
    return [min(slides(V,j)) for j in range(len(V))]
if __name__=='__main__':
 for n in range(3,10):
    for v in combinations(range(1,20),n):
        if gcd(*v)>1:continue
        if not any(min(slides(v,j))[-1] for j in range(n)):
            print('fail',v,one(v),flush=True);break
    else:print('all',n,flush=True)
