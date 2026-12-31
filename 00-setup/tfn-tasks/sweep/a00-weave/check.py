"""PT-019 WEAVE. Exact tests of specified families, no search over inputs."""
from fractions import Fraction as F
from math import gcd,lcm
from collections import Counter
if not __debug__: raise RuntimeError('assertions required')

def nd(x):
    return abs(x-round(x))

def minimum(V,x):
    a,d=x.numerator,x.denominator
    return F(min(min(v*a%d,-v*a%d) for v in V),d)

def pair(C,B,x,y,q=3):
    lines=set()
    fees=[]
    for v in C:
        f,g=v*x%1,v*y%1
        n=int(v*y)-int(v*x)
        R=[r for r in range(1,q) if min(f,g)-F(1,12)<F(r,q)<max(f,g)+F(1,12)]
        fees.append(len(R))
        for r in R:
            z=pow(-r,-1,q)
            if n%q or v%q:lines.add((n*z%q,v*z%q))
    Z=0
    wins=[]
    for a in range(q):
        for j in range(q):
            w=x+F(a,q)*(y-x)+F(j,q)
            if B*w%1==0 and minimum(C,w)>=F(1,12):Z+=1
            if minimum(C+[B],w)>=F(1,13):wins.append((a,j))
    return sum(fees),lines,Z,wins

def gaps(T,altered):
    B=4324320*T
    off=[1,2,-8,4,5,39,18 if altered else 7,19,9,32]
    C=[7]+[B//2+c for c in off]
    V=C+[B]
    assert len(set(V))==12 and gcd(*C)==1 and B%11==0
    assert 39*(2*T+1)*1000<B
    assert max(F(1,22),F(1,11)-F(1,26))+F(1,1000)<F(1,13)
    # Check the complete forbidden interval by merging strict open intervals.
    def intervals(v,l,r,b):
        for k in range(int(v*l)-1,int(v*r)+3):
            a,z=(k-b)/v,(k+b)/v
            if z>l and a<r:yield a,z
    def covered(rows,l,r,b):
        z=None
        for a,y in sorted(i for v in rows for i in intervals(v,l,r,b)):
            if z is None:
                if a>=l:return False
                z=y
            elif a>=z:break
            else:z=max(z,y)
        return z is not None and z>r
    X=[F(1,11)+F(2*i,B) for i in range(T+1)]
    assert covered(V,X[0],X[-1],F(1,13))
    assert X[-1]<F(1,2)
    for x in X:
        assert B*x%1==0 and minimum(C,x)>F(1,12)
        for side,c in [(-1,1),(1,32)]:
            assert nd((B//2+c)*(x+F(side,13*B)))<F(1,13)
            for q in range(2,7):
                for j in range(q):
                    assert minimum(V,x+F(side,13*B)+F(j,q))<F(1,13)
    for x,y in zip(X,X[1:]):
        mid=(x+y)/2
        assert covered(C,mid-F(1,13*B),mid+F(1,13*B),F(1,12))
        fee,lines,Z,wins=pair(C,B,x,y)
        assert (fee,len(lines),Z,wins)==(5,3+int(altered),1,[] if altered else [(1,2)])
        assert lines==({(0,1),(1,1),(2,2)}|({(1,0)} if altered else set()))
    for i,x in enumerate(X):
        for y in X[i+1:]:
            if altered:assert not pair(C,B,x,y)[-1]
    print('AB',T,'modified',altered,'consecutive',T,'R,H,Z,wins',fee,len(lines),Z,wins)
    if altered:
        t=F(1,11)+F(4,5*B)+F(2,5)
        assert minimum(V,t)>=F(6,55)-F(1,1000)>F(1,13)
        print('outside witness',t,'min',minimum(V,t))

def consecutive(T):
    B=4324320*T
    offsets=[c-(165 if c==5 else 660) for c in (1,2,-8,4,5,39,18,19,9,32)]
    C=[7]+[B+c for c in offsets]
    V=C+[B]; err=F(1,1000)
    assert 668*(T+1)*1000<B and len(set(V))==12 and gcd(*C)==1
    X=[F(1,11)+F(i,B) for i in range(T+1)]
    for q in range(2,7):
        for j in range(q):
            for side in (-1,1):
                z=F(1,11)+F(j,q)
                assert min([nd(7*z)]+[nd(c*z+F(side,13)) for c in offsets])+err<F(1,13)
    for q in (2,3):
        for a in range(q):
            for j in range(q):
                assert min([nd(F(a,q)),nd(F(7,11)+F(7*j,q))]+[nd(F(c,11)+F(a+c*j,q)) for c in offsets])+err<F(1,13)
    for i,x in enumerate(X):
        assert B*x%1==0 and minimum(C,x)>F(1,12)
        for side,v in [(-1,C[1]),(1,C[-1])]:
            assert nd(v*(x+F(side,13*B)))<F(1,13)
        for y in X[i+1:]:
            for q in (2,3):
                assert not pair(C,B,x,y,q)[-1]
    w=F(1,11)+F(2,5*B)+F(2,5)
    assert minimum(V,w)>=F(6,55)-err>F(1,13)
    print('unit circle-number gap',T,'q=2,3 all pairs covered; witness',w,'min',minimum(V,w))

def constant_gap():
    # Test uniform error margins for all old endpoint shifts, both families.
    for c7 in (7,18):
        S=[1,2,-8,4,5,39,c7,19,9,32]
        for q in range(2,7):
            for j in range(q):
                for s in (-1,1):
                    z=F(1,11)+F(j,q)
                    assert min([nd(7*z)]+[nd(c*z+F(s,26)) for c in S])+F(1,1000)<F(1,13)
        for a in range(3):
            for j in range(3):
                phase=[nd(F(c,11)+F(a+c*j,3)) for c in S]+[nd(F(7,11)+F(7*j,3)),nd(F(2*a,3))]
                assert (min(phase)+F(1,1000)<F(1,13)) if c7==18 or (a,j)!=(1,2) else (min(phase)-F(1,1000)>F(1,13))
    print('uniform endpoint and grid margins TEST')

def progression(P,r):
    # Count intercepts by shifting a cyclic window. This is a fixed lemma check.
    best=0
    for a in range(2,P-1):
        if gcd(a,P)!=1:continue
        Z={a*i%P for i in range(r)}
        count=sum(i in Z for i in range(r))
        for j in range(P):
            best=max(best,count)
            count+=(j+r)%P in Z
            count-=j in Z
    return best

def frame(r,b,t,s):
    return min(r*r-s*(r+b-t-1),2*t*r-t*t-t%2-s*t)

def geometry():
    for r in [6,7,8,9,10,11,25,50,75]:
        b=(2*r+2)//3
        s=7*r//6
        t=2*r-s-1
        assert frame(r,b,t,s)>0
        bp,bq=[progression(mod,r) for mod in (2*r-1,2*r+1)]
        assert max(bp,bq)<=b
        if r==50:assert (bp,bq)==(30,33)
        print('frame r,s,t,b,bp,bq,guarantee',r,s,t,b,bp,bq,frame(r,b,t,s))
        # Verify the weighted frame bound independently by path maximization.
        for T in (t,)+( (40,) if r==50 else () ):
            A=[[0]*(r+1) for _ in range(r+1)]
            total=0
            for i in range(r):
                for j in range(r):
                    d=min(i,j,r-1-i,r-1-j)
                    val=int(d<T//2)+int(d<(T+1)//2)
                    total+=val
                    A[i+1][j+1]=max(A[i][j+1],A[i+1][j],A[i][j]+val)
            assert A[r][r]<=2*T and total==2*(2*T*r-T*T-T%2)
    assert frame(50,33,40,52)==316 and frame(50,33,40,59)==22
    print('frame 50, b=33, t=40, for s=52,59:',316,22)

def levels(p,a):
    m=p**a; n=m+1; d=m//p
    t=lcm(*range(1,2*n+1))*m**3; B=m*t
    U=[r for r in range(1,m) if r%p]
    H=[t+r for r in U]
    E=[t-r for r in range(1,m) if not r%p and r%d]+[k*d for k in range(1,p)]
    C=H+E; V=C+[B]
    assert len(set(V))==m==len(V) and gcd(*C)==1 and all(v%m for v in C)
    assert all(any(v%j==0 for v in C) for j in range(2,m))
    assert all(B%j==0 for j in range(2,2*n+1))
    assert all(minimum(C,F(j,m))==F(1,m) for j in U)
    assert all(minimum(V,F(j,m)+F(s,n*B))<F(1,n) for j in U for s in (-1,1))
    # Closed form of the effective number of unit labels killed per row.
    def quota(v,z):
        g=gcd(v,m)
        return g*sum(gcd(k,m)==g and abs(k-v*z)<F(m,n) for k in range(int(v*z)-1,int(v*z)+3))
    ok={}
    for h in range(1,m):
        z=(h-F(1,n))/t
        ans=[j for j in range(m) if minimum(V,(j+z)/m)>=F(1,n)]
        if ans:ok[h]=ans
        assert ans==(U if h%d==0 else [])
        if h in (p,d):
            for v in C:
                assert quota(v,z)==sum(nd(v*(j+z)/m)<F(1,n) for j in U)
    assert sorted(ok)==list(range(d,m,d))
    if m==27:
        z=F(3,1)/(t+F(m,2))
        R=[r for r in U if F(m,2)<r<F(3*m,4)]
        assert R==[14,16,17,19,20]
        for r in R:
            j=-2*pow(r,-1,m)%m
            x=(j+z)/m
            assert minimum(H,x)>F(1,m) and minimum(E,x)<F(1,n)
        print('old B14, m=27, E covers every listed edge',R)
    print('levels p,alpha,m,winning heights,units each',p,a,m,sorted(ok),len(U))

def square(p):
    m=p*p;n=m+1
    t=2*n*m*m;B=m*t;z=(p-F(1,n))/t
    H=[t+r for r in range(1,m) if r%p]
    E=[t-p*i for i in range(1,p)]
    J=[0]+[j for j in range(m) if j%p]
    assert all(abs(v*z-p)<=F(1,n) for v in H)
    assert [j for j in J if minimum(H+E+[B],(j+z)/m)>=F(1,n)]==[0]
    print('square p,m,J,only win in J',p,m,len(J),0)
if __name__=='__main__':
    constant_gap()
    for T in (1,3,11):
        consecutive(T)
        for change in (False,True):gaps(T,change)
    geometry()
    for p in (2,3,5,7):square(p)
    for p,a in ((2,3),(3,3),(3,4),(5,3)):levels(p,a)
