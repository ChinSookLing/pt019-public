from fractions import Fraction as F
def d(x): x%=1; return min(x,1-x)
def om(V,N):
    res={}
    for p in V:
        others=[v for v in V if v!=p]
        D={v:{a for a in range(p) if d(v*F(N*a+1,N*p))<F(1,N)} for v in others}
        C=sum(len(s) for s in D.values())
        # Kruskal max spanning tree
        par={v:v for v in others}
        def f(x):
            while par[x]!=x: x=par[x]
            return x
        edges=sorted(((len(D[u]&D[v]),u,v) for i,u in enumerate(others) for v in others[i+1:]),reverse=True)
        W=0
        for w,u,v in edges:
            if f(u)!=f(v): par[f(u)]=f(v); W+=w
        Z=p-len(set().union(*D.values()))
        res[p]=(C,W,p-C+W,Z)
    return res
V=[2,5,6,7,13,14,15,18]; N=9
print(min(d(v*F(1,4)) for v in V))
for p,r in om(V,N).items(): print(p,r)
V7=[14,15,29,43,57,85]; print("N7",min(d(v*F(87,98)) for v in V7), F(1,7))
