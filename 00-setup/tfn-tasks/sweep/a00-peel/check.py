"""Targeted arithmetic checks only. Python 3.9+, no network or packages."""
from math import gcd, isqrt, prod, lcm
from fractions import Fraction as F
from itertools import accumulate

if not __debug__:
    raise RuntimeError("assertions required")

def old(n,k):
    return 2*isqrt(3*(n-1)*(n*(n-k))**2//(16*k*k))+1

def tier(n,k):
    # Entries are (height, b, P). b=0 denotes the TREE fourth power.
    hp=old(n,k)
    p=(hp+1)//2
    assert 16*(p-1)**2*k*k <= 3*(n-1)*(n*(n-k))**2 < 16*p*p*k*k
    choices=[(hp,0,p)]
    for b in range(2,2*(n-1).bit_length()+2):
        power=2*(b-1)
        goal=(n-1)*b*(n*(n-k))**power
        # strict integer root bound, with equality rejected
        lo,hi=1,n*n
        if (2*hi*k)**power<=goal:
            continue
        while hi>lo+1:
            mid=(hi+lo)//2
            if (2*mid*k)**power>goal:
                hi=mid
            else:
                lo=mid
        assert (2*(hi-1)*k)**power<=goal<(2*hi*k)**power
        choices.append((b*(hi-1),b,hi))
    return min(choices)

def rank(M):
    M=[list(map(F,r)) for r in M]
    i=0
    for j in range(len(M[0])):
        a=next((s for s in range(i,len(M)) if M[s][j]),None)
        if a is None:
            continue
        M[a],M[i]=M[i],M[a]
        for s in range(i+1,len(M)):
            if not M[s][j]:
                continue
            ratio=M[s][j]/M[i][j]
            M[s]=[x-ratio*y for x,y in zip(M[s],M[i])]
        i+=1
    return i

def dot(r,w):return sum(c*v for c,v in zip(r,w))
def norm(y):return min(y%1,(-y)%1)
def ht(r):return max(map(abs,r))
def error(n,k,P,b):
    return (n-1-k)*b*F(n*(n-k),2*P*k)**(2*b-2)

# Kernel proof checks using actual integer Laurent coefficients, small test sizes.
def kernel(P,b):
    T={i:P-abs(i) for i in range(1-P,P)}
    A={0:1}
    for _ in range(b):
        B={}
        for s,a in A.items():
            for j,t in T.items():
                B[s+j]=B.get(s+j,0)+a*t
        A=B
    assert sum(A.values())==P**(2*b)
    assert all(A[i]*P>=A[0]*T[i] and b*A[i]>=P**(2*b-2)*T[i] for i in T)
for P,b in [(3,6),(10,4),(17,6),(32,5)]:
    kernel(P,b)

n=50
H=[tier(n,k)[0] for k in range(1,49)]
assert H[:5]==[12180,5784,3772,2768,2168] and H[-1]==6
assert H==sorted(H,reverse=True)
print("SIEVE heights",H[:5],"last",H[-1])
def compare(n,k,P,b):
    eps=error(n,k,P,b)
    a=(k+1)*(1-F(10*k*(k+2),3*n*n))
    eta=F(80,n*n)+6*eps
    assert (1-eps)*a>k
    print("N,k,P,b,height",n,k,P,b,b*(P-1),"eps",eps,"pair eta",eta,"mass gap",(1-eps)*a-k)
    return eps,eta
eps,eta=compare(n,2,1492,6)
assert eps<F(1,32) and eta<F(1,2)
cap=8946
assert cap==6*1491
assert 1-F(160,50**2)-12*eps>0

# Monotone height cuts: 43 low recurrences, two high multiple rows,
# two short S relations, final equation v=M*1.
c=[*range(1,45),721215,107088]
assert c[-2]==11*31*45*47 and c[-1]==97*lcm(46,48)
assert [r%49 for r in c[-2:]]==[33,23]
def check(T,v,w):
    C=[1]+[T*j for j in c]
    V=C+[v,w]
    assert len(set(V))==49 and gcd(*V)==1
    assert all(gcd(*(V[:i]+V[i+1:]))==1 for i in range(len(V)))
    def rel(d):
        return [d.get(i,0) for i in range(len(V))]
    rows=[rel({2:1,1:-2})]+[rel({i:1,i-1:-1,1:-1}) for i in range(3,45)]
    for idx,m in enumerate(c[-2:],45):
        a,rem=divmod(m,990)
        b,l=divmod(rem,44)
        co={j:-a for j in range(1,45)}
        co[44]-=b
        if l:co[l]-=1
        co[idx]=1
        rows.append(rel(co))
    if T==26950:
        rows.extend([rel({48:1,47:-2}),rel({1:1,47:-3,0:-1})])
    elif T==19600:
        rows.extend([rel({48:1,47:-1,0:-2}),rel({1:1,47:-1,48:-1})])
    else:
        assert T==68600
        rows.extend([rel({48:1,47:-1,0:-100}),rel({1:1,47:-2,0:-2})])
    if T==68600:
        # v = 343(w-v)-1
        rows.append(rel({47:344,48:-343,0:1}))
    else:
        rows.append(rel({47:1,0:-v}))
    assert all(dot(r,V)==0 for r in rows)
    assert rank(rows)==48
    assert all(a<=b for a,b in zip(sorted(map(ht,rows)),H[::-1]))
    # For each q, certify the qB multiple (or T itself when q=49)
    # by recurrence equations that are available at that particular height.
    for q in range(2,n):
        limit=H[n-q-1]
        if q<=44:
            assert c[q-1]==q and max(map(ht,rows[:q-1]))<=limit
        elif q<=48:
            assert any(r%q==0 for r in c[-2:])
            assert max(map(ht,rows[:45]))<=limit
        else:
            assert T%q==0 and max(map(ht,rows))<=limit
    # All reduced denominators 2..100, including equality.
    assert all(any(u%q==0 for u in C) for q in [*range(2,51),*range(90,101)])
    tested=0
    for q in range(2,101):
        for a in range(1,q):
            if gcd(a,q)==1:
                assert any(n*min(a*u%q,-a*u%q)<q for u in C)
                tested+=1
    x=(T//4+F(1,49))/T
    assert min(norm(x*u) for u in V)==F(1,49)
    print("T",T,"v,w",v,w,"rank",rank(rows),"largest heights",sorted(map(ht,rows))[-6:])
    print("reduced times rejected by C",tested,"strict x",x,"min",F(1,49))
    # Since C={1}+multiples of T, a short representation requires this distance <= cap.
    dist=lambda s:min(s%T,(-s)%T)
    folds=[dist(v),dist(2*v),dist(w),dist(2*w)]
    print("v,2v,w,2w folded mod T",folds)
    if T==26950:
        assert min(folds)>cap and T==3*v+1 and w==2*v
    elif T==19600:
        assert T==v+w and w-v==2 and min(dist(v),dist(w))>cap
        assert 2*v==T-2 and 2*w==T+2
    y=F(21,1000)
    j={26950:675,19600:9801,68600:1578}[T]
    u=(j+y)/T
    assert min(norm(z*u) for z in C)==y>F(1,48)
    if T==68600:
        assert norm(v*u)<F(1,50) and norm(w*u)>=F(1,49) and norm(w*u-F(1,2))>=F(1,50)
        assert all(norm(a*u)>=F(1,49) for a in C+[w])
        hd=8*(50*49-1)
        assert hd==19592<dist(v) and 47*F(8,4**7)<F(1,4)
        assert norm((v+w)*u)<F(1,3)
        print("directed H",hd,"v residue",dist(v))
    else:
        assert all(norm(a*u)<F(1,50) for a in (v,w))
    print("child u",u,"min C",y,"v,w",norm(v*u),norm(w*u))
    if T==19600:
        assert norm((v+w)*u)==y and norm((w-v)*u)==F(1021,9800000)
        print("sum/difference phase distances",y,norm((w-v)*u))
check(26950,8983,17966)
check(19600,9799,9801)
check(68600,34299,34399)

def family(n):
    assert n>=12 and n%4==0
    B=n*n-1
    C=[n*i for i in range(1,n-3)]
    j=1+(n//2)*(n-1)
    l=(n//2-2)*(n-1)-1
    V=C+[j,l,B]
    assert len(set(V))==n-1 and max(V)==B and gcd(*V)==1
    u=F(1,n-1)
    z=F(n//2-1,n)
    def deny(t):return [a for a in V if n*norm(t*a)<1]
    assert deny(u)==[B] and B%n!=0 and gcd(j,n)==gcd(l,n)==1
    assert deny(u-F(1,n*B))==[j] and deny(u+F(1,n*B))==[l]
    for m in [1,2]:
        assert deny(u+m*z)==[j] and deny(u-m*z)==[l]
    assert all(min(norm(a*(u+s*3*z)) for a in V)==F(1,n-1) for s in [1,-1])
    print("endpoint family",n,"left/right",j,l,"B",B,"third", (u+3*z)%1,(u-3*z)%1,"min",F(1,n-1))
for n in (12,20,100,500):
    family(n)
print("TEST OK")
