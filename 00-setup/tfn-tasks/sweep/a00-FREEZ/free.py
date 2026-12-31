"""PT-019 FREEZ. Python 3.10+. Integer-only. An OPEN reply is inconclusive."""
from math import gcd, lcm
from argparse import ArgumentParser
from json import dumps
from solve import certificate, samples, check, solve as oldsolve

def tally(p,c,x):
    q,r=divmod(x,p)
    return q*c+min(r,c)

def count(p,r,a,b):
    c=2*r-1
    return tally(p,c,b+r-1)-tally(p,c,a+r-1)

def forest(n,D,W,credit=True):
    # Increasing speeds. Reverse this list for Free.Valid.
    J=[]
    for w in sorted(set(W)):
        assert D%(n*w)==0
        s=max((gcd(w,v) for v,_,_ in J),default=0) if credit else 0
        J.append((w,D//(n*w),s))
    return J

def terms(D,J):
    for w,r,s in J:
        yield 1,D//w,r
        if s:
            yield -1,D//s,r

def cost(D,J,a,b):
    return sum(sign*count(p,r,a,b) for sign,p,r in terms(D,J))

def cap(D,J,K):
    return sum((2*r-1)*((w-s)*K+D*(1+bool(s))) for w,r,s in J)

def pick(a,b,f,*,signed=False):
    assert a<b and f(a,b)<b-a
    depth=0
    while b-a>1:
        m=(a+b)//2
        if f(a,m)<m-a:
            b=m
        else:
            a=m
        depth+=1
    assert f(a,b)<=0 if signed else f(a,b)==0
    return a,depth

def floors(k,p,h,y):
    # Sum of floor((h*i+y)/p), 0<=i<k, including negative y.
    ans=0
    while True:
        u,h=divmod(h,p)
        v,y=divmod(y,p)
        ans+=u*(k*(k-1)//2)+v*k
        if h*k+y<p: return ans
        k,y=divmod(h*k+y,p)
        h,p=p,h

def aggregate(g,D,J,a,b):
    # Sum across all g disjoint translates by period D/g.
    d=D//g
    ans=0
    for sign,p,r in terms(D,J):
        H=gcd(p,d)
        m=g//(p//H)
        q,c=divmod(2*r-1,H)
        ans+=sign*m*(q*(b-a)+tally(H,c,b+r-1)-tally(H,c,a+r-1))
    return ans

def across(g,D,J,x,l,u):
    d=D//g
    ans=0
    for sign,p,r in terms(D,J):
        y=x+l*d+r-1
        ans+=sign*(floors(u-l,p,d,y)-floors(u-l,p,d,y-(2*r-1)))
    return ans

def read(g,D,J,a,b):
    if g==1:
        return pick(a,b,lambda l,u:cost(D,J,l,u))
    # scale the interval potential by subtracting (g-1)*length
    agg=lambda l,u:aggregate(g,D,J,l,u)-(g-1)*(u-l)
    x,k=pick(a,b,agg,signed=True)
    j,t=pick(0,g,lambda l,u:across(g,D,J,x,l,u))
    return x+j*(D//g),k+t

def seed(n,U):
    for name,a,d in samples(n):
        if check(n,U,a,d):return name,a,d
    d=n*lcm(*U)
    lines=forest(n,d,U)
    if cost(d,lines,0,d)<d:
        a,_=pick(0,d,lambda l,h:cost(d,lines,l,h))
        assert check(n,U,a,d)
        return 'whole',a,d

def attempt(N,C,W,n=None,start=None,*,lifts=True,credit=True,exact=False):
    # C contains the original core speeds, all multiples of g.
    g=gcd(*C) if lifts else 1
    U=[v//g for v in C]
    if n is None:n=len(C)+1
    if not 2<=n<=N: return
    if start is None:start=seed(n,U)
    if start is None:return
    name,a,d=start
    assert check(n,U,a,d)
    B=max(U)
    D=lcm(g*d,N*lcm(*C,*W),g*N*n*B)
    h=D//g
    centre=a*(h//d)
    L=(N-n)*(h//(N*n*B))
    l,b=centre-L,centre+L+1
    if exact:
        # All points of the same winding-number interval at threshold N.
        l=max((a*w//d)*(h//w)+h//(N*w) for w in U)
        b=1+min((a*w//d+1)*(h//w)-h//(N*w) for w in U)
    assert 0<l<b<=h
    J=forest(N,D,W,credit)
    K=b-l
    total=aggregate(g,D,J,l,b)
    if total>=g*K:return
    x,depth=read(g,D,J,l,b)
    assert check(N,C+W,x,D)
    # The single selected translate need not have positive interval budget
    # when the first bisection is over x. The point has zero charge.
    info=dict(rule='attach',core=len(U),tail=len(J),seed=name,threshold=n,
              shifts=g,steps=depth,interval='full' if exact else 'symmetric',
              net_bound=cap(D,J,K)<D*K,plain_bound=2*K*len(J)+2*N*sum(r for _,r,_ in J)<N*K,
              grid_bits=D.bit_length(),shortfall=g*K-total)
    # Same component. Its leftmost time has a much smaller denominator.
    p,q=0,1
    for w in C+W:
        c=N*(x*w//D)+1
        if c*q>p*N*w:p,q=c,N*w
    assert 0<p<q and p*D<=x*q and q<=N*max(C+W) and check(N,C+W,p,q)
    return p,q,info

def solve(N,V):
    if N<2 or len(V)!=N-1 or not all(type(w)==int and w for w in V):
        raise ValueError('N >= 2 and exactly N-1 nonzero integer speeds required.')
    g=gcd(*V)
    A=sorted({abs(w)//g for w in V})
    def done(a,d,info):
        return dict(info,N=N,gcd=g,status='PASS',**certificate(N,V,a,d*g))
    # Infer G from candidate lower boundaries. Always includes the smallest even.
    for G in A:
        if check(N,A,N*G+2,2*N*G):
            return done(N*G+2,2*N*G,dict(rule='half',scale=G))
    # The j=1 probe is also allowed as a direct test when N<6.
    for G in A:
        for j in range(1,max(2,((N-2)//2).bit_length())):
            if check(N,A,N*G+2*(2**j),2*N*G):
                return done(N*G+2*(2**j),2*N*G,dict(rule='dyadic',scale=G,j=j))
    old=oldsolve(N,V)
    if old['status']=='PASS':return old
    # Gap order is only a search heuristic.
    cuts=sorted(range(1,len(A)),key=lambda k:A[k]//A[k-1],reverse=True)
    for k in cuts:
        C,W=A[:k],A[k:]
        for n in sorted({k+1,2*k}):
            if n>N:continue
            g0=gcd(*C)
            start=seed(n,[w//g0 for w in C])
            if not start:continue
            for exact in (False,True):
                out=attempt(N,C,W,n,start,exact=exact)
                if out:return done(*out)
    return dict(status='OPEN',N=N,gcd=g)

def chains():
    # 46 runners. Every old denominator except 47 divides B.
    B=12*46*lcm(*(d for d in range(1,93) if d!=47))
    C=[1,2,3,4,5]
    bases=[B,B+1,B+3,B+5,B+7]
    W=[u*2**j for u,h in zip(bases,[23,5,4,4,4]) for j in range(h)]
    return C,sorted(W)

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('N',type=int,nargs='?')
    p.add_argument('speeds',nargs='*',type=int)
    p.add_argument('--chains',action='store_true')
    arg=p.parse_args()
    if arg.chains:
        C,W=chains()
        print(dumps(solve(46,C+W),indent=2))
    elif arg.N is None:p.error('Provide N and the signed speeds, or --chains')
    else:print(dumps(solve(arg.N,arg.speeds),indent=2))
