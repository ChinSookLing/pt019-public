"""Fixed arithmetic checks from the A00 note. No search. Python 3.9+."""
from fractions import Fraction as F
from math import gcd, lcm, ceil, floor
if not __debug__:
    raise RuntimeError('Run Python without -O')
def dist(t):
    return min(t % 1, (-t) % 1)
def margin(c,t):
    return min(dist(v*t) for v in c)
def den8():
    c=(1,2,3,28,84,105)
    B=114
    assert B>2*7*3
    for v,w,c0 in [(28,84,28),(28,105,21),(84,105,42)]:
        g=gcd(v,w)
        assert c0==g*ceil(F(v+w,7*g))
        T=F(2*v*w-v-w,8*c0-v-w)
        if (v,w)==(28,84):
            assert T==41<B
            print('28,84 T=',T)
            continue
        assert T>=B>F(2*v*w-v-w,8*(c0+g)-v-w)
        a,b=(3,12) if v==28 else (2,3)
        assert v*b-w*a==c0
        l=B*(b-F(1,8))/w-F(1,8)
        u=B*(a+F(1,8))/v+F(1,8)
        h=gcd(B,g)
        assert g==7*h
        print(v,w,'7z in',7*l,7*u)
        if v==28:
            assert (7*l,7*u)==(F(715,8),F(1439,16))
            assert ceil(7*u)-floor(7*l)-1==0
            continue
        assert (7*l,7*u)==(F(839,40),F(337,16))
        assert ceil(7*u)-1==floor(7*l)+1==21
        assert h==3 and 7*42<105*3+84 and 84//3==28
        for i,k in enumerate((3,41,79)):
            s=7*i
            assert k-F(B*s,g)==3
            assert a+(v//g)*s==(2,30,58)[i]
            assert (a+(v//g)*s)%3==0 if i==1 else (a+(v//g)*s)%3!=0
            assert dist(F(3*k,B))+F(3,8*B)==F(25,304)<F(1,7)
    assert margin(c,F(3,19))==F(3,19)>F(1,7) and B*F(3,19)==18
    for num in (143,145):
        t=F(num,912)
        vals=tuple(912*dist(v*t) for v in (*c,B))
        assert min(vals)==114
        print('N=8',t,'folded mod 912',*(int(x) for x in vals))
def dense(N):
    r=(N-3)//2
    h=lcm(*range(1,2*N+1))
    assert h>=N**3 and h%(N-4)==0
    P=8*r+3
    v,w,B=4*r*h,4*(r+1)*h,P*h
    c=(*range(1,N-4),h,v,w)
    assert len(set(c))==N-2 and max(c)<B and B>2*(N-1)*h
    assert v+w-B==h
    th=F(1,N)
    beta=F(1,N-1)
    d=2*r+1
    z=-F(2,4*h*d)
    assert dist(v*z)==dist(w*z)==F(1,d)>beta
    assert B*z+2==dist(h*z)==F(1,2*d)<th
    L,R=dist(v*(-2-th)/B),dist(w*(-2+th)/B)
    assert L==F(3*N-4*r,N*P)<th and R==F(5*N-4*(r+1),N*P)<th
    j=r if r%2 else r+1
    y=F(j,P)
    assert F(1,9)<y<F(1,7)
    x=F(1,N-4)+y/h
    assert margin(c,x)>beta and dist(B*x)==0
    assert (dist(h*x),dist(v*x),dist(w*x))==(y,(1-3*y)/2,(1-5*y)/2)
    ends=tuple(margin(c+(B,),x+s*th/B) for s in (-1,1))
    assert max(ends)==th
    print('N=',N,'r=',r,'h=',h,'P=',P,'pair test',L,R,'x=',x,'child min',margin(c,x),'ends',*ends)
def layers():
    D=tuple(4*2**i for i in range(9))
    c=D+(1,3)
    De={v*2**i//4 for v in D for i in (0,1)}
    u=F(1,3)
    assert len(De)==10 and margin(De,u)==F(1,3)
    ts=tuple((2**i*u+j)/4 for i,js in [(0,(0,1,2,3)),(1,(1,3))] for j in js)
    assert tuple(12*t for t in ts)==(1,4,7,10,5,11)
    assert tuple(t for t in ts if margin(c,t)<F(1,12))==(u,)
    assert max(c)>(1-F(2,12))*11*min(D)
    print('A: m=12 folded safety', *(margin(c,t) for t in ts))
den8()
dense(17)
dense(18)
layers()
print('TEST')
