"""Only the named examples, with integers or fractions. No family search."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement
from math import gcd

def dist(x):
    return min(x%1,(-x)%1)
def score(C,x):
    return min(dist(v*x) for v in C)
def reach(C,x):
    N=len(C)+2
    l=min((N*(v*x%1)-1)/v for v in C)
    r=min((N*(-v*x%1)-1)/v for v in C)
    assert l>=0 and r>=0 and l+r>0
    expected={F(77,144):(F(1,72),F(7,144)),F(59,72):(F(1,36),F(7,72)),
              F(2,5):(F(8,98415),F(47,98415)), F(1,12):(F(1,15),F(1,9))}
    assert (l,r)==expected[x]
    # Direct read-back for two specified B values per case.
    for B in (max(C),x.denominator*max(C)):
        t=x
        if N*dist(B*x)<1:
            k=round(B*x)
            sign=-1 if B*l>=1+N*(B*x-k) else 1
            t=F(N*k+sign,N*B)%1
        assert 0<t<1 and N*score(C+(B,),t)>=1
    return 2/(l+r)
def caseA(C,p,q,u,desired,R,H,n,distinct):
    m=len(C)+1
    assert m>=(1+p)*q and len(set(C))==m-1
    D={v//q for v in C if v%q==0}
    plus=D|{p*v for v in D}
    assert n==len(plus)<=m-2 and score(plus,u)>=F(1,n+1)
    assert R==sum(gcd(v,q) for v in C if v%q)
    grid=[((p**r*u+j)/q)%1 for r in (0,1) for j in range(q) if r==0 or j%p]
    good=[x for x in grid if score(C,x)>F(1,m)]
    assert len(grid)==H and good==desired
    both=set(good)|{1-x for x in good}
    assert len(both)==distinct
    assert min(dist(x-y) for x,y in combinations(both,2))>F(m-2,m*max(C))
    print('A',p,q,str(u),'n,H,R=',n,H,R,'positive labels=',*[str(x) for x in good],
          'signed distinct=',len(both))
    return plus
C4=(1,3,4,5,7,8,12,16,24,32,48)
U=caseA(C4,2,4,F(5,36),[F(77,144),F(118,144)],4,6,9,4)
assert {1,2,3,4}<=U and F(1,10)>F(4*10,12*48)
C3=(2,4)+tuple(3**i for i in range(1,10))
caseA(C3,3,3,F(1,2),[F(1,6),F(5,6),F(5,6),F(1,6)],2,5,10,2)
caseA(C3,3,3,F(1,5),[F(1,15),F(6,15),F(13,15)],2,5,10,6)
C8=(2,5,6,9,15,16)
C8a=(4,5,6,9,15,16)
for C,x,limit in [(C4,F(77,144),32),(C4,F(59,72),16),(C3,F(2,5),F(39366,11)),
                  (C8,F(1,12),F(45,4)),(C8a,F(1,12),F(45,4))]:
    assert score(C,x)>F(1,len(C)+1)
    T=reach(C,x)
    print('width: W=',max(C),'x=',x,'min=',score(C,x),'T=',T)
    assert T==limit and T<=max(C)

def bounds(C):
    m=len(C)+1
    def T(v,w,strict):
        g=gcd(v,w)
        c=g*((v+w+m*g-1+strict)//(m*g))
        return F(2*v*w-v-w,(m+1)*c-v-w)
    return tuple(max(T(v,w,x) for v,w in combinations_with_replacement(C,2)) for x in (True,False))

def testband(C,B,k):
    m=7
    theta=F(1,m+1)
    beta=F(1,m)
    l=max((B*beta-v*k%B)/v for v in C)
    r=min((B*(1-beta)-v*k%B)/v for v in C)
    if l>r or l>=theta or r<=-theta: return None
    mid=(max(l,-theta)+min(r,theta))/2
    assert -theta<mid<theta and score(C,(k+mid)/B)>=beta
    return mid
def lattice(B,k0,h,f,m,l,r,lc,rc):
    """Number of i in [0,h) accepted by one extra row at some y in J."""
    d=gcd(f,h)
    P=h//d
    step=B//P
    base=f*k0%step
    left=(F(B,m)-f*r-base)/step
    right=(B-F(B,m)-f*l-base)/step
    low=-(-left//1) if rc else left//1+1
    high=right//1 if lc else -(-right//1)-1
    return d*max(0,min(P-1,high)-max(0,low)+1)
for B,ks in [(19,(10,)),(21,(4,11,18))]:
    h=gcd(3,B)
    theta=F(1,8)
    lower=B*(3-theta)/15-theta
    upper=B*(1+theta)/6+theta
    assert (-( -upper*3/h//1) - (lower*3/h//1) -1)==1
    for k in ks:
        x={4:F(4,21),10:F(11,21),11:F(11,21),18:F(6,7)}[k]
        assert score((6,15),x)==F(1,7) and dist(B*x)<theta
        assert dist(6*(k-theta)/B)<theta and dist(15*(k+theta)/B)<theta
        assert testband((6,15),B,k)==B*x-k
    for C in (C8,C8a):
        valid=[k for k in ks if testband(C,B,k)!=None]
        assert valid==([18] if B==21 else [])
        print('B',B,'third rows',C[:2],'feasible k for (6,15,3)',valid)
    y=testband((6,15),B,ks[0])
    for f in (2,4,5,9,16):
        count=lattice(B,ks[0],h,f,7,y,y,True,True)
        assert count==sum(testband((6,15,f),B,k)!=None for k in ks)
assert [4*k%21 for k in (4,11,18)]==[16,2,9]
assert [5*k%21 for k in (4,11,18)]==[20,13,6]
assert testband(C8,21,18)==0
assert score(C8+(21,),F(1,12))==F(1,6)

C9=(1,8,10,11,12,13,14,16)
m=9
B=63
assert all(any(v%d==0 for v in C9) for d in range(2,m))
assert all(v%m for v in C9) and gcd(*C9)==1
units=[j for j in range(1,m) if gcd(j,m)==1]
M=[max(v for v in C9 if v%m==j) for j in units]
assert min(M)==8 and B==m*(min(M)-1)
assert all(score(C9,F(j,m)+F(s,10*B))<F(1,10) for j in units for s in (-1,1))
assert bounds(C9)==(F(287,5),F(337,3))
assert score(C9,F(37,108))==F(1,9)
assert [v for v in C9 if v%3==0]==[12]
for j in (1,2):
    assert score(C9,F(j,3)+F(1,9*12)+F(1,2*3*9*12*16))>F(1,9)
assert [v for v in C9 if v%3 and v>2*12]==[]
assert score(C9,F(25,72))==F(5,36)
assert score(C9+(B,),F(25,72))==F(1,8)
print('C m=9: all 12 unit endpoints fail, B*+,B*=',*bounds(C9),
      'mu=',min(M),'25/72 min child, mother=',score(C9,F(25,72)),score(C9+(B,),F(25,72)))
print('TEST OK')
