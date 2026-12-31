"""Selected exact checks. Python 3.9+, standard library, no network."""
from fractions import Fraction as F
from math import gcd, lcm
from itertools import product

def half(n):
    return [(b, a) for t, b, a in sorted((F(a,b), b, a)
              for b in range(1,n+1) for a in range(b//2+1) if gcd(a,b)==1)]

def edges(n, P):
    assert P[0][1] == 0
    last = {}
    for i,k in P:
        assert k > last.get(i,-1)
        last[i] = k
    for (i,k),(j,h) in zip(P,P[1:]):
        assert i != j and h > 0
        yield i,j,n*h-1,n*k+1

def forward(E, labels, witness):
    assert all(A*witness[i] < B*witness[j] for i,j,A,B in E)
    z = {i:1 for i in labels}
    while True:
        old = z.copy()
        for i,j,A,B in E:
            z[j] = max(z[j], 1 + A*z[i]//B)
            assert z[j] <= witness[j]
        if old == z: return z

def upper(E, f, cap):
    z = {f:cap}
    while True:
        old = z.copy()
        for i,j,A,B in reversed(E):
            if j not in z: continue
            u = (B*z[j]-1)//A
            if i not in z or u < z[i]:
                if u == 0: return None
                z[i] = u
        if old == z: return z

def onepass(E, cap):
    u = cap
    for i,j,A,B in reversed(E):
        u = (B*u-1)//A
        if u == 0: break
    return u

def geometry(n,P,w):
    assert 0 < min(w.values()) and w[P[-1][0]] <= 2*P[-1][1]
    # Independent interval-union check sorting the actual endpoints.
    arcs = sorted((F(n*k-1,n*w[i]),F(n*k+1,n*w[i])) for i,k in P)
    R = F(0)
    for a,b in arcs:
        if a >= R: break
        R = max(R,b)
    assert R > F(1,2)

def farey(n):
    P = half(n)
    E = list(edges(n,P))
    vals = {q:q for q in range(1,n+1)}
    assert all(d*b-c*a>0 for a,b,c,d in E)
    geometry(n,P,vals)
    lo,hi = forward(E,vals,vals),upper(E,2,2)
    assert lo == vals
    assert all(hi[i]>=i for i in vals)
    geometry(n,P,hi)
    # All proper positive prefixes die, by the q=N,...,2 reciprocal constraints
    # in this particular word (checked directly here).
    dead = sum(upper(E[:t],i,2*k) is None
               for t,(i,k) in enumerate(P) if t)
    assert dead == len(P)-2
    # Merge the origin with the terminal color. A chronological pass
    # still reads the same exponents. A nonchronological walk kills it.
    P2 = [(2,0)]+P[1:]
    E2 = list(edges(n,P2))
    assert onepass(E2,2) == onepass(E,2) >= 1 and upper(E2,2,2) is None
    assert (2,n,n-1,1) in E2 and (n,2,n-1,n*((n-1)//2)+1) in E2
    k = (n-1)//2
    u = (2*(n*k+1)-1)//(n-1)
    z = (u-1)//(n-1)
    assert u==n and z==1
    u2 = ((n*k+1)-1)//(n-1)
    z2 = (u2-1)//(n-1)
    assert u2==k and z2==0
    print('Farey',n,'stages',len(P),'least',list(lo.values()),
          'greatest',[hi[i] for i in vals], 'proper_prefixes',dead,
          'merged_one_pass',onepass(E2,2),'merged_walk',[2,u,z,u2,z2])

def norm(t):
    z=t%1
    return min(z,1-z)

def chain(n):
    L=lcm(*range(1,n+1))
    H=n-3
    V=[1]+[L*n**j for j in range(H+1)]
    assert len(set(V))==n-1
    a=F(1,n)
    num=esc=0
    for q in range(2,n+1):
        assert min(v for v in V if v%q==0)==L
        for b in range(1,q):
            if gcd(b,q)>1: continue
            for sign in (-1,1):
                num+=1
                t=F(b,q)
                for j in range(H+1):
                    assert norm(V[j+1]*t)==0
                    assert all(norm(V[i+1]*t)>=a for i in range(j))
                    assert all(norm(v*t)==0 for v in V[j+1:])
                    t += F(sign,n*V[j+1])
                    assert norm(V[j+1]*t)==a
                exceptional = (q==n and (b,sign) in ((1,-1),(n-1,1)))
                assert min(norm(v*t) for v in V[1:])==a
                assert (norm(t)<a)==exceptional
                if not exceptional: esc+=1
    t=F(1,2)+F(1,(n-1)*L)
    assert min(norm(v*t) for v in V)==F(1,n-1)
    print('Reuse',n,'L',L,'orientations',num,'depth',H,
          'last_closed',esc,'strict_time',t,'min',F(1,n-1))

def toy():
    # Different potential values kept independent of the graph solver.
    # The one case with N colors is a deliberate sharpness control.
    n=5
    P=half(n)
    E=list(edges(n,P))
    W=range(1,6)
    L={i:i for i in W}
    U=upper(E,2,2)
    ok=0
    for x in product(range(1,max(U.values())+1),repeat=n):
        w=dict(zip(W,x))
        if w[2]>2 or not all(A*w[i]<B*w[j] for i,j,A,B in E): continue
        ok+=1
        assert all(L[i]<=w[i]<=U[i] for i in W)
        geometry(n,P,w)
    assert ok>0
    cuts=0
    for b in product((0,1),repeat=4):
        if not any(b): continue
        d=dict(zip(W,(0,)+b))
        assert any(d[j] and B*L[j]+A*d[i]<=A*L[i]+B for i,j,A,B in E)
        cuts+=1
    print('Finite N=5 control solutions',ok,'simultaneous cuts',cuts)


def hull(n,P):
    E=list(edges(n,P))
    L=[1]
    U=[2*P[-1][1]]
    for t,(_,_,A,B) in enumerate(E,1):
        L.append(max(1+A*L[-1]//B, 2*P[t][1]+(t<len(E))))
    for _,_,A,B in reversed(E):
        U.append((B*U[-1]-1)//A)
    return L,U[::-1]

def disconnected_check():
    P=[(12,0)]+[(v,k) for k in range(1,7) for v in (14,13,12)]
    L,U=hull(4,P)
    assert all(a <= v <= b for a,(v,k),b in zip(L,P,U))
    xs=[F(k,v) for v,k in P]
    assert all(x<y for x,y in zip(xs,xs[1:]))
    assert all(F(a,q) in xs for q,a in half(4))
    E=list(edges(4,P))
    assert upper(E,12,12) is None
    assert [(k,l) for (i,k),(j,l) in zip(P,P[1:]) if
            (4*l-1)*i >= (4*k+1)*j] == [(0,1),(1,2),(2,3)]
    # Use the last two edges and the first one in that order and repeat.
    v=12
    seq=[v]
    for _ in range(3):
        for i,j,A,B in (E[-1],E[-2],E[0]):
            v=(B*v-1)//A
            seq.append(v)
    assert seq==[12,13,14,4,4,4,1,1,1,0]
    assert min(norm(F(v,26)) for v in (12,13,14))==F(6,13)
    print('N=4 L',L,'U',U,'linked',seq)

if __name__=='__main__':
    for n in (5,9,15):
        farey(n)
        P=half(n)
        assert hull(n,P)==([q for q,a in P],)*2
        chain(n)
    toy()
    disconnected_check()
    print('TEST')
