from fractions import Fraction as F
from math import gcd,lcm
def nd(x): return abs(x-round(x))
def mn(V,x): return min(nd(v*x) for v in V)
# §2.2 witness, T=1,5
for T in (1,5):
    B=4324320*T; off=[1,2,-8,4,5,39,18,19,9,32]
    C=[7]+[B//2+c for c in off]; t=F(1,11)+F(4,5*B)+F(2,5)
    print('2.2 T',T,'min',float(mn(C+[B],t)),mn(C+[B],t)>F(1,13))
    # strict X membership of x_i
    print('  x_i in X', all(mn(C,F(1,11)+F(2*i,B))>F(1,12) for i in range(T+1)))
# §2.3 witness
for T in (1,5):
    B=4324320*T; d=[c-(165 if c==5 else 660) for c in (1,2,-8,4,5,39,18,19,9,32)]
    C=[7]+[B+x for x in d]; w=F(1,11)+F(2,5*B)+F(2,5)
    print('2.3 T',T,mn(C+[B],w)>F(1,13), all(mn(C,F(1,11)+F(i,B))>F(1,12) for i in range(T+1)))
# §4 (5) independent, p=3 a=3 and p=2 a=3
for p,a in ((2,3),(3,3)):
    m=p**a;N=m+1;D=m//p;t=lcm(*range(1,2*N+1))*m**3;B=m*t
    H=[t+r for r in range(1,m) if r%p];E1=[t-r for r in range(1,m) if r%p==0 and r%D];E0=[k*D for k in range(1,p)]
    V=H+E1+E0+[B];ok=True
    for h in range(1,m):
        z=(h-F(1,N))/t
        for j in range(m):
            pas=mn(V,(j+z)/m)>=F(1,N)
            ok&= pas==(h%D==0 and j%p!=0)
    print('4 (5)',p,a,ok)
# §5 b: max hits of AP with diff not ±1 for P in 2r-1..2r+5
def best(P,r):
    b=0
    for a in range(2,P-1):
        if gcd(a,P)!=1: continue
        Z=[a*i%P for i in range(r)]
        for s in range(P): b=max(b,sum((z+s)%P<r for z in Z))
    return b
ok=True
for r in range(6,19):
    for P in range(2*r-1,2*r+6):
        if best(P,r)>(2*r+2)//3: ok=False;print('bad',r,P)
print('(8) r=6..18 P=2r-1..2r+5',ok)
print('b 99,101',best(99,50),best(101,50))
f=lambda r,b,t,s:min(r*r-s*(r+b-t-1),2*t*r-t*t-t%2-s*t)
print('table',f(50,33,40,52),f(50,34,41,58),f(50,33,40,59))
print('7r/6 positive r=6..3000',all(f(r,(2*r+2)//3,2*r-r*7//6-1,7*r//6)>0 for r in range(6,3001)))
