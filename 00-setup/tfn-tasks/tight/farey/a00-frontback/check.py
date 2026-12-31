"""PT-019 A00. Integer and rational checks only. Python >=3.9."""
from fractions import Fraction as F
from math import gcd, lcm

def phi_omega(n):
    r=n
    d=1
    p=2
    while p*p<=n:
        if not n%p:
            r=r//p*(p-1)
            d*=2
            while not n%p:
                n//=p
        p+=1
    if n>1:
        r=r//n*(n-1)
        d*=2
    return r,d

def constants():
    L=F(7,47)
    assert 2*(L+L**3/3)>F(3,10)
    assert F(1,60)-F(7,60*48)>F(9,640)
    assert F(5,2)*F(17,12)*F(89,80)*F(30,19)<7
    assert 7*48**2*50<1000**2
    for K,f,e in [(1000,F(1,6),F(1,50)),(4000,F(1,5),F(1,960))]:
        assert F(16128,K*K)<e
        u=F(2*K-7,10*K+1)
        assert 2*(u+u**3/3) > (f+e+F(2,K))*2*K/(K-1)
        print("log gate | N >=",K,"f/N <=",f,"rational comparison OK")
    assert 16128*10000<15000**2
    assert F(19,72)>F(1,4)+F(1,10000)+F(170,15000)
    print("three gate | last comparison OK")

def odd_finite():
    # Exhaust the exceptional odd b, including a=b. Round every weight DOWN.
    n=0
    total=0
    worst=(F(1),)
    scale=10**8
    for b in range(3,1849,2):
        phi,d=phi_omega(b)
        if phi>=48*d: continue
        n+=1
        assert phi==sum(gcd(u,b)==1 for u in range(b))
        for a in range((b+1)//2,b+1):
            mass=0
            for u in range(2*a+1,3*a,2):
                if gcd(u,b)==1:
                    mass+=(scale*min(7*u,60*a-20*u))//(60*u)
            total+=1
            assert 640*mass>9*phi*scale,(b,a,phi,mass)
            worst=min(worst,(F(mass,scale*phi),b,a))
    print("B | odd b exceptions",n,"(b,a) pairs",total,"least rounded ratio",*worst)
    assert (n,total)==(121,13129)

def local():
    count=0
    # Verify half-orbit interval claim for all cyclic starts on small moduli.
    # b=2 only the actual interval ending at 2n, which contains no odd integer.
    assert all(gcd(2*n,2)==2 for n in range(3,501))
    for b in range(3,501):
        phi=phi_omega(b)[0]
        pref=[0]
        for i in range(2*b): pref.append(pref[-1]+int(gcd(i,b)==1))
        L=(b+2)//3
        assert 2*max(pref[i+L]-pref[i] for i in range(b))<=phi
        count+=b
    print("rear half-orbit | cyclic starts checked",count)
    # Test the r>=1 cost by counting each integer band and its lifts exactly.
    cases=0
    for n in range(3,27):
        for b in range((n+1)//2,n):
            for H in (F(3*(n-b),6*n-b),F(9,20)):
                for y in range(n,5*n+1):
                    g=gcd(y,b)
                    cap=H.numerator*y
                    den=H.denominator
                    raw=sum(g*max(0,min(cap,(n*r+b)*den)-(n*r-b)*den)
                            for r in range(g,(cap+b*den)//(n*den)+1,g))
                    assert raw*n<=2*b*cap
                    cases+=1
    print("positive turn | exact one-row charges",cases)

def cases():
    # Verify the shared cost rule on a finite rectangle, independently of windows.
    times=0
    for n in range(3,161):
        assigned={}
        for b in range((n+1)//2,n):
            for m in range(2,2*n+1):
                if n<=m*(n-b)<2*n:
                    y=m*b
                    assert y not in assigned
                    assigned[y]=b
                    if y<=2*n:
                        assert (y==n and m==2) or (m==3 and 2*b>=n)
                    times+=1
    print("weak multiples | unique charges",times)


def three_groups():
    # In units of 1/40 in w. At both endpoints, verify that the closest
    # outside integers of this residue cannot meet the open test interval.
    total=0
    for n in [*range(100,301),2001,3001,15000,30001]:
        seen=set()
        count=0
        for x in range(n-3,n):
            if not x%3: continue
            for size,lo,hi in [(2,40*n+240,59*n),(3,60*n,79*n)]:
                ys=[y for y in range((lo+39)//40,hi//40+1) if (x-y)%3==0]
                for i in range(0,len(ys)-size+1,size):
                    seq=ys[i:i+size]
                    c=20*(seq[0]+seq[-1])
                    left,right=c-3,c+3
                    assert lo<=left<right<=hi
                    assert 40*n*x < left*(n-3) and right<80*n
                    assert (left-40*(seq[0]-3))*n>=3*left
                    assert (40*(seq[-1]+3)-right)*n>=3*right
                    assert all(v>n and v%3!=0 and v not in seen for v in seq)
                    seen.update(seq)
                    assert 40*n*(right-left)*80*n>=3*left*right
                    count+=1
        assert 72*(count+10)>=19*n
        total+=count
    print("three gate | disjoint groups",total)


def family(n,div):
    assert n%4==1 and n>=2001
    l=n//4
    q=n//1000
    W=lcm(*range(1,2*n+1))
    f=n//div
    front={1,3}|set(range(6,2*f+1,2))
    back=set(range(2*l+1,4*l+q+3-f))
    assert div in (4,6) and len(front)==f and max(back)<n-1
    D=front|back
    odds=set(range(n,2*n,2))
    T={W*k for k in range(1,q)}|{n*W}
    C=(set(range(1,n))-D)|odds|{2*n}
    V=C|T
    assert len(V)==n-1 and gcd(*V)==1 and len(T)==q and 4*len(front)<=n
    assert all(W%a==0 for a in range(1,2*n+1))
    assert all(y%n==0 for y in T)
    assert min(T)==W and max(V)>(n-1)*min(V)
    # Each missing b has Y_b dividing W. Consequently nW kills every endpoint.
    for b in D:
        Y=next((a for a in range(b,2*n+1,b) if a in C),W)
        assert Y%b==0 and W%Y==0 and (Y//b)*(n-b)>=n
    labels=0
    for b in front:
        a=n-b
        for x in range(a,n):
            if gcd(x,b)>1: continue
            j=(-pow(x,-1,b))%b
            nums=[y for y in range(x+b,2*n,b) if y in odds]
            assert nums and all((y*j+1)%b==0 for y in nums)
            assert a*x<nums[0]*a<(n+b)*x
            assert 2*a<nums[-1]<2*(n+b)
            assert all((n+b)*y>a*z for y,z in zip(nums,nums[1:]))
            labels+=1
    # The claimed witness is in a back window b not equal to the largest missing b.
    b=2*l+2
    assert b in back and b!=max(back)
    assert all(y%b for y in C) and phi_omega(b)[0]>24*q
    t=F(1,b)+F(n+2,n*n*W)
    z=n*(b*t-1)
    assert F(b,W)<z<F(n-b,b-1)
    A,Q=t.numerator,t.denominator
    assert all(n*min(y*A%Q,(-y*A)%Q)>Q for y in V)
    print("family | N, f, back holes, q, front windows, witness b, denominator bits",n,len(front),len(back),q,labels,b,Q.bit_length())

def guard():
    # Show the need to distinguish grid failure from (A) failure.
    for V in [(1,5,7,8,11,13,30),(5,7,8,11,13,15,18,20)]:
        n=len(V)+1
        assert max(V)>2*n and gcd(*V)==1
        band=max(V)<=(n-1)*min(V)
        assert band==(n==9)
        def good(t):
            return all(n*abs(t*v-round(t*v))>=1 for v in V)
        assert all(not good(F(i,q)) for q in range(2,2*n+1) for i in range(1,q))
        assert all(any(v%b==0 for v in V) for b in range(1,n+1))
        passed=[]
        windows=0
        for b in range(1,n):
            if b in V: continue
            m=min(y//b for y in V if y%b==0)
            assert m*(n-b)>=n
            for x in range(n-b,n):
                if gcd(x,b)>1: continue
                j=(-pow(x,-1,b))%b
                E=F(n*m*j+1,n*m*b)
                if good(E): passed.append(E)
                t=(j+max(F(1,m),F(int(2*b<n),2))/n)/b
                end=(j+F(n-b,n*x))/b
                assert t<=end
                while t<=end:
                    bad=[v for v in V if n*abs(t*v-round(t*v))<1]
                    assert bad
                    t=max(F(n*round(t*v)+1,n*v) for v in bad)
                windows+=1
        assert passed
        print("guard | N, Band, blocked windows, (A) witnesses",n,band,windows,', '.join(map(str,sorted(passed))))

if __name__=='__main__':
    if not __debug__:raise RuntimeError("assertions required")
    constants()
    three_groups()
    odd_finite()
    local()
    cases()
    for n in (2001,3001):
        for div in (4,6): family(n,div)
    guard()
    print("A00 TEST OK")
