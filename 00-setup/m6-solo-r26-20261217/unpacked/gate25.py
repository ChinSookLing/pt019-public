"""R25. Exact conditional counts over a fixed-order slab."""
from fractions import Fraction as F
from math import ceil,floor,lcm
from gate21 import walk,horizon
from gate22 import fs
from gate24 import norm,ok,forge as old
if not __debug__:raise RuntimeError('assertions required')

def C(n):return n*(n-1)//2

def moments(n,m,a,b):
    """Sum f, i*f, binom(f,2) for i=0..n-1, f=floor((ai+b)/m)."""
    assert m>0 and n>=0
    stack=[]
    while True:
        u,a=divmod(a,m);v,b=divmod(b,m)
        h=(a*(n-1)+b)//m if n else 0
        stack.append((n,u,v,h))
        if not h:break
        n,m,a,b=h,a,m,m+a-1-b
    S=I=Q=0
    for n,u,v,h in reversed(stack):
        S,I,Q=n*h-S,C(n)*h-Q,n*C(h)-I
        X=C(n);Y=n*(n-1)*(2*n-1)//6
        S,I,Q=(S+u*X+v*n,I+u*Y+v*X,
               Q+u*I+v*S+(u*u*Y+(2*u*v-u)*X)//2+n*C(v))
    return S,I,Q

def periodic(n,a,b,P,c):
    """Sum G(ai+b); G(x+1)-G(x)=[x%P<c], G(0)=0."""
    assert 0<c<P
    S,I,Q=moments(n,P,a,b)
    A,B,D=moments(n,P,a,b+P-c)
    extra=a*(B-I)+(b-c)*(A-S)-P*(D-Q)
    return a*C(n)+b*n+(c-P)*S-extra

def bands(N,W,L,R):
    """Return right edge of order slab and clipped AP families.
    Tuple (count, left step, left start, right step, right start), rational units."""
    L,R=F(L),F(R);alpha=F(1,N)
    V=sorted(set(W),key=lambda v:(v*L%1,v))
    assert V and 0<=L<=R<1
    end=R;edges=[]
    for i,x in enumerate(V):
        y=V[(i+1)%len(V)]
        h=floor(y*L)-floor(x*L)-int(i+1==len(V))
        E=y-x
        if E<0:end=min(end,F(h,E))
        edges.append((x,y,h,E))
    out=[]
    for x,y,h,E in edges:
        l,r=L,end
        if E>0:l=max(l,(h+2*alpha)/E)
        if E<0:r=min(r,(h+2*alpha)/E)
        if not E and -h<2*alpha:continue
        if l>r:continue
        i=ceil(x*l+alpha);j=floor(y*r-h-alpha)
        if i>j:continue
        a=F(1,y);c=F(1,x)
        for z in sorted({i,j}):
            lo=max(l,(z+h+alpha)/y);hi=min(r,(z-alpha)/x)
            assert lo<=hi
            out.append((1,0,lo,0,hi))
        if j-i>1:
            out.append((j-i-1,a,(i+1+h+alpha)/y,c,(i+1-alpha)/x))
    return end,out

def trim(H,l,r):
    n,a,b,c,d=H
    if r<b or l>d+c*(n-1):return []
    if n==1:return [(1,0,max(l,b),0,min(r,d))]
    i=max(0,-((d-l)//c));j=min(n-1,(r-b)//a)
    if i>j:return []
    out=[(1,0,max(l,b+a*k),0,min(r,d+c*k)) for k in sorted({i,j})]
    if j-i>1:out.append((j-i-1,a,b+a*(i+1),c,d+c*(i+1)))
    return out

def setup(N,V,tail,rows,hold=F(0)):
    D=lcm(hold.denominator,*(N*v for v in V),*(z.denominator for H in rows for z in H[1:]))
    data=[(n,int(D*a),int(D*b),int(D*c),int(D*d)) for n,a,b,c,d in rows]
    H0=int(D*hold)
    def score(l,r):
        pieces=[p for H in data for p in trim(H,l,r)]
        size=sum((c-a)*C(n)+n*(d-b+1) for n,a,b,c,d in pieces)
        votes=[]
        for w in tail:
            P=D//w;g=P//N
            if 2*g+H0>P:
                votes.append(size)
                continue
            votes.append(sum(periodic(n,c,d+g+H0,P,2*g+H0-1)-periodic(n,a,b+g+H0-1,P,2*g+H0-1)
                       for n,a,b,c,d in pieces))
        assert all(0<=x<=size for x in votes)
        return size,votes,size-sum(votes)
    return D,score

def choose(V,tail,rows,compress=True,hold=F(0),free=()):
    N,U=norm(V)
    tail=tuple(sorted(set(tail)))
    assert set(tail)<=set(U)
    assert not (hold and compress)
    assert not free or (2*len(free)<N and min(free)*hold>=horizon(N,len(free)))
    D,score=setup(N,U,tail,rows,hold)
    l=0;r=D-1
    size,votes,s=score(l,r)
    info=dict(D=D,size=size,votes=votes,slack=s,windows=sum(H[0] for H in rows),steps=0)
    if s<=0:
        info['state']='empty' if len(tail)<=1 or size==0 else 'OPEN'
        return None,info
    while l<r:
        m=(l+r)//2
        if score(l,m)[2]>0:r=m
        else:l=m+1
        info['steps']+=1
    t=F(l,D)
    info['grid']=t
    if hold:
        assert all(F(1,N)<=w*t%1<=1-F(1,N)-w*hold for w in U if w not in free)
    if free:
        t,k=walk(N,free,t)
        info['walk']=k
        assert t<=info['grid']+hold
    assert ok(N,V,t) and 0<t<1
    if compress:
        lo=min(H[2] for H in rows)
        t=max(lo,max(F(N*floor(w*t)+1,N*w) for w in U))
    assert ok(N,V,t)
    info['state']='first' if len(tail)<=1 and compress else 'witness'
    return t,info

def slab(V,front,L,R):
    N,U=norm(V)
    W=set(front)
    assert W and W<=set(U)
    end,rows=bands(N,W,L,R)
    t,info=choose(V,set(U)-W,rows)
    info['end']=end
    return t,info

def packet(V,whole=False):
    """Recognize the even family shape. No rational approximants required."""
    N,U=norm(V)
    if N<6 or N%2 or len(U)!=N-1 or U[0]!=1:return None,{}
    k=N//2;K=U[1]
    if K%N or U[1:k+1]!=tuple(K+2*j for j in range(k)):return None,{}
    a=F(1,N);tau=F(1,4*N*N)
    lo=a+F(1,3*N*N);hi=a+F(1,2*N*N)
    i=ceil(K*lo+a);j=floor(K*hi+a)
    if j<i:return None,{}
    b=(i-a)/K
    # Verify the whole train fits the first circular gap, using the worst end.
    if (K+2)*(b-tau/K)<i+a or b-tau/K<a:return None,{}
    if hi*(N-2)>=1:return None,{}
    rows=[(j-i+1,F(1,K),b-tau/K,F(1,K),b)]
    if not whole:return choose(V,U[k+1:],rows,False)
    T=tau/K
    start=b-T
    W=U[k+1:]
    for r in range(len(W),0,-1):
        if W[-r]*T>=horizon(N,r):break
    else:r=0
    return whole_train(V,start,K,j-i+1,T,W[:len(W)-r],W[len(W)-r:])

def whole_train(V,start,K,M,T,paid,free):
    """Precondition: the front accepts all M complete windows."""
    N,U=norm(V)
    assert M>=1 and (not free or 2*len(free)<N and min(free)*T>=horizon(N,len(free)))
    D=lcm(N,K,start.denominator,T.denominator)
    def votes(w,h):
        g=D//N;extra=int(w*T*D)
        if 2*g+extra>D:return h
        a=w*(D//K);b=int(w*start*D)+g+extra-1
        return fs(h,D,a,b)-fs(h,D,a,b-(2*g+extra-1))
    def slack(h):return h-sum(votes(w,h) for w in paid)
    Z=slack(M)
    info=dict(size=M,slack=Z,votes=[votes(w,M) for w in paid],steps=0,
              free=len(free),hold=T,D=D)
    if Z<=0:return None,info
    l=0;r=M
    while r-l>1:
        m=(l+r)//2
        if slack(m)>slack(l):r=m
        else:l=m
        info['steps']+=1
    t=start+F(l,K)
    info['grid']=t
    assert all(F(1,N)<=w*t%1<=1-F(1,N)-w*T for w in U if w not in free)
    if free:
        t,info['walk']=walk(N,free,t)
        assert t<=info['grid']+T
    assert 0<t<1 and ok(N,V,t)
    return t,info

def forge(V):
    V=tuple(V);n,U=norm(V)
    t,q=packet(V,True)
    if t:return t,'whole'
    t,q=packet(V)
    if t:return t,'packet'
    L=F(1,n*U[0])
    for d in (None,*range(2,n+1)):
        l=L if d is None else F(1,d)
        for j in range(len(U)-1,0,-1):
            t,q=slab(V,U[:j],l,F(1,2))
            if t:return t,'slab'
    return old(V)

def family(N,big=1):
    assert N>=6 and not N%2 and big>=1
    Q=N*N;K=12*N**4*Q*big
    return (1,*(K+2*j for j in range(N//2)),*(2*K+K//Q+i for i in range(1,N//2-1)))
