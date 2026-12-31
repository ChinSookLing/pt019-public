"""Independent check, just the 16 PINS lists. Endpoints of affine arcs on R/Z."""
from fractions import Fraction as F

def ap(n):
    return tuple(range(1,n))
cases = [ap(n) for n in range(5,11)]+[
    (1,3,4,7), (1,3,4,5,9), (1,2,3,4,5,7,12), (1,4,5,6,7,11,13)
]+[ap(n) for n in range(11,15)]+[ap(n)[:-2]+(n-1,2*(n-2)) for n in (14,20)]
def boundary(V,n):
    return {F(n*k+s,n*v)%1 for v in V for k in range(v) for s in (-1,1)}
def holes(V,x,n):
    a,b=x.as_integer_ratio()
    return [v for v in V if n*min(a*v%b,(-a*v)%b)<b]
def verify(V):
    n=len(V)+1
    # On the full time circle, prove every accepted endpoint isolated:
    # there must be a contact of each sign. This also precludes any safe interval.
    T=[t for t in sorted(boundary(V,n)) if not holes(V,t,n)]
    assert T
    for t in T:
        assert all(any((s*v*t)%1==F(1,n) for v in V) for s in (1,-1))
    child=boundary(V,n-1)
    full=boundary(V,n)
    # Feasibility of (5) before asking whether a common sign succeeds.
    aug={F(n*k+s,n*v)%1 for v in V for k in range(v) for s in (-2,2)}
    directed=set()
    for x in child|aug:
        missing=holes(V,x,n-1)
        if len(missing)==1:
            directed.update((missing[0],v) for v in V if n*min(x*v%1,-x*v%1)>=2)
    feasible={(i,j) for i,j in directed if i<j and (j,i) in directed}
    seen=set()
    pairs=set()
    old=set()
    points=set()
    for t in T:
        # x+y=t mod 1, x-y=2x-t. A feasible closed set has a boundary
        # among these breakpoints. Include the two boundaries for old (5).
        nodes=child|{(t-x)%1 for x in child}
        for s in full:
            nodes.update(((s+t)/2,((s+t)/2+F(1,2))%1))
        nodes.update(aug|{(t-x)%1 for x in aug})
        for x in nodes:
            X=holes(V,x,n-1)
            if len(X)!=1: continue
            y=(t-x)%1
            Y=holes(V,y,n-1)
            if len(Y)!=1 or Y==X: continue
            i,j=X[0],Y[0]
            pair=tuple(sorted((i,j)))
            seen.add(pair)
            if not holes(pair,2*x-t,n):
                pairs.add(pair)
                points.add(t)
            if all(n*min(v*z%1,-v*z%1)>=2 for v,z in ((i,y),(j,x))):
                old.add(pair)
    assert old<=pairs<=seen and points==set(T)
    assert old<=feasible
    return (len(feasible),len(old),len(pairs),len(seen),len(T))
if __name__=='__main__':
    totals=[0]*5
    print("PINS: index, N, (5)-feasible, (5)-reached, P1, one sign, P1 targets")
    for no,V in enumerate(cases,1):
        row=verify(V)
        print(no,len(V)+1,*row)
        totals=[a+b for a,b in zip(totals,row)]
    print('totals',*totals)
    assert totals==[583,331,424,449,86]
