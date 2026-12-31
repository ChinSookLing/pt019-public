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

def bound(n,p):
    return isqrt((n-2)**(n-2)*p*p)

def check_bounds(n):
    hs=[tier(n,k)[0] for k in range(1,n-1)]
    b=2*(n-1).bit_length()+1
    assert all(a>=z>=2 for a,z in zip(hs,hs[1:]))
    assert all(h*k<b*n*(n-k) for k,h in enumerate(hs,1))
    assert prod(hs)<(n-1)*(b*n)**(n-2)
    bits=[bound(n,p).bit_length() for p in (old(n,1)**(n-2),hs[0]**(n-2),prod(hs))]
    print("N",n,"TREE H1",old(n,1),"sieve H1,Hmid,Hlast",hs[0],hs[n//2-1],hs[-1],"bits TREE,single,graded",*bits)
    return hs

def kernel(P,b):
    # A and T are scaled integer Laurent coefficients of K_b and K_1.
    T={i:P-abs(i) for i in range(1-P,P)}
    A={0:1}
    for _ in range(b):
        nxt={}
        for s,a in A.items():
            for j,t in T.items():
                nxt[s+j]=nxt.get(s+j,0)+a*t
        A=nxt
    assert sum(A.values())==P**(2*b)
    assert (b*(P-1)+1)*A[0]>=P**(2*b)
    assert all(A[i]*P>=A[0]*T[i] and b*A[i]>=P**(2*b-2)*T[i] for i in T)
    if b==2:
        for i in range(-2*P,2*P+1):
            lhs=2*A.get(i,0)-A.get(i+1,0)-A.get(i-1,0)
            assert lhs*P*P<=3*A.get(i,0)
for b0,p0 in [(2,13),(2,117),(3,3),(4,11),(5,7),(7,9)]:
    kernel(p0,b0)
print("Laurent coefficient checks",6)
hs={n:check_bounds(n) for n in (10,50,100,500)}

# 10-runner separation. Write a_0=1, a_8=L, w=(1,L,L+a_1,...,L+a_7).
rs=[28,30,33,34,38,39,30,30]
aa=list(accumulate(rs,lambda a,r:a*r,initial=1))
L=aa[-1]
V=[1,L]+[L+a for a in aa[1:-1]]
assert L%lcm(*range(1,21))==0 and len(set(V))==9
assert min(rs)>hs[10][4]==25 and hs[10][0]==233
def basis(i):
    return [int(i==j) for j in range(9)]
def add(x,y,k):
    return [a+k*b for a,b in zip(x,y)]
def dot(x,y):
    return sum(a*b for a,b in zip(x,y))
D=[basis(0)]+[add(basis(i+1),basis(1),-1) for i in range(1,8)]+[basis(1)]
assert [dot(v,V) for v in D]==aa
A=[add(D[i+1],D[i],-r) for i,r in enumerate(rs)]
assert all(dot(h,V)==0 and max(map(abs,h))<=40 for h in A)
def rank(M):
    rows=[list(map(F,row)) for row in M]
    i=0
    for j in range(len(rows[0])):
        a=next((s for s in range(i,len(rows)) if rows[s][j]),None)
        if a is None:
            continue
        rows[i],rows[a]=rows[a],rows[i]
        for s in range(i+1,len(rows)):
            rows[s]=add(rows[s],rows[i],-rows[s][j]/rows[i][j])
        i+=1
    return i
assert rank(A)==8
x=F(L+1,4*L)
fold=lambda y:min(y%1,(-y)%1)
assert min(fold(v*x) for v in V)==F(1,4)
print("N=10",V,"rank at H1",rank(A),"min radix",min(rs),"x",x,"distance",F(1,4))
# Check all sorted cuts with actual gaps, retaining only first blocks of ratio <=2.
def splits(n):
    if n==0:
        yield []
    for r in range(1,n+1):
        for tail in splits(n-r):
            yield [r]+tail
tried=0
for parts in splits(8):
    mass=F(1)
    Kscaled=F(1,1)/F(8,10) # K_1/s_1
    p=F(1,5)
    i=1
    for r in parts:
        loss=p*r*(mass+(1-p)*Kscaled/V[i])
        if loss>=mass:
            break
        mass-=loss
        Kscaled+=V[i+r-1]*loss/p
        i+=r
    else:
        raise AssertionError(parts)
    tried+=1
assert tried==128
print("TREE (14) no positive bound on all",tried,"partitions")
# TREE (7): no huge carrier t is constructed. Test the finite rank bounds.
n=500
H=hs[n][0]
c=400*n*n
R=2*(100*n*n*c*c)**2
S=c*R
J=(S+1)*lcm(*range(1,n+1))
lam=[0]+[26 if i%5==0 else 49 if i%5 in (1,4) else 36 for i in range(1,n-2)]
bs=[lam[i]*(1+i*J) for i in range(n-2)]
M=1000*n**4*S*S*max(bs)
assert H*(1+sum(bs))<M and H*49*n**4<M
mult=lcm(26,36,49)
assert 6*mult//26==5292<=hs[n][4]
for s in range(1,n-6):
    vals=[mult*f//lam[s+j] for j,f in enumerate([1,-4,6,-4,1])]
    assert max(map(abs,vals))<=5292
    assert all(sum(vals[j]*lam[s+j]*(s+j)**r for j in range(5))==0 for r in range(4))
assert s==n-7==493
print("N=500 TREE (7) H5",hs[n][4],"rank upper",n-7,"independent fourth differences",n-7)

# Pass all rank thresholds, then use the parity of every short relation.
rs2=[16,9,5,7,11,13,17,19]
a2=list(accumulate(rs2,lambda a,r:a*r,initial=1))
L2=a2[-1]
V2=[1,L2]+[L2+2*a for a in a2[1:-1]]
A2=[add(D[1],D[0],-2*rs2[0])]
A2.extend(add(D[i+1],D[i],-rs2[i]) for i in range(1,7))
A2.append(add(add(D[8],D[8],1),D[7],-rs2[7]))
assert L2%lcm(*range(1,21))==0 and rank(A2)==8 and all(dot(h,V2)==0 for h in A2)
height=sorted(max(map(abs,h)) for h in A2)
assert all(x<=y for x,y in zip(height,hs[10][::-1]))
assert all(v%32==16 for v in V2[1:]) and hs[10][7]<16
assert min(fold(v*F(17,32)) for v in V2)==F(15,32)
print("N=10 parity",V2,"heights",height,"x",F(17,32),"distance",F(15,32))
print("TEST OK")
