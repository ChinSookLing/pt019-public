from fractions import Fraction as F
from math import gcd, floor
V=[1,3,4,5,9]; q=len(V); N=q+1; w=max(V)
b=F(1,q); beta=b-F(1,2*N*w)
def C(vi,vj):
    g=gcd(vi,vj); return g*((vi+vj-1)//(N*g))
R=[max((C(V[i],V[j])-V[i]*beta)/V[j] for j in range(q) if j!=i) for i in range(q)]
def dist(x): x=x-floor(x); return min(x,1-x)
# breakpoints: all points where ||v u|| = t for thresholds
L=1
for v in V: L=L*v//gcd(L,v)
pts=set([F(0),F(1)])
ths=[beta]+[max(F(0),r) for r in R]
for v in V:
    for t in ths:
        for n in range(v+1):
            for x in (F(n)+t, F(n)-t):
                u=x/v
                if 0<=u<=1: pts.add(u)
pts=sorted(pts); tot=F(0); per=[]
for i in range(q):
    s=F(0)
    for a,c in zip(pts,pts[1:]):
        m=(a+c)/2
        if dist(V[i]*m)>=R[i] and all(dist(V[j]*m)>beta for j in range(q) if j!=i): s+=c-a
    per.append(s)
print("beta",beta,"R",R); print("I_i",per,"I",sum(per))
S=sum(V); CV=F(2*q,9)*(sum(F(S-v,v) for v in V)+2**q-q-1); print("C_V",CV)
