"""PT-019 SWEEP-ORBIT. Python 3.9+, exact arithmetic only.
Checks specified inputs and one-dimensional interval arrangements. No speed-list search.
"""
from fractions import Fraction as F
from math import gcd,lcm
from collections import defaultdict,Counter
if not __debug__:raise RuntimeError("Assertions required")

def norm(x):return abs(x-round(x))

def counts(p,a,b):
    # Sweep sigma for one specified p^b divisor. Endpoints of open intervals
    # are checked separately. Level axis r runs from 1 to D-1.
    m=p**a;D=m//p;g=p**b;n=m//g;N=m+1
    top=p*F((m*N-m),(m-p)*N-1)
    events=defaultdict(lambda:[0,0])
    for r in range(1,D):
        for k in range(1,n):
            if k%p==0:continue
            lo=p*F(g*k*N-m,p*r*N-1)
            hi=p*F(g*k*N+m,p*r*N-1)
            if lo>top:break
            events[lo][0]+=1
            events[hi][1]+=1
    events[top]
    running=mx=0
    for x,(start,end) in sorted(events.items()):
        if x>top:break
        running-=end
        assert running>=0
        mx=max(mx,running)
        if x==top:break
        running+=start
        mx=max(mx,running)
    assert mx==n-n//p
    return mx

def margin(v,x):
    r=v*x.numerator%x.denominator
    return F(min(r,x.denominator-r),x.denominator)

def cert(V,x):return min(margin(v,x) for v in V)

def pins(C,m,B):
    for i,w in enumerate(C):
        for v in C[i:]:
            g=gcd(v,w);c=g*((v+w)//(m*g)+1)
            assert B*((m+1)*c-v-w)>2*v*w-v-w

def family(a):
    m=3**a;N=m+1;D=m//3;theta=F(1,N)
    t=10*m**3*lcm(*range(1,2*N+1));B=m*t
    U=[r for r in range(1,m) if r%3]
    H=[t+r for r in U]
    J=[7*t//10-3*d for d in range(1,D) if d%3]
    K=[t-r for r in range(27,m,27)]
    S=[D]+[9*b for b in range(2,m//9) if b%3]
    E=J+K+S; C=H+E; V=C+[B]
    assert len(V)==len(set(V))==m and gcd(*V)==1
    assert len(E)==D-1 and all(v%m for v in C)
    assert max(H)*(m-3-theta)<=t*(m-3+theta)
    assert all(any(v%q==0 for v in C) for q in range(2,m))
    assert all(B%q==0 for q in range(2,2*N+1))
    pins(C,m,B)
    def block(v,j,h):
        x=j*N*t+h*N-1;d=N*t*m
        r=v*x%d
        return min(r,d-r)*N<d
    def winners(h):
        return [j for j in range(m) if not any(block(v,j,h) for v in V)]
    assert all(not winners(h) for h in (0,1,2,3,4,5))
    assert winners(6)==U
    old=[3**i for i in range(1,a)]
    assert all(not winners(h) for h in old)
    assert all(cert(V,F(j,m)+side*theta/B)<theta for j in U for side in (-1,1))
    scores=Counter()
    for v in E:
        pay=sum(F(sum(block(v,j,h) for j in U),h) for h in old)
        scores[pay]+=1
        if v in J:assert pay==1+sum(F(3,3**i) for i in range(2,a,2))
        if v in K:assert pay==1
        if v in S:assert pay==0
    oldmass=sum(y*scores[y] for y in scores)
    assert oldmass>=D-1
    # Enumerate permitted targets using v/g inverse on the smaller modulus.
    lost=set(); most=0
    for v in E:
        g=gcd(m,v);n=m//g
        cap=0
        for r in range(1,D):
            z=F(3*r*N-1,N*t); x=v*z
            for k in (int(x),int(x)+1):
                if abs(k-x)>=1-theta or gcd(k,m)!=g:continue
                j0=(-k//g*pow(v//g,-1,n))%n
                for j in range(j0,m,n):
                    assert j%3 and block(v,j,3*r)
                    cap+=1;lost.add((r,j))
        assert cap<=len(U)
        most=max(cap,most)
    assert not any((2,j) in lost for j in U)
    ans=(D-1)*len(U)-len(lost)
    x=F(1,m)+F(6*N-1,N*B)
    assert cert(V,x)==theta
    good=[r for r in range(1,D) if r%9 and not (7<=7*r%30<=13 or 17<=7*r%30<=23)]
    assert ans==len(U)*len(good)
    assert all(((r,j) in lost)==(r not in good) for r in range(1,D) for j in U)
    assert ans>=len(U)
    assert block(D,0,m-3)
    if a<=4:
        assert ans==sum(len(winners(3*r)) for r in range(1,D))
    print('family m, old heights all blocked, old weight, r=2 wins, unit-grid wins, max row, witness minimum',m,old,oldmass,len(U),ans,most,theta)

def square_equality(p):
    # All E rows exhaust their maximum on the whole unit grid.
    m=p*p;D=p;N=m+1;t=2*m*m*N;theta=F(1,N)
    H=[t+i for i in range(1,m) if i%p]
    E=[t-i*p for i in range(1,p)]
    V=H+E+[m*t]
    assert len(V)==m
    assert all(cert(V,(j+(p*r-theta)/t)/m)<theta for j in range(m) if j%p for r in range(1,D))
    w=F(m-p,1)-theta
    assert cert(V,w/(t*m))>=theta
    print('exact tie; zero tag works',p,m)

def two():
    m=16;p=2;N=17;t=800;v=154
    levels=[r for r in range(1,m//2) if any(margin(v,(j+(2*r-F(1,N))/t)/m)<F(1,N) for j in range(1,m,2))]
    assert len(levels)>4
    print('binary exception v,t,g,levels,capacity,target',v,t,gcd(v,m),levels,2*len(levels),8)

def mixed():
    # Example where the simple band about t does not apply.
    p=3;m=27;D=9;N=28;U=10*27*1000;t=U//10;B=m*t
    H=[U+j for j in range(1,m) if j%p]
    E=[3,6,9,12,15,18,21,24]
    V=H+E+[B]; assert max(H)<B and gcd(*V)==1
    assert all(norm(F(t*p*r,U))>=F(1,N) for r in range(1,D))
    assert all(abs(F(p*r*v,U)-p*r)<=F(1,N) for r in range(1,D) for v in H)
    x=(1+F(p,U))/m
    assert cert(V,x)>=F(1,N)
    print('alternative scale',U,t,x,cert(V,x))

def composite():
    m,N,D,c=35,36,5,7
    t=10*m**3*lcm(*range(1,2*N+1))
    B=m*t;theta=F(1,N)
    H=[t+i for i in range(2,m) if i%c]
    E=[2*t+1,2*t+2,t-14,t-21,84]
    C=H+E; V=C+[B]
    U=[j for j in range(1,m) if gcd(j,m)==1]
    assert len(set(V))==len(V)==m and gcd(*V)==1
    assert all(v%m for v in C) and len(H)==29
    assert all(any(v%q==0 for v in C) for q in range(2,m))
    assert all(B%q==0 for q in range(2,2*N+1))
    assert all(cert(V,F(j,m)+sign*theta/B)<theta for j in U for sign in (-1,1))
    T=lambda r,j:(j+F(c*r*N-1,N*t))/m
    assert all(v%c and abs(v*F(c*(D-1)*N-1,N*t)-c*(D-1))<=theta for v in H)
    assert all(v*F(c*(D-1)*N-1,N*t)<=m-(1-theta) for v in E if gcd(v,m)>1)
    assert margin(84,T(4,0))<theta
    cols=[(r,j) for r in range(1,D) for j in U]
    cap=[sum(margin(v,T(r,j))<theta for r,j in cols) for v in E]
    count=[sum(cert(V,T(r,j))>=theta for j in U) for r in range(1,D)]
    win=next((r,j) for r,j in cols if cert(V,T(r,j))>=theta)
    assert cert(V,T(*win))==theta
    assert sum(count)>=len(cols)-3*len(U)-4*(D-1)==8
    assert cap[0]<=8 and cap[1]<=8 and max(cap[2:])<=24
    print('composite m, H, E debits, wins by r, first win',m,len(H),cap,count,win)

def conditional_bound():
    # Non-unit capacity in mixed moduli. Test the open boundaries at the
    # same time as the generic sigma, with epsilon=theta.
    for m,q in [(35,7),(72,12),(105,15),(64,8),(90,15)]:
        D=m//q;N=m+1
        Fm=sum(gcd(j,m)==1 for j in range(m))
        assert m==D*q and Fm>=4*D
        checked=0
        for g in range(2,m):
            if m%g:continue
            n=m//g;fn=sum(gcd(j,n)==1 for j in range(n))
            top=q*F(m*N-m,N*(m-q)-1)
            events=defaultdict(lambda:[0,0])
            for r in range(1,D):
                for b in range(1,n):
                    if gcd(b,n)>1:continue
                    lo=q*F(g*b*N-m,N*q*r-1)
                    hi=q*F(g*b*N+m,N*q*r-1)
                    if lo>top:break
                    events[lo][0]+=1
                    events[hi][1]+=1
                    assert sum((v*g+g*b)%m==0 and gcd(v,m)==1 for v in range(m))==Fm//fn
            events[top]
            running=0
            for x,(start,end) in sorted(events.items()):
                if x>top:break
                running-=end
                assert 0<=running<=fn
                if x==top:break
                running+=start
                assert 0<=running<=fn
            checked+=1
        print('general capacity m, q, D, phi(m), gcd cases',m,q,D,Fm,checked)

if __name__=='__main__':
    for p,a in [(3,2),(3,3),(3,4),(3,5),(5,3),(5,4),(7,3)]:
        print('interval maximum counts',p,a,[counts(p,a,b) for b in range(1,a)])
    for a in (3,4,5):family(a)
    for p in (2,3,5,7):square_equality(p)
    two();mixed()
    conditional_bound();composite()
