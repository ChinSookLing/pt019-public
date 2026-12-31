"""Integer and rational checks of the named examples. No population search."""
from fractions import Fraction as F
from math import gcd, lcm

def fdist(t):
    t%=1
    return min(t,1-t)

def ceil(t): return -((-t.numerator)//t.denominator)

def params(n,r):
    p=3
    P=W=F(1)
    ps=[]
    while True:
        if all(p%q for q in ps if q*q<=p):
            if P*p>2*n: break
            P*=p
            W*=F(p,p-1)
            ps.append(p)
        p+=2
    R=len(ps)
    A=2**R+128*r
    K=max(32*(1+(2*n).bit_length()),16*A,ceil(6*A*W))
    K+=K%2
    return R,W,K

# length of {x in [0,t] : ||x|| < a}, using oriented integral for t<0
def cum(t,a):
    k=int(t//1)
    f=t-k
    return 2*a*k+min(f,a)+max(0,f-1+a)

def band(t0,t1,n):
    a=F(1,n)
    assert t1>t0
    z=(cum(t1,a)-cum(t0,a))/(t1-t0)
    assert 0<=z<=1
    return z

def pay(n,K,x,e,ys):
    c=2*n-14*K
    assert n>=64*K and x<=c<e and len(ys)<=K
    delta=F(K,4*n**3)
    z=F(e*K,n**2)
    hits=[]
    total=F(0)
    for y in ys:
        if gcd(x,y)!=1:continue
        q=x+y
        assert c<q<=2*n-2*K
        a=pow(x,-1,q)
        t=F(a,q)
        amount=band(e*(t-delta),e*(t+delta),n)
        if not amount:continue
        total+=amount
        h=(e*a)%q
        if h*2>q:h-=q
        ell=(e-h*x)//q
        assert e==q*ell+h*x and ell!=0
        assert abs(h)<2+z/2 and abs(ell-F(e,2*n))<2+9*z/2
        assert gcd(abs(ell),x)==gcd(e,x)
        assert amount<=F(2,n)+4/z
        hits.append((q,h,ell))
    assert total<=128
    if z<=2: assert len(hits)<=115
    else: assert len(hits)<=17*z
    return len(hits),len(set(a[2] for a in hits)),total

def audit_tables():
    print("CROSSINGS parameters: N r R W K cap 64K")
    for n,r in ((10**6,4),(10**7,3),(10**9,100),(10**12,10**6),(10**18,10**12)):
        R,W,K=params(n,r)
        print(n,r,R,W,K,2*n-14*K,64*K)
        assert n>=64*K
    print("row check: n K x e gcd hit_count ell_count total_mass")
    n=65536;K=1024;c=2*n-14*K
    # One missing low vertex, a fixed high vertex, multiples of x, and unbounded sizes.
    for x,ys in [(17,range(c+2,c+2*K+1,2)),
                 (n-6*K,range(n+1,n+2*K,2)),
                 (n+1,range(n-8*K+2,n-6*K+1,2))]:
        q=x+ys[0]
        for e in [q*2,2*x+q,lcm(q,q+2),2*x*(1+c//x),q*31+x*7,n**2+3,10**40+9]:
            print(n,K,x,e,gcd(x,e),*pay(n,K,x,e,ys))
    # e=2*x is an exact proportionality. It never hits when x is a retained vertex.
    assert pay(n,K,n+1,2*(n+1),range(n-8*K+2,n-6*K+1,2))[0]==0

def micro(n,K,d,v,s_range,ws,sign):
    assert n>=64*K and d>n-6*K and d<n and v%d==0
    B=F(1)+F(K,2*n)
    ss=[s for s in s_range if gcd(s,d)==1]
    assert len(s_range)==K
    mass=[F(0)]*len(ws)
    known=None
    for s in ss:
        j=(sign*pow(s,-1,d))%d
        for i,w in enumerate(ws):
            assert w%d or w>=v
            mass[i]+=band(F(w*j,d)+F(w,n*v),F(w*j,d)+F(w,n*v)*B,n)
        t=F(j,d)+(1+B)/(2*n*v)
        if known is None and min(fdist(w*t) for w in [v]+ws)>F(1,n):
            known=(s,j,t)
    assert max(mass)<=20
    print("micro",n,d,v,"units",len(ss),"mass",*(str(a) for a in mass))
    print("strict witness",known)
    assert known
    return known

def audit_micro():
    n=65536;K=1024;d=n-2;v=lcm(n,d)
    ss=range(K,2*K)
    s0=next(s for s in ss if gcd(s,d)==1)
    ws=[n*v,n*v//2+d//2,v+d-s0,10**30+11]
    s,j,t=micro(n,K,d,v,ss,ws,1)
    assert min(fdist(t*u) for u in range(1,2*n-14*K+1) if u!=d)>F(1,n)
    d=n-5*K
    v=2*d
    ss=range(6*K,7*K)
    ws=[v*n, v*(n//2)+d//2, (n-3)*d+1]
    s,j,t=micro(n,K,d,v,ss,ws,-1)
    assert min(fdist(t*u) for u in range(1,n) if u!=d)>F(1,n)

def audit_tight():
    # Scaled-up single substitution. [a,2a] all nonunits modulo d.
    n=10**9+4; d=n-2
    assert d%6==0
    K=params(n,1)[2]
    assert n>=64*K and 2*d>2*n-14*K and d>n-6*K
    print("tight example N,d,K",n,d,K)
    for W in [n,n+1,n*31,10**40*n,10**41+17]:
        t=F(1,n) if W%n else F(1,n)-F(1,(n+1)*W)
        assert F(1,n+1)<=t<=F(1,n)
        low=min(fdist(t),fdist((n-1)*t),fdist(2*d*t),fdist(W*t))
        assert low>=F(1,n+1)
        print("attach",W,t,low)

if __name__=="__main__":
    audit_tables()
    audit_micro()
    audit_tight()
    print("TEST OK")
