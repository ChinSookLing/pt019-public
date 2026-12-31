from gate27 import *
def intervals(V):
    from math import lcm
    n=len(V)+1
    D=n*lcm(*V)
    current=[(0,D)]
    for v in sorted(set(map(abs,V))):
        prev=current;current=[]
        P=D//v;g=P//n
        for l,r in prev:
            for j in range(l//P,r//P+1):
                lo=max(l,P*j+g);hi=min(r,P*(j+1)-g)
                if lo<=hi:current.append((lo,hi))
    return [(F(l,D),F(r,D)) for l,r in current]
def cross(n,x,w):
    V=speeds(n,x,w)
    t,kind=replace(n,x,w)
    spans=intervals(V)
    pts={l for l,r in spans if l==r}
    if kind=='positive':
        assert any(l<t<r for l,r in spans),(n,x,w,t,spans)
    else:
        assert len(pts)==len(spans) and t in pts,(n,x,w,t,spans)
        if kind=='units':
            assert pts=={F(i,n) for i in range(1,n) if gcd(n,i)==1},(n,x,w,pts)
        if kind=='extra':assert pts=={F(i,6) for i in (1,2,4,5)}
        if kind=='N2':assert len(pts)==w
    return kind
if __name__=='__main__':
    hist=Counter()
    for n in range(2,26):
        for x in range(1,n):
            for w in range(n,4*n+1):hist[cross(n,x,w)]+=1
    print('cross',sum(hist.values()),hist)
    for n,x,w in [(3,1,4),(5,2,7),(6,2,9),(8,6,12),(9,7,14),(14,12,24),(8,6,24),(8,2,16),(10,2,13)]:
        print(n,x,w,replace(n,x,w),intervals(speeds(n,x,w)))
    for n in range(3,81):
        for x in range(1,n):
            for w in (2**1024+x,n*2**1024,x*2**1024):
                assert replace(n,x,w)[1]=='positive'
    print('large 9477 PASS')
