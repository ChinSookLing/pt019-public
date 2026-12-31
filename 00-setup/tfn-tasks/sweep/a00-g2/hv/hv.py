from g import *
def rank(V):
    N=len(V)+1; th=Fr(1,N); be=Fr(1,N-1)
    ds=sorted(dirs(V),key=lambda A:rr(V,A))
    for k,A in enumerate(ds):
        for c,dp,Z in merges(V,A):
            for n in comps(Z,be):
                L,R=LR(V,A,n,th)
                if ceil(L)<=floor(R): return k,rr(V,A),[rr(V,B) for B in ds[:k+1]]
    return None
for V in [(1,2,3,5,7,8,12),(2,5,7,12,17,19)]:
    print(V,'M',M(V),'first success rank/radius',rank(V))
