from g import *
def wit(V):
    N=len(V)+1; th=Fr(1,N); be=Fr(1,N-1)
    A=tuple(round(Fr(v,3)) for v in V)
    for c,dp,Z in merges(V,A):
        for n in comps(Z,be):
            L,R=LR(V,A,n,th)
            if ceil(L)<=floor(R): return A,c,dp,Z,n,L,R
for V in [(2,5,7,12,17,19),(1,2,3,4,5,6,7),(1,3,4,5,9),(1,2,3)]:
    print(V,M(V),wit(V))
