from fractions import Fraction as F
from math import gcd, lcm
from itertools import combinations
from functools import reduce

def dist(t):
    return min(t % 1, (-t) % 1)

def step(N,k,l,u,v):
    A,B=N*l-1,N*k+1
    s=B*v-A*u
    assert 0 < s < 2*min(u,v)
    H=(B*v-1)//A
    if N*l>=2*v:
        assert H==u
    elif N*l>v:
        assert H in (u,u+1)
    if N*k>=2*u:
        assert B*v//A==H==u and (A*u)//B+1==(A*u+B-1)//B==v
    if k*9>=u:
        assert (N//18)*s<min(A,B)
    return H

def conn(vertices,edges):
    for reverse in (0,1):
        seen={min(vertices)}
        while True:
            nxt=seen|{e[1-reverse] for e in edges if e[reverse] in seen}
            if nxt==seen:
                break
            seen=nxt
        assert seen==vertices

def guards(N):
    Q=N if N%2 else N-1
    R=F(Q-1,2*Q)
    P=sorted(F(i,d) for d in range(3,N+1) for i in range(1,(d+1)//2)
             if gcd(i,d)==1)
    assert P[0]==F(1,N) and P[-1]==R
    U=[x for x in P if x>=F(1,9)]
    assert U[0]==F(1,9)
    S={x.denominator for x in U}
    assert reduce(gcd,S)==1 and S==set(range(3,N+1))
    conn(S,[(x.denominator,y.denominator) for x,y in zip(U,U[1:])])
    L=[(x.numerator,x.denominator) for x in P]+[(1,2)]
    for (k,u),(l,v) in zip(L,L[1:]):
        assert l*u-k*v==1 and u+v>N
        step(N,k,l,u,v)
    h=2
    known={2}
    for (k,u),(l,v) in reversed(list(zip(L,L[1:]))):
        if N*l<2*v:
            break
        assert h==v
        h=step(N,k,l,u,v)
        assert h==u
        known.add(u)
    assert known==set(range(2,N+1))
    for d in range(2,N):
        late={u for k,u in L if d*k>=u}
        assert len(late)>=d-1
    t1,t2=F(1,N+2),F(1,2)-F(1,3*N)
    assert F(1,2*N)<t1<F(N-1,N*N)
    assert R+F(1,N*Q)<t2<F(1,2)-F(1,4*N)
    a=min(dist(t1*v) for v in range(2,N+1))
    b=min(dist(t2*v) for v in [1]+list(range(3,N+1)))
    assert min(a,b)>F(1,N)
    print('guard',N,'central positions',len(U),'rows',len(S),'read',len(known),
          'witness',str(t1),str(a),str(t2),str(b))

def descent(k):
    N=6
    V=[3*k+2,3*k+1,3*k]
    cycle=[(0,1,k,k),(1,2,k,k),(2,0,k,k+1)]
    gaps=[(N*a+1)*V[j]-(N*b-1)*V[i] for i,j,a,b in cycle]
    assert gaps==[3,1,2] and reduce(gcd,V)==1
    h=2*k+2
    trace=[h]
    for _ in range(2*k+3):
        for i,j,a,b in reversed(cycle):
            h=((N*a+1)*h-1)//(N*b-1)
            trace.append(h)
            if h==0:
                break
        if h==0:
            break
    assert h==0 and trace[6] <=2*k-2
    assert trace[6]*max(gaps)<N*k-1
    print('descent',k,trace if k==3 else (trace[0],trace[6],trace[-1]))

def repair(N,t):
    assert 0<t<F(2,N) and t!=F(1,N)
    if t<F(1,N):
        return (1,1)
    ds=[d for d in range((N+1)//2,N) if abs(d*t-1)<F(1,N)]
    assert ds and len(ds)<=2 and ds==list(range(min(ds),max(ds)+1))
    return (ds[0],ds[-1])

def pack(slots):
    used=[]
    for a,b in sorted(set(slots),key=lambda p:(p[1],p[0])):
        if not used or a>used[-1][1]:
            used.append((a,b))
    assert all(any(a<=q<=b for _,q in used) for a,b in slots)
    assert all(a[1]<b[0] for a,b in zip(used,used[1:]))
    return used

def reuse(N):
    L=lcm(*range(1,N+1))
    M=N*L
    v=(N+1)*L+1
    assert gcd(v,M)==1 and M<v and all(M%d==0 for d in range(2,N+1))
    data=[]
    for d in range(N//2+1,N):
        y=F((N+1)*L//d,v)
        assert F(1,N)<y<F(2,N)
        assert dist(y*M)==F(M,d*v)>F(1,N) and dist(y*v)==0
        assert repair(N,y)==(d,d)
        data.append((d,d))
    assert len(pack(data))==len(data)
    print('reuse',N,'slots',len(data),'first/last',data[0][0],data[-1][1])

def boundaries(N):
    a,b=F(1,N),F(2,N)
    pts=sorted(set([a,b]+[F(N+s,N*d) for d in range((N+1)//2,N) for s in (-1,1)
                      if a<F(N+s,N*d)<b]))
    slots=[repair(N,x) for x in pts[1:-1]+[(x+y)/2 for x,y in zip(pts,pts[1:])]]
    print('boundaries',N,len(slots),'patterns',len(set(slots)),'pack',len(pack(slots)))
for N in [54,55]:
    guards(N)
    boundaries(N)
    reuse(N)
for k in [3,13]:
    descent(k)

def families(N,blockers):
    # Rational boundaries and interiors. The times are folded to [0,1/2].
    cuts={F(0),F(1,2)}
    for v in list(range(1,N+1))+list(blockers):
        for k in range(v//2+1):
            for sign in (-1,1):
                a=F(N*k+sign,N*v)
                if 0<a<F(1,2):
                    cuts.add(a)
    z=sorted(cuts)
    for x in z+[(l+r)/2 for l,r in zip(z,z[1:])]:
        assert 0<=x<=F(1,2)
        P=tuple(i for i in range(1,N+1) if dist(i*x)<F(1,N))
        assert P
        if len(P)>1 and P[1]!=2*P[0]:
            assert len(P)==2 and sum(P)>N and gcd(*P)==1
        else:
            assert P==tuple(P[0]*i for i in range(1,len(P)+1))
        yield x,P,tuple(i for i in blockers if dist(i*x)<F(1,N))

def exchange():
    N=9
    # Actual safe input. Use this to test the exact equivalence on a fixed switch.
    shared=(1,2,3,4,5)
    H=(10,14,18)
    D=set(range(1,N+1))-set(shared)
    table=list(families(N,H))
    checks=0
    for h in range(len(H)+1):
        for keep in combinations(H,h):
            fam={P for t,P,B in table if not set(keep).intersection(B) and set(P)<=D}
            tau=len(D)+1
            for a in range(len(D)+1):
                for chosen in combinations(sorted(D),a):
                    transversal=all(set(chosen).intersection(P) for P in fam)
                    direct=all(any(dist(t*v)<F(1,N) for v in shared+keep+chosen)
                               for t,P,B in table)
                    assert direct==transversal
                    checks+=1
                    if transversal:
                        tau=min(tau,a)
            print("K",keep,"tau",tau,"sets",sorted(fam))
            assert tau>=len(D)-len(keep)
    print('exchange',N,'time states',len(table),'checks',checks)

exchange()

N=9
A=(5,6,7,8,9)
H=(11,13,14)
tab=list(families(N,H))
for K,size in [((11,14),4),(H,2)]:
    fam={P for x,P,B in tab if not set(K).intersection(B) and not set(P).intersection(A)}
    assert all((j,) in fam for j in range(1,size+1))
    assert all(set(range(1,size+1)).intersection(P) for P in fam)
    print('drop',K,'tau',size,'actual slots',sorted(fam))
path=[(1,0),(9,1),(8,1),(7,1),(6,1),(5,1),(9,2),(13,3),(8,2),(11,3),
      (7,2),(13,4),(6,2),(14,5),(8,3),(5,2),(7,3),(9,4),(2,1)]
assert all(u in (1,2)+A+H for u,k in path)
assert all((9*l-1)*u<(9*k+1)*v for (u,k),(v,l) in zip(path,path[1:]))
assert path[-1]==(2,1)
assert min(dist(F(1,18)*v) for v in A+H)==F(4,18)

def near(N):
    from bisect import bisect_left
    base=sorted({F(j,d) for d in range(1,N+1) for j in range(d+1)})
    tally=[0]*3
    for v in (N+1,2*N-1,2*N,3*N+5):
        for k in range(v//2+1):
            x=F(k,v)
            if x.denominator<=N:
                tally[0]+=1
                continue
            pos=bisect_left(base,x)
            P,Q=base[pos-1],base[pos]
            c,d=P.numerator,P.denominator
            f,e=Q.numerator,Q.denominator
            assert f*d-e*c==1 and d+e>N
            a,b=f*v-e*k,d*k-c*v
            assert min(a,b)>0 and v==a*d+b*e and k==a*c+b*f
            l=N*b+d<=v
            r=N*a+e<=v
            assert l==(abs(x-P)+F(1,N*v)<=F(1,N*d))
            assert r==(abs(x-Q)+F(1,N*v)<=F(1,N*e))
            if not l and not r:
                assert a==b and a*(d+e-N)<min(d,e)
                assert P<=x-F(1,N*v)<x+F(1,N*v)<=Q
                assert P+F(1,N*d)>Q-F(1,N*e)
                if gcd(v,k)==1:
                    assert a==1 and v==d+e and max(d,e)<N
                tally[2]+=1
            else:
                tally[1]+=1
    print('mediant',N,'same/one/two',tally)
near(54)
near(55)
