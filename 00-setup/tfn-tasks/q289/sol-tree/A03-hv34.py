from fractions import Fraction as F
def safe_len(V,N,lo=F(0),hi=F(1)):
    iv=[]
    for v in V:
        for k in range(v+1):
            iv.append((F(k,v)-F(1,N*v),F(k,v)+F(1,N*v)))
    iv=[(max(a,lo),min(b,hi)) for a,b in iv if b>lo and a<hi]; iv.sort()
    cov=0; cs=None
    for a,b in iv:
        if cs is None: cs,ce=a,b
        elif a>ce: cov+=ce-cs; cs,ce=a,b
        else: ce=max(ce,b)
    if cs is not None: cov+=ce-cs
    return (hi-lo)-cov
ok=True
for N in [8,9,11,14]:
    m=N//2; f=N-1-m
    for D in [N,N+3,2*N]:
        for hs in [[1]*(f-1),[k+1 for k in range(f-1)],[7]*(f-1)]:
            V=list(range(1,m+1))+[h*D for h in hs]+[D+1]
            w=F(2*f,N); lo=F(1,N); hi=lo+w/D
            L=safe_len(V,N,lo,hi); bound=F(2,N*D*(D+1))
            if L<bound: ok=False; print("FAIL",N,D,hs,L,bound)
print("3.4 family bound holds on samples:",ok)
