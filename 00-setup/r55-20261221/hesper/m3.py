from fractions import Fraction as F
from math import sin,pi
import itertools
exec(open('hv55.py').read().split('def dist')[0])
def gam(h,c): h=float(h); return 1-2*h if c==0 else -sin(2*pi*c*h)/(pi*c)
H=[[ (max(F(0),R[i]) if j==i else beta) for j in range(q)] for i in range(q)]
def A(c): 
    s=0
    for i in range(q):
        p=1
        for j in range(q): p*=gam(H[i][j],c[j])
        s+=p
    return s
Z=A((0,)*q); M=P=0; n=0
for c in itertools.product(range(-3,4),repeat=q):
    if any(c) and sum(a*v for a,v in zip(c,V))==0:
        n+=1; a=A(c); M+=max(-a,0); P+=max(a,0)
print(n,Z,M,P)
