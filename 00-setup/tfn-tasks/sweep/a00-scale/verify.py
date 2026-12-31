"""PT-019 SCALE. Exact arithmetic for stated examples and numerical bounds."""
from fractions import Fraction as F
from math import gcd, factorial, isqrt, lcm, prod
from itertools import combinations

def fold(a):
    a = a%1
    return min(a,1-a)

def margin(V,t):
    return min(fold(v*t) for v in V)

def radius(V,A):
    # intersection of all [ (a-r)/v, (a+r)/v ]
    r=max(F(abs(v*b-w*a),v+w) for (v,a),(w,b) in combinations(zip(V,A),2))
    left=max((a-r)/v for a,v in zip(A,V))
    right=min((a+r)/v for a,v in zip(A,V))
    assert left==right and r==max(abs(v*left-a) for v,a in zip(V,A))
    return r,left

def simplex(s):
    L=2*s+2
    digits=[(a,b,s-a-b) for a in range(s+1) for b in range(s+1-a)]
    V=[a+b*L+c*L**2 for a,b,c in digits]
    A=[b+c*L for a,b,c in digits]
    B=[c for a,b,c in digits]
    N=len(V)+1
    assert len(set(V))==N-1 and gcd(*V)==1
    assert all(v+(1-L)*(z+w)==s for v,z,w in zip(V,A,B))
    u=F(1,2*s)
    assert u*(1-L)+1==-u
    t=u*(1-F(1,L)-F(1,L**2))
    for v,z,w in zip(V,A,B):
        assert 0<=F(v,L)-z<=F(s,L)
        assert 0<=F(v,L**2)-w<=F(s,L)
        assert (v*t-s*u+u*(F(v,L)-z+F(v,L**2)-w))%1==0
    assert F(1,L+1)>F(2,N*(N-1))
    m=margin(V,t)
    assert m==F(1,2)-F(L+1,2*L**2)>F(1,N)
    r1,x1=radius(V,A)
    r2,x2=radius(V,B)
    assert max(r1,r2)<=F(s,L)
    print('simplex',s,'N',N,'r',r1,r2,'t',t,'min',m)

def blocked(J,D,k):
    N=J*k+2
    C=[(2*i+1)*D**j for i in range(k) for j in range(J)]
    R=max(C)
    Fmax=2*N*(1+D**(J-1))
    assert R<Fmax and len(set(C))==N-2 and D%2==0 and J>=3
    U=1
    for v in range(1,Fmax+1): U=lcm(U,v)
    L=2*N*R*U**2
    assert all(U%v==0 for v in range(1,Fmax+1))
    assert U%(2*k+1)==0 and L%U**2==0
    t=F(1,2*k+1)+F(1,2*L)
    assert fold(L*t)==F(1,2) and gcd(D,2*k+1)==1
    assert margin(C,t)>=F(1,2*k+1)-F(R,2*L)>F(1,N)
    bound=k+2*N//D+1
    print('grid',J,D,k,'N',N,'F',Fmax,'Lbits',L.bit_length(),'keep<=',bound,'drop>=',N-1-bound)
    for q in (Fmax+1,Fmax+37,3*Fmax+1):
        for a in (1,5,17,q//2):
            if gcd(a,q)>1: continue
            for g in (1,2,D):
                A={v:min(a*(v//g)%q,(-a*(v//g))%q) for v in C if v%g==0}
                assert len(set(A.values()))==len(A) and min(A.values())>=1
                h=gcd(*A.values())
                b={v:x//h for v,x in A.items() if x//h<=2*N}
                assert len(b)<=bound-1
                for v,w in combinations(sorted(b),2):
                    if any(w==D**r*v for r in range(1,J)):
                        assert b[w]*v==b[v]*w and b[v]<=2*N//D

def chain_guard():
    # small test of the backwards lifting identity, not the asymptotic size claim
    k,D,J=7,8,4
    C=[(2*i+1)*D**j for i in range(k) for j in range(J)]
    ratios=[2,3,3,5,11,7,2,13,2,2]
    N=len(C)+len(ratios)+2
    B=2*N*max(C)
    E=[B]
    for p in ratios: E.append(E[-1]*p)
    y=F(1,2)
    for p in ratios[::-1]:
        y=(p//2+y)/p if p%2 else (p//2-1+y)/p if y>=F(1,2) else (p//2+y)/p
        assert F(1,4)<=y<=F(3,4)
    a=B*F(1,2*k+1)-y
    t=(int(a+F(1,2))+y)/B
    assert abs(t-F(1,2*k+1))<=F(1,2*B)
    assert margin(E,t)>=F(1,4) and margin(C,t)>F(1,N)
    print('chain local N',N,'t',t,'min',margin(C+E,t))

def sieve_h(N,k):
    d=N-1
    p=isqrt(3*d*(N*(N-k))**2//(16*k*k))+1
    best=2*p-1
    for b in range(2,2*(N-1).bit_length()+2):
        if b>=best:break
        def passes(P):return (2*P*k)**(2*b-2)>d*b*(N*(N-k))**(2*b-2)
        high=min(N**2,(best-1)//b+1)
        if high<2 or not passes(high):continue
        lo=1
        while lo+1<high:
            mid=(lo+high)//2
            if passes(mid): high=mid
            else: lo=mid
        best=min(best,b*(high-1))
    return best

def limits(N):
    n=N-2
    sq=n**n*prod(sieve_h(N,k) for k in range(1,n+1))**2
    old=isqrt(sq)
    det=factorial(N)*factorial(N-1)//2**(N-1)
    # ln(2d) <= 0.7 ceil(log2(2d)), use rational bound
    log=F(7,10)*(2*(N-1)-1).bit_length()
    prev=F(0)
    C=F(1)
    for k in range(1,n+1):
        now=F(k,N*(N-k))**2
        C*=log/(2*(now-prev))
        prev=now
    rnd=isqrt(C.numerator//C.denominator)
    assert rnd*rnd<=C<(rnd+1)**2
    print('bits',N,old.bit_length(),det.bit_length(),rnd.bit_length(),min(rnd,det).bit_length())
    assert old.bit_length()=={10:53,50:518,100:1218,500:8062}[N]

def six():
    V=(1,14,15,30,60)
    A=(0,1,1,2,4)
    Q=15
    assert all(any(v%a==0 for v in V) for a in range(2,7))
    Z=tuple(v-13*a for v,a in zip(V,A))
    assert Z==(1,1,2,4,8)
    x=F(1,Q)
    assert max(abs(x*v-a) for v,a in zip(V,A))==2*(F(1,5)-F(1,6))
    u=F(1,5)
    y=-13*u+3
    assert margin(Z,u)==u
    t=u+y*x
    rs=[int(75*fold(t*v)) for v in V]
    assert t==F(17,75) and rs==[17,13,30,15,30]
    assert margin(V,t)==F(13,75)>F(1,6)
    print('six',t,rs)

def directed(N):
    B=2*(N-1)
    V=list(range(1,N-1))+[B]
    A=[0]*(N-2)+[1]
    Z=[v-N*a for v,a in zip(V,A)]
    u=F(1,N-1)
    t0=F(1,N)
    y=-u
    assert (-N*u-y).denominator==1
    r,x=radius(V,A)
    assert x==F(1,3*N-4)
    assert fold(B*(u+x*y))==2*x<t0
    h=[(v*u)%1 for v in Z]
    lo=max((t0-b+a*y)/v for b,a,v in zip(h,A,V))
    hi=min((1-t0-b+a*y)/v for b,a,v in zip(h,A,V))
    tau=-F(1,N*B)
    assert lo<=tau<=hi and margin(V,u+tau)==t0
    Dplus=[];Dminus=[]
    for i,v in enumerate(V):
        for j,w in enumerate(V):
            D=w*A[i]-v*A[j]
            U=w*(h[i]-t0)+v*(1-t0-h[j])
            if D>0:Dplus.append(U/D)
            if D<0:Dminus.append(U/(-D))
    assert -y<=min(Dminus)
    print('directed',N,'P+',min(Dplus),'P-',min(Dminus),'t',u+tau)

def tiny():
    # no grid at any denominator <= 2N; strict after folding at N+1
    for N in (6,9,17,32):
        B=2*N*(N-1)
        V=list(range(1,N-1))+[B]
        assert not any(margin(V,F(j,q))>=F(1,N) for q in range(2,2*N+1) for j in range(1,q))
        q=N+1
        W={2*min(v%q,(-v)%q) for v in V}
        assert min(W)>0 and len(W)<N-1 and max(W)<=2*N
        assert margin(W,F(1,2*N-2))>F(1,N)
        t=F(1,N)+F(1,2*B)
        assert margin(V,t)>F(1,N)
        print('small grid',N,'fold rows',len(W),'lift',t)


def half_guard(a):
    N=4**a
    E={v for i in range(a) for v in range(N//(2*4**i)+2,N//(4**i)+1,2)}
    H=set(range(3*N//2+1,2*N,2))
    O={v for v in range(3,N,2) if not (N<2*v and 3*v<=2*N)}
    V=E|O|H
    assert len(V)==N-1 and len(E)==(N-1)//3 and len(O|H)==2*(N-1)//3
    assert all(any(v in V and (v//s)*(N-s)<2*N for v in (s,2*s,3*s)) for s in range(2,N))
    def T(x):
        return 0 if x==0 else x-T(x//2)
    assert all(sum(1 for v in range(d,2*N+1,d) if v in V)>=T(N//d) for d in range(1,N+1))
    total=dups=0
    for s in range(2,N//2,2):
        if 50*s<=23*N: continue
        assert s not in V
        top={v%s:v for v in H if v>2*N-s and gcd(v,s)==1}
        for j in range(1,s):
            if gcd(j,s)!=1: continue
            v=top[pow(j,-1,s)]
            assert 2*(N-s)<v and 3*v<5*(N+s)
            total+=1
            if v-s in H:dups+=1
    M=margin(V,F(1,N+2))
    assert M==F(2,N+2)>F(1,N)
    print('HALF',N,'all-even-window units',total,'collisions',dups,'witness min',M)

if __name__=='__main__':
    six()
    for n in (5,8,25): directed(n)
    tiny()
    for a in (4,5,6):half_guard(a)
    for s in (2,3,8): simplex(s)
    blocked(3,16,12)
    chain_guard()
    for n in (10,50,100,500):limits(n)
    assert 4**16 < (2**15)*(3**12)
    print('SCALE OK')
