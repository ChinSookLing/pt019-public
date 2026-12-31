from fractions import Fraction as F
from math import gcd, floor, ceil
def safe(V,t,N):
    t=F(t); return all(N*min((v*t)%1,1-(v*t)%1)>=1 for v in V)
def nd(x): x=x%1; return min(x,1-x)
V=[12782735067,52956711763,74098394437,96015415931,118158868381,129859329600]; N=7
for t in [F(36,827112078667),F(15,518688761059)]: print('§1',t,safe(V,t,N))
# §2 compatible check given template A, sub s (safe at 1/q), J=floor(a s), parent interval
def parent_iv(V,A,s,N):
    J=[floor(a*s) for a in A]
    L=max(F(N*j+1,N*v) for j,v in zip(J,V)); R=min(F(N*j+N-1,N*v) for j,v in zip(J,V)); return J,L,R
A=[1,4,6,8,9,10]; q=len(set(A))+1
for s in [F(4,7),F(5,14),F(1183,2048)]:
    print('sub',s,all(q*nd(a*s)>=1 for a in A), parent_iv(V,A,s,N))
# brute-force: all compatible sub-times for a template, exact, by enumerating J (small)
from itertools import product
def spectrum_small(V,A,N,dmax):
    X=sorted(set(A)); q=len(X)+1; res=set()
    for d in range(2,dmax+1):
        for b in range(1,d):
            if gcd(b,d)!=1: continue
            s=F(b,d)
            if not all(q*nd(x*s)>=1 for x in X): continue
            J,L,R=parent_iv(V,A,s,N)
            if L<=R: res.add(d); break
    return res
# §6.1 family
bad=0;cnt=0
for N in range(6,17,2):
  for u in range(3,16):
    for c in range(1,u):
      if not (3*c>u and 2*c<u): continue
      V=[u]+[ (i*u+1) if i%2 else (i*u-c) for i in range(2,N)]
      # fix: v_2 = 2u-c (i=2 even)
      A=[floor(F(v,u)+F(1,2)) for v in V]
      assert A==list(range(1,N)),(N,u,c,A)
      cnt+=1
      if not safe(V,F(1,2*u),N): bad+=1;print('direct fail',N,u,c)
      sp=spectrum_small(V,A,N,4*N)
      if sp: bad+=1; print('spectrum nonempty',N,u,c,sp)
print('§6.1 cases',cnt,'bad',bad)
# N=4 variant
for u in range(4,30,2):
    V=[u,3*u//2,3*u+1]; A=[floor(F(v,u)+F(1,2)) for v in V]
    print('N4',u,A,safe(V,F(1,2*u),4),spectrum_small(V,A,4,40)) if u<12 else None
# §6.2
V=[5,17,20,24]
print('§6.2 2/15',safe(V,F(2,15),5),[ (2*v)%15 for v in V],'51/100',safe(V,F(51,100),5))
for A in [[1,3,4,5],[1,3,5,5]]: print('A',A,spectrum_small(V,A,5,200))
# §3.1 examples
print('V=A=(1,2)',spectrum_small([1,2],[1,2],3,40),'V=A=(3,6)',spectrum_small([3,6],[3,6],3,60))
# §1 cofinite: d>=240100 in [4/7,41/70]? check few d have coprime b with s in interval and safe
lo,hi=F(4,7),F(41,70); ok=0
for d in [240100,240101,300000,2**20]:
    b=ceil(lo*d); 
    while gcd(b,d)!=1: b+=1
    s=F(b,d); J,L,R=parent_iv(V:=[12782735067,52956711763,74098394437,96015415931,118158868381,129859329600],[1,4,6,8,9,10],s,7)
    print('d',d,s<=hi, all(7*nd(a*s)>=1 for a in [1,4,6,8,9,10]),L<=R,L)
print('49/l^2 for l=1/70:',49*70**2)
