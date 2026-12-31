from fractions import Fraction as F
from math import gcd,lcm
def nd(x): return abs(x-round(x))
def mn(V,x): return min(nd(v*x) for v in V)
# §7 binary
m,N,t,v=16,17,800,154
lv=[r for r in range(1,8) if abs(v*(2*r-F(1,N))/t-2)<F(m,N)]
U=[j for j in range(m) if j%2]
cap=sum(nd(v*(j+(2*r-F(1,N))/t)/m)<F(1,N) for r in range(1,8) for j in U)
print('7 binary levels',lv,'cap',cap,'phi',len(U))
# §4 alt scale
m,t,s=27,27000,270000;B=m*t;H=[s+r for r in range(1,27) if r%3];E=[3*i for i in range(1,9)]
x=F(90001,2430000);print('4 alt',mn(H+E+[B],x),mn(H+E+[B],x)>F(1,28),len(H+E))
# §8.3
m,N=35,36;t=10*m**3*lcm(*range(1,2*N+1));B=m*t
H=[t+i for i in range(2,35) if i%7];E=[2*t+1,2*t+2,t-14,t-21,84];V=H+E+[B]
Uu=[j for j in range(m) if gcd(j,m)==1]
wins=[sum(mn(V,(j+(7*r-F(1,N))/t)/m)>=F(1,N) for j in Uu) for r in range(1,5)]
zero=mn(V,(0+(7*4-F(1,N))/t)/m)>=F(1,N)
T=(1+(7-F(1,N))/t)/m;print('8.3 wins',wins,'zero',zero,'witness',mn(V,T)==F(1,N),len(V))
# §5 m=27 witness and count
m=27;N=28;D=9;t=10*m**3*lcm(*range(1,2*N+1));B=m*t
H=[t+i for i in range(1,m) if i%3];J=[7*t//10-3*d for d in range(1,D) if d%3];K=[t-b for b in range(1,m) if b%27==0];S=[D]+[9*b for b in range(2,m//9) if b%3]
C=H+J+K+S;V=C+[B];print('5 sizes',len(H),len(J),len(K),len(S),len(set(V)))
T=(1+(6-F(1,N))/t)/m;print('5 witness',mn(V,T)==F(1,N))
Uu=[j for j in range(m) if j%3]
tot=0;ok=True
for r in range(1,D):
    w=[j for j in Uu if mn(V,(j+(3*r-F(1,N))/t)/m)>=F(1,N)]
    pred=(r%9!=0) and not (7<=7*r%30<=13 or 17<=7*r%30<=23)
    ok&= (len(w)==(len(Uu) if pred else 0)); tot+=len(w)
print('5 (7) m=27',ok,'wins',tot)
# §2 capacity sweep (4): odd prime powers, non-unit v with v z_{D-1} <= m-delta
for p,a in ((3,2),(3,3),(5,2),(7,2)):
    m=p**a;N=m+1;D=m//p;t=200;Fm=(p-1)*D;dl=F(m,N);Uu=[j for j in range(m) if j%p];worst=0
    for v in range(1,3*t):
        if gcd(v,m)==1 or v%m==0: continue
        if v*(p*(D-1)-F(1,N))/t>m-dl: continue
        c=sum(nd(v*(j+(p*r-F(1,N))/t)/m)<F(1,N) for r in range(1,D) for j in Uu)
        worst=max(worst,c)
    print('cap',m,'worst',worst,'F',Fm,worst<=Fm)
