"""All arithmetic exact. Only Python standard library. Run without -O."""
from math import gcd,lcm
from fractions import Fraction as F
from itertools import product
assert __debug__

def dist(y):
    return min(y%1,-y%1)

def margin(C,x):
    return min(dist(w*x) for w in C)

def safe(C,n):
    S=[(F(0), F(1))]
    for w in C:
        A=[(F(n*j+1,n*w), F(n*(j+1)-1,n*w)) for j in range(w)]
        S=[(max(a,x),min(b,y)) for a,b in S for x,y in A if max(a,x)<=min(b,y)]
    return S

def thresholds(C,n):
    def T(v,w,strict):
        g=gcd(v,w)
        u=(n-1)*g
        c=g*((v+w+u-int(not strict))//u)
        return F(2*v*w-v-w,n*c-v-w)
    return [max(T(v,w,s) for v,w in product(C,repeat=2)) for s in (False,True)]

for j in [30,31]:
    C=[10,20,j,40,50,60,70]
    V=C+[81]
    S=safe(C,8)
    T,P=thresholds(C,9)
    assert P>=81 and 40%8==0
    assert (len(S),sum(a<b for a,b in S))==({30:(40,0),31:(46,32)}[j])
    assert margin(V,F(41,80))==({30:F(1,8),31:F(9,80)}[j])
    x=F(4,11)
    print(j,'components',len(S),'segments',sum(a<b for a,b in S),'B*',T,'B*+',P,'4/11 retained',margin(C,x),'full',margin(V,x))
    if j==31:
        assert (F(9,248),F(3,80)) in S
        assert F(9,248)<F(1,27)<F(3,80)
        assert F(26,729)<F(9,248) and F(3,80)<F(28,729)
        assert margin(C,F(1,27))==F(4,27)
        assert dist(81*F(1,27))==0
        assert dist(31*F(26,729))==F(77,729)<F(1,9)
        assert dist(50*F(28,729))==F(58,729)<F(1,9)
        assert margin(C,x)==F(2,11)>F(1,8) and dist(81*x)==F(5,11)
        print('trapped',F(9,248),F(3,80),'raw endpoints blocked by 31,50')
    else:
        assert dist(30*x)==F(1,11)

def attach(C,n,B,H):
    assert all(w<=B for w in C)
    d=3*H
    a=H+1
    assert margin(C,F(a,d))>=F(1,3)>F(1,n-1)
    if 2*(a*B%d)>d:
        a=d-a
    A=n*B*a+d
    D=n*B*d
    assert 0<A<D and all(n*min(A*w%D,(-A*w)%D)>=D for w in C+[B])

for n in (6,12,18,24,120):
    H=lcm(*range(1,4*n+1))
    P=H//(H&-H)
    r=2+P*(1 if P%4==1 else 3)
    C=[1,H,2*H]+[(j+2)*n*H+1 for j in range(1,n-4)]
    B=(n+1)*n*H+n//2*H+r
    assert len(C)==n-2
    T,L=thresholds(C,n)
    assert (B>T if n==6 else B<=L)
    for b in [B,max(C),max(C)+1,3*H*max(C),B*10**100]:
        attach(C,n,b,H)
    print(n,'Astra cell',1 if n==6 else 3,'5 speeds PASS')

tests=0
for h in range(3,103,3):
    C=[1,h,2*h,3*h+1,9*h+1]
    for n in (6,7,9,14):
        for b in range(max(C),max(C)+3*h):
            attach(C,n,b,h)
            tests+=1
print('additional direct D3 tests',tests,'PASS')
