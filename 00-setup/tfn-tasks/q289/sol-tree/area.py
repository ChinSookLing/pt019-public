from fractions import Fraction as Q
from math import gcd
def ranges(h,n):
    d=Q(1,n)
    windows=[]
    for i in range(1,h+1):
        for k in range(i+1):
            if gcd(k,i)==1:
                windows.append((max(0,(k-d)/i),min(1,(k+d)/i)))
    windows.sort()
    assert all(r<=a for (_,r),(a,_) in zip(windows,windows[1:]))
    return [(r,a) for (_,r),(a,_) in zip(windows,windows[1:]) if r<a]
def calc(m):
    n=2*m
    d=Q(1,n)
    L=ranges(m,n)
    H=ranges(m-2,n)
    def g(s):
        return sum(max(0,min(b,1-d-s+k)-max(a,d-s+k)) for a,b in L for k in (0,1))
    knots={((x-y)%1) for (a,b) in L for y in (a,b) for x in (d,1-d)}
    I=C=Q(0)
    for a,b in H:
        cuts=[a]+sorted(s for s in knots if a<s<b)+[b]
        I+=sum((z-y)*(g(y)+g(z))/2 for y,z in zip(cuts,cuts[1:]))
        C+=(Q(1,2)-a)*g(a)+(b-Q(1,2))*g(b)
    return I,C

def exact_integer(n,T):
    """Obtain integer runs by directly merging all forbidden cells.
    End indices excluded. No primitive-center trick here."""
    def runs(bound):
        bad=[]
        for w in range(1,bound+1):
            assert T%(n*w)==0
            a=T//(n*w)
            bad.extend((max(0,(n*k-1)*a),min(T,(n*k+1)*a)) for k in range(w+1))
        last=0
        good=[]
        for x,y in sorted(bad):
            if last<x: good.append((last,x))
            last=max(last,y)
        assert last==T
        return good
    A,B=runs(n//2),runs(n//2-2)
    # k in [a,b), r in [c,d). Count k+r <= upper, and sum r there.
    def triangle(a,b,c,d,upper):
        num=mom=0
        for i,si in ((a,1),(b,-1)):
            for j,sj in ((c,1),(d,-1)):
                u=upper-i-j
                if u>=0:
                    v=si*sj*(u+1)*(u+2)//2
                    num+=v
                    mom+=j*v+(u*v)//3
        return num,mom
    def band(shift):
        total=moment=0
        for a,b in A:
            for c,d in B:
                for lap in (0,T):
                    lo=lap+T//n-shift
                    hi=lap+T-T//n-1-shift
                    x,y=triangle(a,b,c,d,hi)
                    z,w=triangle(a,b,c,d,lo-1)
                    total+=x-z
                    moment+=y-w
        return total,moment
    c0,r0=band(0)
    c1,r1=band(1)
    return Q(T*c0-r0+c1+r1,T*T*(T+1))

def verify_area(T):
    I,C=calc(10)
    assert (I,C)==(Q(7404653,45360000),Q(34247,201600))
    p=(T*I+C)/(T+1)
    assert p==exact_integer(20,T)==Q(3516671417096657373767,21542699634878822601600)
    assert p>Q(65879,490000)
    print("area constants",I,C)
    print("two exact area calculations",p)
