"""PT019 FLIP. Only the named algebraic constructions, no search over inputs."""
from fractions import Fraction as F
from math import gcd, lcm
from itertools import combinations, product
from collections import defaultdict
assert __debug__
def norm(x):
    r=x%1
    return min(r,1-r)
def rd(x,m):
    return min(x%m,(-x)%m)
def score(V,x):
    a=x.numerator; d=x.denominator
    return F(min(rd(a*c,d) for c in V),d)
def par(n):
    P=n*(n-1); b=2+(n-1).bit_length(); H=b*(P-1); L=n//12
    eps=F((n-3)*b,4**(b-1))
    assert eps<F(3,32)
    return P,b,H,L,eps
def basics(n,V):
    assert len(set(V))==len(V)==n-1 and min(V)>0
    assert all(gcd(*(u for u in V if u!=v))==1 for v in V)
    assert all(any(v%q==0 for v in V) for q in range(2,2*n+1))
def obstruction(n):
    P,b,H,L,eps=par(n); m=n-1
    T=(2*H+L+1)*lcm(*range(1,2*n+1))
    C=[2*c*T+int(c in (5,6)) for c in [*range(3,m),m+1]]
    v=(8*m-1)*T+1; j=m*T+1; V=C+[j,v]
    basics(n,V)
    u=F(1,2*m*T); z=F(1,2*T); x=(m-2)*u
    th=F(1,n); be=F(1,m)
    assert score(C+[j],u)==be and norm(v*u)<th
    assert score(C+[v],u+z)==be and norm(j*(u+z))<th
    assert max(norm(c*z) for c in C)<F(1,P)
    assert norm((4-th)*2*n*T/v)==F((7*T-1),v)<th
    assert norm((4+th)*2*(m-1)*T/v)==((5+F(4,n))*T+1)/v<th
    assert score(V,x)>=be
    assert norm((v+j)*x-F(1,2))>2*th
    assert F(1,2*m)+F(6,P)<=th
    assert F(1,2*m*T)+F(5,2*P)<th
    hits=0
    for a in range(1,L+1):
        if a%2==0:
            # 8T-6T=2T; (10T+1)-5(8T-6T)=1.
            t=a*(8*m-1)//2-5*a
            assert t*(8*T-6*T)+a*(10*T+1)==a*v and max(abs(t),a)<=H
            continue
        assert rd(a*v,2*T)>2*H
        for r in range(1,L+1,2):
            assert rd(r*j,2*T)>2*H
            assert rd(r*j,2*T)>P*(F(1,2)-F(2*r,n))
            for sign in (-1,1):
                s=a*v+sign*r*j; f=a+sign*r
                A=a*(8*m-1)+sign*r*m
                assert A%2==0 and s==A*T+f
                t=A//2-5*f
                assert t*(8*T-6*T)+f*(10*T+1)==s and max(abs(t),abs(f))<=H
                D=F(abs(A),2*n*P)+F(2*abs(f),P)
                assert D<F(1,18)
                assert (1-eps)*(1-20*D**2)-eps>F(3,4)
                hits+=1
    print('I',n,'frequencies',hits,'min at escape',score(V,x))
def mix(n,allfreq):
    P,b,H,L,eps=par(n)
    T=(30*H if allfreq else 210*(H//6)); S=lcm(*range(1,2*n+1))
    K=n-13; assert K>=11 and T%30==0
    small=list(range(1,6)); low=[S*i for i in small]
    high=[S*T*i for i in range(1,K+1)]
    v=(K*15+20)*(T//15)*S; j=(K*15+18)*(T//15)*S
    C=small+low+high; V=C+[j,v]
    basics(n,V)
    R=15*H*(S+1); Q=T*S
    assert sum(w%Q for w in C)*H==R
    if allfreq:
        # Supported one-sided frequencies modulo Q are in [0,R].
        # No chain l,l+f,l+2f exists in that interval modulo Q.
        f=(v+j)%Q
        assert f==16*H*S and Q-f<=R<f and R<2*(Q-f)
        assert (1-eps)*(1-F(320,n*n))-eps>F(1,2)
    else:
        assert rd(v+j,Q)==7*Q//15>R
    def unit(coef,block,base,k,taken):
        if k==0: return
        if base not in taken:
            coef[base]+=k
            return
        i=next(i for i in range(2,len(block)) if i*base not in taken and (i+1)*base not in taken)
        coef[(i+1)*base]+=k; coef[i*base]-=k
    count=0; peak=0
    for w,o in combinations(V,2):
        taken={w,o}
        ab=product(range(-L,L+1),repeat=2) if allfreq else [(a,0) for a in range(1,L+1)]+[(0,a) for a in range(1,L+1)]
        for a,r in ab:
            if a==r==0: continue
            coef=defaultdict(int)
            total=a*w+r*o
            plain=sum(k*e for k,e in ((a,w),(r,o)) if e in small)
            unit(coef,small,1,plain,taken)
            top=total-plain
            if (v in taken) != (j in taken):
                other=j if v in taken else v
                k=min(range(-2,3),key=lambda z:rd(top-z*other,Q))
                if k: coef[other]=k
                top-=k*other
            d=round(F(top,Q))
            unit(coef,high,Q,d,taken)
            h=(top-d*Q)//S
            allowed=[i for i in small if i*S not in taken]
            mul,rem=divmod(abs(h),sum(allowed)); sg=1 if h>=0 else -1
            for i in allowed: coef[i*S]+=sg*mul
            unit(coef,low,S,sg*rem,taken)
            assert not (taken & set(coef)) and all(t in V for t in coef)
            assert sum(c*f for c,f in coef.items())==total
            peak=max(peak,max(map(abs,coef.values())))
            count+=1
    assert count==(n-1)*(n-2)//2*((2*L+1)**2-1 if allfreq else 2*L) and peak<=H
    Z=F(1,Q); m=K+1
    b0=15*(T//150)+6
    u=F(1,10)+(b0+F(1,m))*Z
    assert score(C+[j],u)>=F(1,n-1)
    assert norm(v*u)==F(1,3*m)<F(1,n)
    assert norm(j*u)==F(1,5)+F(1,5*m)
    assert norm(j*(u-Z))==F(1,5*m)<F(1,n)
    assert max(norm(c*Z) for c in C)<F(1,P)
    assert score(V,u+Z)>F(1,n)
    print('II',n,'mixed' if allfreq else 'single','certificates',count,'max coefficient',peak,'H',H,'min at u+z',score(V,u+Z))
def path(n):
    P,b,H,L,eps=par(n)
    T=12*P
    W=[1,1+T,T+T*T,T*T]
    C=[T**3*i for i in range(1,n-4)]
    V=W+C
    assert len(set(V))==n-1 and W[0]+W[2]==W[1]+W[3]
    Z=[F(1,2*T**i) for i in range(3)]
    for i,z in enumerate(Z):
        for j,v in enumerate(V):
            if j in [i,i+1]: assert norm(v*z)>=F(2,n)
            else: assert norm(v*z)<F(1,3*P)
    u=F(1,2*T)+F(1,4*T**2)+F(1,(n-1)*T**3)
    assert score(V[1:],u)>=F(1,n-1)
    assert norm(u)<F(1,n) and norm(u*W[1]-F(1,2))<F(1,n)
    assert norm(u*W[2]-F(1,2))>=F(1,n)
    assert score(V,u+Z[0])<F(1,n)
    assert score(V,u+Z[0]+Z[1])>=F(1,n-1)
    print('III',n,'two-edge escape',score(V,u+Z[0]+Z[1]))
if __name__=='__main__':
    for n in (14,24,38,62,122): obstruction(n)
    for n in (24,37,60): mix(n,False)
    for n in (32,37,50): mix(n,True)
    for n in (12,24,50): path(n)
    print('TEST OK')
