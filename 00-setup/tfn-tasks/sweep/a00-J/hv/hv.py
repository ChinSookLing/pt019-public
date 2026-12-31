from fractions import Fraction as F
from math import floor
rows=[((1,3,4,5,9),(0,0,0,1,1),1,F(1,5)),((1,4,5,6,7,11),(0,1,1,2,2,3),1,F(15,34)),((1,2,3,4,5,7,12),(0,0,0,0,0,1,1),2,F(1,6)),
((1,3,4,5,7,11,12),(0,0,0,0,1,1,1),2,F(1,6)),((1,3,4,5,7,11,18),(0,0,0,0,1,1,2),2,F(1,6)),((1,4,5,6,7,11,13),(0,0,0,0,1,1,1),1,F(1,7)),((2,6,7,8,10,13,14),(0,0,0,0,0,1,1),3,F(1,13))]
for V,A,a,u in rows:
    N=len(V)+1; m=N-1; th=F(1,N); be=F(1,m)
    W=[v-a*x for v,x in zip(V,A)]; t=u/(1+a*u)
    ok=min(W)>0 and len(set(W))<len(W)
    for v,x,w in zip(V,A,W):
        n=floor(w*u); f=w*u-n; g=v*t-n
        ok&= be<=f<=1-be and th<=g<=1-th
    # short direction: A = round(vz) for some z with max|vz-A|<1/2 and not proportional
    zs=[F(k,10**4) for k in range(1,10**4)]
    short=any(all(abs(v*z-x)<F(1,2) for v,x in zip(V,A)) for z in zs) and any(A[i]*V[0]!=A[0]*V[i] for i in range(len(V)))
    print(V,'t',t,'(1) ok',ok,'short dir',short)
# (12J) integrals
def I(n,w,L,h): 
    # int_0^w (1-nLx/2)_+^h dx exact
    end=min(w, F(2,n*L)) if L else w
    a=F(n)*L/2
    return (1-(1-a*end)**(h+1))/(a*(h+1)) if L else w
print('12J N=10 k=2 h=2', I(10,1000,F(1,1501),2), '>', 100)
print('12J m=9', I(9,729,F(1000,1094229),2), '>', 81)
