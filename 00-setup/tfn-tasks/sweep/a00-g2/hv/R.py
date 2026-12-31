from g import *
def Rtest(V):
    N=len(V)+1; th=Fr(1,N); be=Fr(1,N-1)
    A=tuple(round(Fr(v,3)) for v in V)
    for c,dp,Z in merges(V,A):
        for n in comps(Z,be):
            L,R=LR(V,A,n,th)
            if ceil(L)<=floor(R): return True
    return False
cnt=0;fail=[]
