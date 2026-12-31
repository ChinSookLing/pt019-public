from fractions import Fraction as F
from math import floor
import random
def rnd(x): # nearest int
    return floor(x+F(1,2))
def chk(V,A,c,d,u,t,b,N):
    m=N-1; th=F(1,N); be=F(1,m); W=[c*v+d*a for v,a in zip(V,A)]
    if min(W)<=0: return False
    for v,a,w in zip(V,A,W):
        n=floor(w*u); f=w*u-n; g=v*t+a*b-n
        if not (be<=f<=1-be and th<=g<=1-th): return False
    return len(set(W))<len(W)
# 1. §2 instance
h=2310;m=h+2;N=h+3;k=3;Y=k*m;B=(k+1)*h
V=[v for v in range(1,m) if v!=h]+[Y,B]; A=[(v+1)//3 for v in V]
print('§2 N=2313 P3 cert (1):',chk(V,A,1,-1,F(3,2*N+2),F(1,N),0,N), 'primitive gcd', __import__('math').gcd(*V))
# peak check: x=k/(km+1) row 1 and Y at gamma=H/S
x=F(k,k*m+1); print(' peak phases row1,Y:',x, (Y*x)%1, ' H/S=',F(k,k*m+1))
# 2. §8.1 existence of j for all N 8..200, s 1..N-2
bad=[]
for N in range(8,201):
    for s in range(1,N-1):
        ok=any(any(F(2*q+1,2)*N>=j*s and F(2*q+1,2)*N<=j*(s+1) for q in range(j)) for j in range(1,(N+1)//2) if 2*j<N)
        if not ok: bad.append((N,s))
print('§8.1 j exists N=8..200 all s: bad',bad[:5],len(bad))
# 3. §8.2 random lists: adjacent pair, no multiple of N
random.seed(19); fails=0; tests=0
for it in range(3000):
    N=random.randint(8,30); m=N-1
    v=random.randint(1,400)
    if v%N==0 or (v+1)%N==0: continue
    rest=set()
    while len(rest)<m-2:
        w=random.randint(1,800)
        if w%N and w not in (v,v+1): rest.add(w)
    V=[v,v+1]+sorted(rest)
    # pick j: smallest with half-integer in [jv/N, j(v+1)/N]
    js=[j for j in range(1,N) if 2*j<N and any(j*v<=F(2*q+1,2)*N<=j*(v+1) for q in range(j*(v+1)//N+2))]
    if not js: fails+=1; print('no j',N,v); continue
    j=js[0]; hlf=[q for q in range(j*(v+1)//N+2) if j*v<=F(2*q+1,2)*N<=j*(v+1)][0]
    left= (j*v==F(2*hlf+1,2)*N); right=(j*(v+1)==F(2*hlf+1,2)*N)
    def Aw(w):
        x=F(j*w,N); fl=floor(x)
        if x-fl==F(1,2): return fl if left else fl+1 if right else fl  # same side for all
        return rnd(x)
    A=[Aw(w) for w in V]
    if A[1]-A[0]!=1: fails+=1; print('pair not split',N,v,j); continue
    tests+=1
    if not chk(V,A,1,-1,F(1,N-j),F(1,N),0,N): fails+=1; print('fail',N,V[:4],j)
print('§8.2 random tests',tests,'fails',fails)
