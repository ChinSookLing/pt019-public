"""PT019 LOCK. Python 3.9+. Integer-only or exact rational checks, no network."""
from math import gcd,lcm
from fractions import Fraction as F
from itertools import combinations

def band(n,b,j):
    # exact endpoints as integer numerators over D
    D=4*n*n*b
    return D,4*n*n*j+(2*n if 2*b<n else 0),4*n*n*j+4*(n-b)

def degree(D,l,r):
    return 2*((16*D+r-l-1)//(r-l))-2

def safe(n,v,a,D):
    return 0<a<D and all(n*min(a*y%D,-a*y%D)>D for y in v)

def envelope(n,r):
    return max(125*n-250*r,45*n-50*r,13*n-10*r)

def bounds():
    moves=labels=0
    for n in range(3,161):
        k=2*n//5
        best=[F(1)]
        for r in range(n):
            for b in range(1,min(k,n-r)+1):
                assert n*envelope(n,r+b) <= (n-2*b)*envelope(n,r)
                moves+=1
            best.append(min((n-2*b)*best[r+1-b]/n for b in range(1,min(k,r+1)+1)))
        assert best[-1]>=F(3,125)
        assert best[-1]==F(envelope(n,n),125*n) if n%5==0 else True
        k=(n-1)//2
        prod=F(1)
        for a in range(0,n-1,k):
            prod*=1-F(2*min(n-1-a,k),n)
        assert prod>=F(1,n*n)
        for b in range(1,n):
            D,l,r=band(n,b,0)
            assert r>l and degree(D,l,r)<64*n**3
            labels+=1
    for p in [1,2,3,8,12,20,30,45,75,250,351]:
        tri=list(range(1,p+1))+list(range(p-1,0,-1))
        c=[sum(x*y for x,y in zip(tri,tri[i:])) for i in range(2*p)]
        assert 3*c[0]==2*p**3+p and c[0]-c[1]==p
    assert F(3,16*25**2)<F(7,400)**2 and F(3,4*16**2)<F(3,1000)
    assert F(3,125)-F(1,500)-F(7,400)-F(3,1000)==F(3,2000)
    print("budget steps",moves,"window widths",labels,"kernel cases",11)

def actual():
    # N=10, b=2. The window spans exactly 33 complete base cycles.
    n=10; H=50*n-2; q=4*H+1
    d,l,r=band(n,2,1)
    base,rem=divmod(33*d,r-l)
    assert not rem and base>degree(d,l,r) and 4*H<q
    y=[i*Q for Q in (q,q+1) for i in range(1,5)]
    assert len(set(y))==8 and l*n>d and r*n<(n-1)*d
    # Each y has y+1 closed arcs meeting [0,1], measured over a common denominator.
    D=n*lcm(*y)
    arcs=[]
    for v in y:
        u=D//(n*v)
        for k in range(v+1):
            arcs.append((max(0,(n*k-1)*u),min(D,(n*k+1)*u)))
    used=right=0
    for a,b in sorted(arcs):
        used+=max(0,b-max(right,a))
        right=max(right,b)
    keep=F(D-used,D)
    assert keep>F(1,17000)
    print("exact N=10 window",F(l,d),F(r,d),"base",base,"q",q,
          "arcs in 1 base cycle",len(arcs),"strict fraction",keep)

def choose_phase(n,D,shifts,t0,extra):
    # t0 is an integer numerator over D. Return a phase numerator over 2D.
    # Avoid norms <5/(4N), for shifts plus the optional frequency N.
    arcs=[]
    def add(z,w):
        z%=D
        for a in (z-D,z,z+D):
            if a+w>0 and a-w<D:
                arcs.append((max(0,a-w),min(D,a+w)))
    for x in shifts: add(-x*t0,5*D//(4*n))
    if extra:
        for a in range(n): add(a*D//n,5*D//(4*n*n))
    end=0; best=(0,0)
    for a,b in sorted(arcs)+[(D,D)]:
        if a-end>best[1]-best[0]:
            best=end,a
        end=max(b,end)
    assert best[0]<best[1]
    t=sum(best)
    def far(s): return 4*n*min(s%(2*D),-s%(2*D))>=5*(2*D)
    assert all(far(t+2*x*t0) for x in shifts)
    assert not extra or far(n*t)
    return t

def family(n,all_labels):
    assert n>=30 and n%3==0
    m=n//3-1; H=50*n-2; Z=n+2
    Q=4*H*n+1
    offsets=[Z**i-1 for i in range(m)]
    D0=offsets[-1]
    B=40*n*n*lcm(*range(1,2*n+1))*(H*n+1)*(D0+n*n+1)
    W=B*Q**3
    centers=[W,W+B*Q,W+B*Q**2]
    fast=[c+d for c in centers for d in offsets]+[n*W]
    v=[1]+fast
    assert len(v)==len(set(v))==n-1
    assert m+1<=2*n//5 and m>n//4
    assert B>H*n*D0+64*n**3 and H*m<Q and Q>4*n*n
    assert F(2,Q)+F(D0,B)<F(1,4*n)
    assert all(W%d==0 for d in range(1,2*n+1))
    assert all((W//b)*(n-b)>=n for b in range(2,n))
    for c in centers:
        for i in range(m-2):
            assert Z*(c+offsets[i])-(Z+1)*(c+offsets[i+1])+c+offsets[i+2]==0
    # Any three terms from the fast set: the larger adjacent gap is > N times the other.
    assert all(b-a>n for a,b in zip(fast,fast[1:]))
    if n<=120:
        assert all(max(b-a,c-b)>n*min(b-a,c-b) for a,b,c in combinations(fast,3))
    count=0
    for b in range(2,n):
        for j in range(1,b):
            if gcd(j,b)!=1 or (not all_labels and j!=1): continue
            D,l,r=band(n,b,j)
            assert B%D==0 and (l+r)%2==0
            t0=(l+r)//2
            assert degree(D,l,r)<64*n**3 and min(fast)>degree(D,l,r)
            w0=choose_phase(n,D,offsets,t0,True)
            w1=choose_phase(n,D,offsets,t0,False)
            c0=Q*w0//(2*D); c1=Q*((w1-w0)%(2*D))//(2*D)
            # Q*x, Q^2*x, Q^3*x match w1-w0, w1-w0, w0 within 1/Q.
            X=c1*Q**2+c1*Q+c0
            den=B*Q**4
            a=t0*(den//D)+X
            assert l*den<a*D<r*den and safe(n,v,a,den)
            count+=1
    print("irregular N",n,"fast",len(fast),"bits",max(v).bit_length(),
          "labels",count,"all" if all_labels else "one per b")

def calibration():
    pairs=0
    for n in range(5,201):
        # For either list, i in a cut and j outside it have a short two-row relation.
        for start in (1,2):
            v=range(start,start+n-1)
            for x,y in combinations(v,2):
                g=gcd(x,y)
                a,b=y//g,x//g
                assert a*x-b*y==0 and 0<a<=50*n-2 and 0<b<=50*n-2
                pairs+=1
        assert safe(n,range(2,n+1),1,n+2)
        assert all(n*min(x,n-x)>=n for x in range(1,n))
    print("unfiltered pair certificates",pairs)


def thin(n):
    # High block gcd one. All labels of b=n-1 are checked for the common
    # numerator. Several labels are also substituted into every original row.
    b=n-1; q=n-3
    W=4*n*n*lcm(*range(1,2*n+1))
    P=W+1
    assert W%(4*n*n)==0 and W%(4*n*n*b)==0
    assert all(W%d==0 for d in range(1,2*n+1)) and W>n*n
    assert 42*5*n*17000 < 4*256*(n*n-9)
    def phase_ok(k,j):
        for m in (1,n):
            r=(m*(k*b-j*q))%(q*b)
            # require circular distance strictly > 2/n, which is a stronger
            # condition than the signed test for W and nW.
            if n*min(r,q*b-r)<=2*q*b: return False
        return True
    units=[k for k in range(1,q) if gcd(k,q)==1]
    assert len(units)>16
    c=[0]+[((i*i+3*i+(i//5))%5)-2 for i in range(2,n-3)]
    v=[1,W,n*W]+[s*P+b*e for s,e in enumerate(c,1)]
    assert len(v)==len(set(v))==n-1 and gcd(*v[1:])==1
    assert min(v[1:])==W and max(v[1:])==n*W
    js=[j for j in range(1,b) if gcd(j,b)==1]
    checked=set((js[0],js[len(js)//2],js[-1]))
    highest=0; total=0
    for j in js:
        idx=next(i for i in range(17) if phase_ok(units[i],j))
        k=units[idx]
        highest=max(highest,idx+1)
        if j not in checked: continue
        z=(P*j*q-k*b)//(b*q)+1
        A=z*q+k
        den=q*P
        assert 0<(A*b-j*den)*n*b<den
        assert safe(n,v,A,den)
        total+=len(v)
    print("thin N",n,"P bits",P.bit_length(),"units",len(units),
          "b labels",len(js),"max first index",highest,"direct row checks",total)


if __name__=="__main__":
    if not __debug__: raise RuntimeError("assertions required")
    bounds()
    actual()
    for n in (30,60,120,240): family(n,n<=120)
    calibration()
    for n in (4096,5000): thin(n)
    print("ALL OK")

