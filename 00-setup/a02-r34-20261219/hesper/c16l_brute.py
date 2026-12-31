import sys, random; sys.path.insert(0,'/workspace/work/r34/a02'); sys.path.insert(0,'/workspace/work/r34/a02/lib')
from fractions import Fraction as F
from math import lcm
import c16l
random.seed(34034)
def brute(U,n):
    D=n*lcm(*U)
    for a in range(1,D):
        if all(n*min(a*u%D,D-a*u%D)>=D for u in U): return F(a,D)
    return None
bad=0; tot=0; empt=0
for _ in range(2500):
    m=random.randint(2,5); U=[random.randint(1,14) for _ in range(m)]
    n=random.choice([m+1, random.randint(2,m+3)])
    st,t,rec=c16l.decide(U,n); b=brute(U,n); tot+=1
    if b is None: empt+=1
    if (st=='EMPTY')!=(b is None): bad+=1; print("MISMATCH",U,n,st,b)
print("cases",tot,"brute-empty",empt,"mismatch",bad)
def m8(V,t,N): return min(N*min((t*v)%1,1-(t*v)%1)-1 for v in V)
for V,t in [((216,1080,28878,22458,1,16171,2),F(257,432)),((3024,15120,422598,349674,1,226831,2),F(1567,6048)),((72,360,8286,9642,1,5431,2),F(8,42)),((72,360,8286,9642,1,5431,2),F(85,216)),((24,42,66,78,1,13,2),F(13,18))]:
    print(V,t,"min margin",m8(V,t,8))
