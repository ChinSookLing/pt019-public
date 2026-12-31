"""Cross-word interval and ordered-link tests at the parent threshold."""
from check import *
from collections import defaultdict
def chain(V,A,n0,n1,b):
    low=tuple(map(min,n0,n1)); high=tuple(map(max,n0,n1))
    N=len(V)+1
    L=max(F(N*(x-a*b)+1,N*v) for v,x,a in zip(V,low,A))
    R=min(F(N*(y+1-a*b)-1,N*v) for v,y,a in zip(V,high,A))
    assert L<R
    bands=[]
    for i,v in enumerate(V):
        for k in range(low[i]+1,high[i]+1):
            ctr=k-A[i]*b
            bands.append((F(N*ctr-1,N*v),F(N*ctr+1,N*v),i,k))
    x=L; walk=[]
    while x<=R:
        live=[(e,s,i,k) for s,e,i,k in bands if s<x<e]
        if not live:
            assert all(min(v*x%1,-v*x%1)*N>=1 for v in V)
            return (L,R),x,walk
        e,s,i,k=max(live)
        walk.append((s,e,i,k))
        x=e
    assert walk
    for (s,e,i,k),(t,f,j,l) in zip(walk,walk[1:]):
        assert s<t<e<f and L<=t and e<=R
        D=V[j]*A[i]-V[i]*A[j]
        gap=V[i]*l-V[j]*k+D*b
        assert abs(V[i]-V[j])<N*gap<V[i]+V[j]
    return (L,R),None,walk

def run(V,trace=False):
    A=closest(V);N=len(V)+1;E=tuple(3*a-v for a,v in zip(A,V))
    labels=defaultdict(set);windows=defaultdict(set);ct=Counter()
    for u,v in combinations(sorted(tab(V)),2):
        if u[0]>=v[0]:continue
        for b in range(floor(u[0])+1,ceil(v[0])):
            T,t,walk=chain(V,A,u[2],v[2],b)
            alpha=(b-u[0])/(v[0]-u[0])
            assert T[0]<u[1]+alpha*(v[1]-u[1])<T[1]
            ct['checked']+=1
            if t is not None:
                ct['free']+=1
                continue
            if len(walk)==1:
                ct['single']+=1
                continue
            ct['multi']+=1
            for (_,_,i,k),(_,_,j,l) in zip(walk,walk[1:]):
                key=(i,k,j,l)
                labels[key].add(b)
                windows[(key,b)].add(T)
                if E[i]!=E[j]:ct['cross occurrences']+=1
                if trace and E[i]!=E[j] and not ct['printed']:
                    print('example',V, 'first',u,'second',v,'b',b,'T',T,'path',[(V[r],a) for s,e,r,a in walk])
                    ct['printed']=1
    for (i,k,j,l),B in labels.items():
        D=V[j]*A[i]-V[i]*A[j]
        if D:
            assert len(B)<=ceil(F(2*min(V[i],V[j]),N*abs(D)))
        if N>=6 and E[i]!=E[j]:
            assert len(B)==1
        if N>=6 and E[i]*E[j]==-1:
            assert len(B|labels.get((j,l,i,k),set()))==1
    for T in windows.values():
        assert max(l for l,r in T)<min(r for l,r in T)
    return ct
if __name__=='__main__':
    Z=Counter()
    for V in narrow():
        if len(V)+1>=6:
            Z['inputs']+=1
            Z.update(run(V,not Z['printed']))
    print('indexed tests, overlaps NOT charged separately',sorted(Z.items()))
    for b in (-1,0):
        gap=7*3-10*2+(10*2-7*3)*b
        assert 3<7*gap<17
        print('same E, geometric example only',b,gap)
