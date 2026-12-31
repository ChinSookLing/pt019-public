# A03 independent check: G(i), H(i) via relaxed components on [0,1], exact Fractions
from fractions import Fraction as F
import sys, math
def arcs(v,d):  # closed arcs where ||v t||>=d within [0,1]
    return [(F(k)/v+d/v, F(k+1)/v-d/v) for k in range(v)]
def inter(A,B):
    out=[]
    for a in A:
        for b in B:
            l,r=max(a[0],b[0]),min(a[1],b[1])
            if l<=r: out.append((l,r))
    return sorted(out)
def region(vs,d):
    R=[(F(0),F(1))]
    for v in vs: R=inter(R,arcs(v,d))
    # merge touching
    M=[]
    for a in R:
        if M and a[0]<=M[-1][1]: M[-1]=(M[-1][0],max(M[-1][1],a[1]))
        else: M.append(a)
    return M
def dist(x): x=x-math.floor(x); return min(x,1-x)
def ok(i,J,N):  # exists t in J with ||i t||>=1/N
    a,b=J
    if b-a>=F(1,i): return True
    for t in [a,b]+[ (F(k)+F(1,2))/i for k in range(-1,i+2)]:
        if a<=t<=b and dist(t*i)>=F(1,N): return True
    # check arc endpoints inside
    for k in range(-1,i+2):
        for t in [(F(k)+F(1,N))/i,(F(k+1)-F(1,N))/i]:
            if a<=t<=b: return True
    return False
def active(vs,x,N,side):
    res=[]
    for v in vs:
        y=v*x; fr=y-math.floor(y)
        if side=='L' and fr==F(1,N): res.append(v)
        if side=='R' and fr==F(N-1,N): res.append(v)
    return res
def analyse(V):
    N=len(V)+1; q=N-1; out={}
    for i in V:
        kept=[v for v in V if v!=i]
        S=region(kept,F(1,q)); R=region(kept,F(1,N))
        assert S, ('empty S',i)
        comps=[J for J in R if any(not(s[1]<J[0] or s[0]>J[1]) for s in S)]
        G=any(ok(i,J,N) for J in comps)
        H=set()
        if not G:
            for J in comps:
                H|=set(active(kept,J[0],N,'L')); H|=set(active(kept,J[1],N,'R'))
        out[i]=(G,sorted(H))
    return out
def closed(out):
    Fs={i for i,(g,h) in out.items() if not g}
    while True:
        n={i for i in Fs if set(out[i][1])<=Fs}
        if n==Fs: return Fs
        Fs=n
for V in [(1,5,6,11),(1,3,4,5,9),(1,4,5,6,7,11)]:
    o=analyse(V); print(V,o,'closed',sorted(closed(o)))
