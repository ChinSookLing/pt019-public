"""PT-019 SWEEP-RATIO. Python 3.9+, standard library only, no speed-list search."""
from math import gcd,lcm
from fractions import Fraction as Q
from collections import Counter
if not __debug__:
    raise RuntimeError("assertions required")

def units(n):return [i for i in range(1,n) if gcd(i,n)==1]
def fold(a,b):return min(a%b,(-a)%b)
def norm(x):return Q(fold(x.numerator,x.denominator),x.denominator)
def cert(V,x):return min(norm(v*x) for v in V)
def alpha(m,p,g,s):
    # 1 <= b < m*s/(g*(m+1))
    b=(m*s-1)//(g*(m+1))
    return Q(g*(b-b//p),s)
def Bcost(m,r):return Q(1+2*((r-1)//(m+1)),r)
def pin(C,B,m):
    for i,v in enumerate(C):
        for w in C[i:]:
            g=gcd(v,w)
            c=g*((v+w)//(m*g)+1)
            assert B*((m+1)*c-v-w)>2*v*w-v-w
def cost(m,p,v,q):
    g=gcd(v,m);s=q//gcd(q,v)
    return Q(2,m-m//p)*alpha(m,p,g,s)
def tables():
    cases=0
    for m,p in [(9,3),(27,3),(25,5),(49,7)]:
        for q in [2,4,5,7,8,11,13,16,17,26,32]:
            if q%p==0:continue
            for v in [1,p,2*p,m//p,2*m//p,q,2*q,p*q,11*m+1]:
                if v%m==0:continue
                ct=sum((m+1)*fold(v*(j*q+k*m),m*q)<m*q for j in units(m) for k in range(q))
                assert Q(ct,len(units(m))*q)==cost(m,p,v,q)
                cases+=1
            for t in (1,2,q,q*q+3):
                assert Bcost(m,q//gcd(q,t))==Q(sum((m+1)*fold(k*t,q)<q for k in range(q)),q)
    print("single-row counts checked",cases)
    for m in (9,27,81,243,6561):
        g=1
        while g<m:
            A=lambda s:alpha(m,3,g,s)
            for s in (1,2,4,8,16,17,25,32,64,128,2197,2209,g+1,2*g+1):
                assert A(s)<1
                for t in (1,5,17,64,2197,2209,g+1,2*g+1):
                    if gcd(s,t)==1:
                        assert A(s)+A(t)+4*A(s*t)<=5
                        assert A(s)+A(t)+3*A(s*t)<=4
                if s>g:assert A(s)+4*A(4*s)<=4
                for f in (4,5,7,25):assert A(s)+5*A(s*f)<=5
            g*=3
    for m in (9,27,81,243,6561):
        for ell in (5,7,11,13,17,19,47):
            s=ell
            while s<=4*m:
                g=3
                while g<m:
                    if alpha(m,3,g,s)>Q(ell-1,ell):
                        b=alpha(m,3,g,s)*s/g
                        assert b in (1,2) and s>=ell*ell
                        assert s-s//ell<b*g<Q(m*s,m+1)
                    g*=3
                s*=ell
    assert Q(5,6)+Q(9,64)<1
    assert lcm(*[i for i in range(1,16) if i%3])==40040
    assert lcm(*range(1,16))==360360
    print("product and nested bounds checked")

def nine():
    m,N=9,10
    U=(7,8,10,11,13,14)
    assert min(117*(v+w+10*(9*gcd(v,w)-(v+w)%(9*gcd(v,w))))-34*v*w for v in U for w in U)==29
    for G in (34,68, 2*lcm(*(k for k in range(1,21) if k%3))):
        t=117*(G//17);B=m*t
        H=[v*G for v in [7,8,10,11,13,14]]
        C=H+[3*G,3];V=C+[B]
        assert len(set(V))==9 and max(V)==B and gcd(*C)==1
        assert sorted(v%m for v in H)==units(m)
        assert all(any(v%k==0 for v in V) for k in range(2,N+1))
        assert all(any(v%k==0 for v in C) for k in range(2,m))
        assert max(C)*(N*(m-3)-1)>t*(N*(m-3)+1)
        pin(C,B,m)
        assert all(cert(V,Q(j,m)+Q(side,N*B))<Q(1,N) for j in units(m) for side in [-1,1])
        def T(r,j):return Q(j,m)+Q(N*3*r-1,N*B)
        holes=[(r,G*j%m) for r in [1,2] for j in units(m) if cert(H,T(r,j))>=Q(1,N)]
        assert sorted(holes)==[(2,2),(2,5),(2,8)]
        assert all(cert(V,T(r,j))<Q(1,N) for r in [1,2] for j in range(m))
        assert cert(V,Q(1,m)+Q(2,G))==Q(1,m)
        print("m=9 G",G,"original 18/18 blocked; new minimum",cert(V,Q(1,m)+Q(2,G)))
def lifted():
    # An unbounded family. Verify at specified exponents, no search.
    for a in [3,4,5]:
        m=3**a;D=m//3;N=m+1;A=m**3
        G=lcm(*(i for i in range(1,2*N+1) if i%3))
        assert G%N==0 and (G//N)%2==0
        t=G*A*m//N
        H=[G*(A+i) for i in units(m)]
        C=H+[D]+[G*3*i for i in range(2,D)]
        V=C+[m*t]
        assert len(set(V))==m and max(V)==m*t and gcd(*C)==1
        assert all(any(v%k==0 for v in V) for k in range(2,2*N+1))
        assert all(v%m for v in C)
        assert all(cert(V,Q(j,m)+Q(side,N*m*t))<Q(1,N) for j in units(m) for side in [-1,1])
        for r in range(1,D):
            h=3*r
            for j in range(m):
                x=Q(j,m)+Q(h*N-1,N*m*t)
                i=(-(1+h)*pow(G*j,-1,m))%m if j%3 else None
                w=G*(A+i) if j%3 else D
                assert w in C and norm(w*x)<Q(1,N)
        assert cert(V,Q(1,m)+Q(1,G))==Q(1,N)
        print("m",m,"old blocked",m*(D-1),"new minimum",Q(1,N))
def two_tables():
    m=6561;N=m+1;D=m//3;A=m*m
    q=13**3;r=47**2;R=q*r
    us,vs=units(q),units(r)
    def crt(u,v):
        z=u+q*((v-u)*pow(q,-1,r)%r)
        return z+R*((1-z)*pow(R,-1,3)%3)
    Y=[crt(us[i%len(us)],v) for i,v in enumerate(vs)]
    G=lcm(*(i for i in range(1,2*N+1) if i%3))
    assert gcd(G//R,611)==1 and G>3*R and G%R==0
    t=G*A-G//611;B=m*t
    H=[G*(A+i) for i in units(m)]
    extra=[D*G*i for i in range(1,36) if i%3]
    low=[D*y for y in Y]+extra
    assert len(set(Y))==2162 and Y[0]==1 and max(Y)<3*R
    assert all(y%3==1 for y in Y)
    assert len(low)==D-1 and max(low)<t//2 and min(H)>t
    V=H+low+[B]
    assert len(set(V))==m and max(V)==B and gcd(*V[:-1])==1
    assert all(v%m for v in V[:-1])
    assert max(H)*(N*(m-3)-1)>t*(N*(m-3)+1)
    assert (m-1)*A+Q((m-1)**2,2)+Q(2*A+2*m,611)<N*(A-Q(1,611))
    assert (2*m-2)*A+2*A+Q(2*A+4*m,611)<2*N*(A-Q(1,611))
    assert sorted(v%m for v in H)==units(m)
    for d,l in [(q,13),(r,47)]:
        assert d//gcd(t,d)==l
        # Every target residue up to sign is reached. Test full inverse image.
        inv={pow(y,-1,3*d) for y in Y}
        assert inv|{3*d-x for x in inv}==set(units(3*d))
        assert 3*d>N and len({y%d for y in Y})==len(units(d))
        print("individual",d,"covers all",len(units(m))*d,"labels; inverse-residue check",len(units(3*d)))
    assert R//gcd(t,R)==611
    cap=Bcost(m,611)+len(Y)*cost(m,3,D,R)
    assert cap==Q(68203,103259)
    assert (3*R-1)//N==2218
    assert 2218-2218//3==1479
    assert len(H)*R*(1-cap)==7206742368
    c=min(fold((R+3)*y,3*R) for y in Y)
    assert c==2395
    a0=pow(D,-1,R)
    assert gcd(a0,611)==1 and (D*a0)%R==1
    x=Q(1,m)+Q(a0,R)
    print("chosen k",a0)
    # G is large. No loop over R or over circle times.
    assert cert(V,x)==Q(1,m)
    print("product",R,"upper bound",cap,"grid size",len(H)*R,"survivors at least",len(H)*R*(1-cap),"minimum",cert(V,x))
def edge():
    H=[184,188,196,200,208,212]
    C=[3,15]+H
    B=1638
    V=C+[B]
    assert sorted(v%9 for v in H)==units(9) and min(H)>B//9
    assert gcd(*H)==4 and gcd(4,B//9)==2
    pin(C,B,9)
    assert all(any(v%k==0 for v in V) for k in range(2,11))
    for q in (1,2,4):
        assert all(cert(V,Q(j,9)+Q(k,q))<Q(1,10) for j in units(9) for k in range(q))
    assert (Q(8,9)+Q(1,5))%1==Q(4,45)
    assert [fold(4*v,45) for v in V]==[12,15,16,13,19,10,22,7,18]
    print('divisors of 4 all blocked; q=5 minimum',cert(V,Q(4,45)))
def arbitrary():
    pairs=0
    for N,M,q in [(3,3,2),(10,9,4),(11,10,7),(13,12,5),(16,15,8),(36,35,9),(78,77,16),(144,143,8),(144,143,149)]:
        assert gcd(M,q)==1
        J=units(M)
        F=len(J)
        ys=[M*y for y in (1,2,4,5,7) if y%q!=0]
        rs=[q//gcd(y,q) for y in ys]
        if max(rs)<=N:
            assert sum(any(N*fold(y*k,q)<q for y in ys) for k in range(q))*min(rs)==q
        for v in [1,2,3,4,5,7,8,11,13,17,22,33,35,q,2*q,5*q,7*q+2]:
            if v%M==0:continue
            g=gcd(v,M);n=M//g;s=q//gcd(q,v)
            b=sum(gcd(i,n)==1 for i in range(1,(n*s-1)//N+1))
            assert Q(2*b,s*len(units(n)))<Q(2*M,N*F)
            ct=sum(N*fold(v*(j*q+k*M),M*q)<M*q for j in J for k in range(q))
            assert Q(ct,F*q)==Q(2*b,s*len(units(n)))
            if q<=N and len(units(q))==q-1:assert ct<=2*(q-1)
            pairs+=1
    assert all(cert([3,1],Q(j,3)+Q(k,2))<Q(1,3) for j in units(3) for k in range(2))
    assert cert([3,1],Q(1,2))==Q(1,2)
    print('general moduli checked',pairs)
if __name__=="__main__":
    tables();arbitrary();nine();edge();lifted();two_tables()
