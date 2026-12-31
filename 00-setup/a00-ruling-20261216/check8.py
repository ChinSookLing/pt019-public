"""A00 eight rulings, 2026-12-16. Local numerical checks only. No original program imports."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import gcd, floor, ceil
from collections import defaultdict

def norm(t):
    return min(t % 1, (-t) % 1)

def ok(n, U, t):
    return all(n*norm(v*t) >= 1 for v in U)

def paired(V, wpos, s, t):
    n = len(V)+1
    return ok(n,V,t) and all((n-1)*norm(u*s)>=1 and norm(u*(t-s))<=norm(u*s)-F(1,n)
                             for i,u in enumerate(V) if i != wpos)

def q258():
    q=23
    l,b=min((j,b) for j in range(1,12) for b in range(j+1)
            if pow(2,j,q) in (pow(3,b,q),(-pow(3,b,q))%q))
    assert (l,b)==(5,2)
    V=(1,21,20,19,18,6,16,15,14,13,12)
    assert sum(v%2 for v in V)==l
    assert not any(ok(12,V,F(a,46)) for a in range(1,46)) and ok(12,V,F(1,11))
    print("1 Q258  ell(23)=5, b=2; 45/45 rejected, 1/11 accepted")

def q259():
    count=bad=0
    for N in range(3,11):
        n=N-1
        for x in range(1,21):
            for w in range(1,21):
                g=gcd(w,x)
                Q=g*ceil(F(w,n*g))
                A=N*Q>=w+x
                # The witnesses for failure of (A) are among the OLD upper endpoints.
                failed=False
                for f in range(x):
                    for a in [F(1,n),1-F(1,n)]:
                        s=(f+a)/x
                        if N*norm(w*s)>=1:
                            continue
                        h=floor(w*s+F(1,2))
                        t=F(N*h+(1 if w*s>=h else -1),N*w)
                        assert 0<t<1 and N*norm(w*t)==1
                        if not 1<=N*(x*t-f)<=N-1:
                            failed=True
                assert failed==(not A)
                count+=1
                bad+=failed
    print("2 Q259  (N,x,w) tested:",count,"pairs failing (A) with same-turn failure:",bad)

def best(a,b):
    # U=(a,b), scale 12ab. Admit I3 nonempty, then compare I4 width and left end.
    return max((min((12*i+9)*b,(12*j+9)*a)-max((12*i+3)*b,(12*j+3)*a),
                -max((12*i+3)*b,(12*j+3)*a))
               for i in range(a) for j in range(b)
               if max((12*i+4)*b,(12*j+4)*a)<=min((12*i+8)*b,(12*j+8)*a))

def q260():
    count=bad=0
    for a,b,c in combinations(range(1,41),3):
        width,minusleft=best(a,b)
        d=12*a*b
        lo,hi=F(-minusleft,d),F(width-minusleft,d)
        h=floor(c*lo+F(1,2))
        blocked=(4*norm(c*lo)<1 and c*hi<h+F(1,4))
        assert blocked==(b==2*a and 3*a<c and 3*c<10*a)
        if blocked:
            _,minusleft=best(b,c)
            t=F(-minusleft,12*b*c)
            j=max(0,ceil(F(10*a-3*c-4*(c-3*a),8*(c-3*a))))
            assert t==F(4*(3*j+2)+1,4*c) and ok(4,(a,b,c),t)
            bad+=1
        count+=1
    N=13
    L=F(1,270)
    def E(y):
        B=max(F(1,12), F(1,13)+F(y,13*270))
        m=floor(y*L)
        return (2*m*B+min(y*L-m,2*B))/y
    assert E(90)+E(180)==L and ok(N,(*range(1,10),90,180,270),F(229,2340))
    print("3 Q260  triples:",count,"successful switches:",bad,"E:",E(90),E(180),"sum:",L)

def q261():
    n=0
    for p in range(1,41):
        def t(h):
            return max(0,p-abs(h))
        def c(h):
            return sum(t(i)*t(h-i) for i in range(-p,p+1))
        for h in range(-2*p,2*p+1):
            r=abs(h)
            C=c(h)
            assert 2*C-c(h-1)-c(h+1)==2*t(h)-t(h-p)-t(h+p)
            assert p*p*(2*t(h)-t(h-p)-t(h+p))<=3*C
            if r<=p:
                assert 6*C==4*p**3+2*p-6*p*r*r+3*(r**3-r)
            n+=1
    assert paired((1,5,11,12),0,F(1,8),F(7,24))
    print("4 Q261  Fourier coefficient checks:",n,"(G) example: 7/24")

def q262():
    for N in range(4,101):
        q=N-1
        s,t=F(q-1,q*q),F(1,N)
        V=tuple(range(1,N))
        assert paired(V,0,s,t) and t-s==F(1,N*q*q)
        assert 2*F(1,N*q)<F(1,N)
    print("5 Q262  consecutive speed examples, 4<=N<=100: 97; deletion of 1 verified")

def q264():
    total=single=two=0
    for N in [5,7,11]:
        # Finite tests include duplicates and two large speeds, all nonzero mod N.
        q=N-1
        domain=[1,2,3,4,6,8,10**30*N+1,10**30*N+N-1]
        for V in combinations_with_replacement(domain,q):
            assert all(v%N for v in V)
            groups={r:[] for r in range(1,q//2+1)}
            for i,v in enumerate(V):
                groups[min(v%N,(-v)%N)].append(i)
            key=min(groups, key=lambda k:len(groups[k]))
            if len(groups[key])<2:
                w=groups[key][0] if groups[key] else 0
                t=F(pow(key,-1,N),N)
                s=t
                single+=1
            else:
                i=max(range(q),key=lambda j:V[j])
                u=V[i]
                w=next(j for j in groups[min(u%N,(-u)%N)] if i!=j)
                t=F(pow(u,-1,N),N)
                s=t+F(1,N*q*u)
                two+=1
            assert paired(V,w,s,t)
            total+=1
    assert single and two
    print("6 Q264  prime N tests:",total,"same time:",single,"small shift:",two)

def poly_mul(A,B):
    out=[0]*(len(A)+len(B)-1)
    for i,x in enumerate(A):
        if x:
            for j,y in enumerate(B):
                if y:
                    out[i+j]+=x*y
    return out

def autocorr(P,h):
    return sum(a*b for a,b in zip(P,P[h:]))

def sign(a,b):
    # Exact sign of a+b*sqrt(2).
    if not a or not b or a*b>=0:
        return (a+b>0)-(a+b<0)
    return (1 if a>0 else -1)*(1 if a*a>2*b*b else -1)

def q272():
    U=(1,2,3,4,5,7,12,17)
    L,B=9,10
    # D3(X) = L^3(1-X)^3 + 3BL X(1-X)
    d=[L**3,3*B*L-3*L**3,3*L**3-3*B*L,-L**3]
    def product(omit):
        A=[1]
        for u in U:
            if u!=omit:
                z=[0]*(3*u+1)
                z[::u]=d
                A=poly_mul(A,z)
        return A
    P=product(None)
    Q=[product(u) for u in U]
    H=[autocorr(P,k)-4*B**3*sum(autocorr(R,k) for R in Q) for k in range(len(P))]
    assert len(H)==154 and H[-1]
    # For x*=1/8, combine +/-k via 2 cos(pi*k/4).
    cos2=[(2,0),(0,1),(0,0),(0,-1),(-2,0),(0,-1),(0,0),(0,1)]
    def form(weight):
        a,b=H[0]*weight(0),0
        for k in range(1,len(H)):
            c,e=cos2[k%8]
            a+=weight(k)*H[k]*c
            b+=weight(k)*H[k]*e
        return a,b
    def test(m):
        return form(lambda k:max(0,m-k))
    print("7 Q272/Q276  deg H =",len(H)-1,"at x*=1/8, pairs are a+b*sqrt(2)")
    point=form(lambda k:1)
    assert sign(*point)>0
    print("  H(1/8) =",point)
    for m,want in [(154,-1),(8557,-1),(8558,1)]:
        pair=test(m)
        assert sign(*pair)==want
        print("  m =",m,"form =",pair,"sign =",want)
    assert test(8558)==tuple(a+b for a,b in zip(test(8557),point))
    for V,target in [((2,3,5),F(2,7)),((1,3,4,7),F(1,5)),((1,3,4,5,9),F(1,6))]:
        # A maximum occurs at a peak or at the meeting of two affine pieces.
        denoms={2*x for x in V}|{x+y for x,y in combinations(V,2)}|{y-x for x,y in combinations(V,2)}
        delta,when=max((min(norm(u*F(k,d)) for u in V),F(k,d)) for d in denoms for k in range(d))
        assert delta==target
        print("  V =",V,"delta =",delta,"at",when)

def q280():
    V=(6,30,34,35)
    assert [v for v in V if all(y%(5*v) for y in V)]==[30,34,35]
    assert ok(4,V[:-1],F(3,8)) and not ok(5,V,F(3,8)) and ok(5,V,F(1,4))
    def folds(a):
        return tuple(min(a*v%175,-a*v%175) for v in V)
    print("8 Q280  t-=64/175, t+=66/175, folds:",folds(64),folds(66))
    assert folds(64)[:2]==(34,5) and folds(66)[2]==31
    assert folds(64)[3]==folds(66)[3]==35
    print("  full group: 1/4 accepted")

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Assertions must be enabled.')
    for f in [q258,q259,q260,q261,q262,q264,q272,q280]:
        f()
    print('TEST    TF-N OPEN')
