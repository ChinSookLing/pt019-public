from fractions import Fraction as F
import math
from math import gcd
# §1 example
V=(12,15,21,3,2,10,8); t=F(21,48); D=48
r=[(21*v)%D for v in V]; print("ex residues",r,"margins",[8*min(x,D-x)-D for x in r])
# §4 table independent numeric (grid midpoint integration)
tab={(1,1,1):0,(1,2,1):0,(1,3,1):242,(1,4,1):1352,(2,2,1):242,(2,3,1):1352,(2,4,1):3120,(3,3,1):3120,(3,4,1):4920,(4,4,1):6720,
     (1,1,3):242,(1,2,3):1352,(1,3,3):3120,(1,4,3):4920,(2,2,3):3362,(2,3,3):6272,(2,4,3):9840,(3,4,3):14792,(4,4,3):20160}
G=700
xs=[(i+0.5)/G*30-15 for i in range(G)]
worst=0
for (a,b,c),num in tab.items():
    tot=0
    for X in xs:
        for Y in xs:
            S=a*X+b*Y
            tot+=math.ceil((S+79*c)/128)-1-math.floor((S+49*c)/128)
    p=tot/G/G*(30/128)**2/c
    exact=num/(2*a*b*c*128**2)
    worst=max(worst,abs(p-exact))
    print((a,b,c),"num",round(p,7),"tab",round(exact,7))
print("max abs diff",worst,"1/768=",1/768)
# §6 family
for k in [11,12,50,10**6]:
    rr=47+280*k; Xs=[2**j*rr+1 for j in range(4)]; W=(1,2,4)
    H=min(max(x,w)//gcd(x,w) for x in Xs for w in W)
    rel=all(w*Xs[j]-(2**(j-i))*w*Xs[i]+(2**(j-i)-1)*w==0 for i in range(4) for j in range(i+1,4) for w in W)
    div=(Xs[0]%8==0,Xs[1]%5==0,Xs[2]%7==0)
    print("k",k,"minH",H,">=782",H>=782,"relations",rel,"div 8,5,7",div)
