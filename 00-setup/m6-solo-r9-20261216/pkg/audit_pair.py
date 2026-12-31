"""Independent tiny-domain verification of paired9.py, using exact closed intervals."""
from fractions import Fraction as F
from itertools import combinations
from paired9 import select
def windows(U,N):
    A=[(F(0),F(1),())]
    for u in U:
        A=[(max(l,a),min(r,b),rows+(j,)) for l,r,rows in A for j in range(u)
           for a,b in [((j+F(1,N))/u,(j+1-F(1,N))/u)] if a<=r and b>=l]
    return A
def direct(B,w):
    N=len(B)+2
    for l,r,f in windows(B,N-1):
        for a,b,h in windows(B+(w,),N):
            J=max((2*i-k+F(1,N))/u for i,k,u in zip(f,h,B))
            K=min((2*i-k+1-F(1,N))/u for i,k,u in zip(f,h,B))
            if J<=K and 2*l<=b+K and 2*r>=a+J:return True
    return False
if __name__=='__main__':
    pos=neg=0
    for n in (4,5,6):
        cases=list(combinations(range(1,6),3)) if n==4 else ([(1,2,3,4),(1,5,11,12)] if n==5 else [(1,3,4,5,9)])
        for V in cases:
            for w in V:
                B=tuple(v for v in V if v!=w)
                ok=direct(B,w)
                ans,stats=select(B,w)
                assert bool(ans)==ok
                pos+=ok;neg+=not ok
                if n>4:print("V guard pair(s,t)",V,w,ans)
    print("checked,compatible,empty",pos+neg,pos,neg)
