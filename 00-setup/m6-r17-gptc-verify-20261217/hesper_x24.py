from fractions import Fraction as F
from math import gcd
def dist(x): x%=1; return min(x,1-x)
def run(N,P,s,start,step):
    V=list(start);j=0
    while len(V)<N-1: V.append(step(j));j+=1
    rows=[[v for v in V if N*dist(v*(s+F(k,P)))<1] for k in range(P)]
    return V,rows
V,r=run(42,3,F(1,43),[43,115,100],lambda j:3*(1+43*j));print('P3',r)
V,r=run(42,8,F(1,43),[43,236,322,193],lambda j:8*(1+43*j));print('P8',r)
V,r=run(17,9,F(1,181),[543,694,271,1297],lambda j:90+1629*j);print('N17',r,len(V))
print('alt 1/16', all(17*dist(v*F(1,16))>=1 for v in V))
print('orders',[9//gcd(9,v) for v in V[:4]])
# a=1 passes the e|24 core: rows with e|gcd(9,24)=3
core=[v for v in V if (9//gcd(9,v)) in (1,3)]
print('core a=1 ok', all(17*dist(v*(F(1,181)+F(1,9)))>=1 for v in core))
