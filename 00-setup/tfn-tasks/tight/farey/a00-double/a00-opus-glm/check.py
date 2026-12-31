"""Selected arithmetic witnesses only. No input search or web access."""
from fractions import Fraction as F
from math import gcd, ceil, floor, lcm
if not __debug__:
    raise RuntimeError("Use Python without -O")
def dist(t):
    return min(t%1,(-t)%1)
def val(C,x):
    return tuple(dist(v*x) for v in C)
def boundaries(C):
    m=len(C)+1
    def pair(v,w,strict):
        g=gcd(v,w)
        r=F(v+w,m*g)
        c=g*(floor(r)+1 if strict else ceil(r))
        return F(2*v*w-v-w,(m+1)*c-v-w)
    return tuple(max(pair(v,w,strict) for v in C for w in C) for strict in (True,False))
def task_c():
    C=(2,5,15)
    B=16
    assert boundaries(C)==(F(28,3),26)
    assert min(C)<B//4 and {v%4 for v in C if v>B//4}=={1,3}
    assert all(any(u%d==0 for u in C) for d in (2,3))
    assert not any(u%4==2 and 2*u>15 for u in C)
    ends=[F(j,4)+d*F(1,80) for j in (1,3) for d in (-1,1)]
    assert all(min(val(C,x))<F(1,5) for x in ends)
    assert val(C+(B,),F(3,10))==(F(2,5),F(1,2),F(1,2),F(1,5))
    T=F(1,4)+F(2,4*15)
    assert T==F(17,60)
    assert min(val(C,T))==F(1,4)
    assert min(val(C,T+F(1,2*4*15*15)))>F(1,4)
    assert min(val((1,3,4),F(3,7)))==F(2,7)>F(1,4)
    print('C m=4', 'thresholds',*boundaries(C),'endpoints',*ends,'3/10',*val(C+(B,),F(3,10)))
    C=tuple(range(1,8))
    assert 6%8==2*7%8 and 2*6>7
    assert 7*7%8==1 and 1*7%8==7
    print('C m=8 standard, c=7 to w=6, k=2')
def task_a(q):
    m=3*q
    D=tuple(q*2**i for i in range(m-3))
    C=D+(1,3)
    ext={v//q*2**r for r in (0,1) for v in D}
    u=F(1,3)
    assert len(C)==m-1 and len(ext)==m-2 and 1 in ext
    assert min(val(ext,u))==u
    assert dist(u)>q*(1-F(2,m))/max(C)
    labels=[[(2**r*u+j)/q for j in range(q) if r==0 or j%2] for r in (0,1)]
    counts=[sum(min(val(C,x))>=F(1,m) for x in layer) for layer in labels]
    byrow=[sum(2 if dist(v*x)<F(1,m) else 1 if dist(v*x)==F(1,m) else 0 for layer in labels for x in layer) for v in (1,3)]
    assert all(k<=2 for k in byrow) and sum(counts)>=3*q//2-2
    if q==4: assert counts==[3,2]
    if q==8: assert 3*q//2-2>q
    print('A',m,q,'closed counts',*counts,'double charge by row',*byrow,'lower bound',3*q//2-2)
def task_b():
    assert F(2*7*2,2*8-7)==F(28,9)>3
    g,h,d,v=21,3,3,84
    dp=d//gcd(d,v//g)
    rho=gcd(g//h,dp)
    A=[2+v//g*i*(g//h) for i in range(h)]
    assert A==[2,30,58]
    assert sum(a%d==0 for a in A)==h*rho//dp==1
    assert 114*(d*8-7)>=2*7*v
    print('B circles',*A,'deleted',h*rho//dp)
def review():
    assert 13*dist(F(3*37,4))==F(13,4)
    assert [v for v in (4,8,12,16,20,28,32,36,40) if dist(v*F(38,48))==F(1,6)]==[4,20,28]
    assert 2*3*4*104-7==2489
    assert 4*(F(1,9)-F(9,25))==F(-224,225)
    L=lcm(*range(1,27))
    assert L==26771144400
    assert dist(13*L*F(8773736401,35094945600))==F(1,12)
    print('GLM fixed arithmetic TEST')
task_c()
task_a(4)
task_a(8)
task_b()
review()
