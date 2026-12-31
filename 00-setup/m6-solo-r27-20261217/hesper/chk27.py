from fractions import Fraction as F
from math import gcd
def dist(z): z=z-(z.numerator//z.denominator); return min(z,1-z)
def analyze(V,N):
    a=F(1,N); pts=set()
    for v in V:
        for j in range(v+1):
            for e in (j+a,j+1-a):
                t=e/v
                if 0<=t<1: pts.add(t)
    pts=sorted(pts|{F(0)}); pts.append(F(1))
    safe=lambda t: all(dist(v*t)>=a for v in V)
    pos=any(safe((pts[i]+pts[i+1])/2) for i in range(len(pts)-1))
    iso=[t for t in pts[:-1] if safe(t)]
    return pos,iso
def pred(N,x,w):
    h=N-x
    if 2*x>=N:
        if w%x: return False
        m=w//x; nu=min([v for v in range(h,N) if gcd(v,x)==1],default=10**9)
        return nu>m*h
    if x>=2: return (N,x,w) in [(5,2,7),(6,2,9)]
    return (N,x,w)==(3,1,4)
bad=[];cnt=0;pure=0
for N in range(3,15):
  for x in range(1,N):
    for w in range(N,3*N+1):
      if w<N: continue
      V=[v for v in range(1,N) if v!=x]
      if w in V: continue
      V=V+[w]; pos,iso=analyze(V,N); cnt+=1
      if not pos and not iso: bad.append(('NOSOL',N,x,w))
      p=(not pos)
      pure+=p
      if p!=pred(N,x,w): bad.append((N,x,w,pos,len(iso)))
      if p and pred(N,x,w):
          E=sorted(F(a,N) for a in range(1,N) if gcd(a,N)==1)
          exp=[F(1,6),F(1,3),F(2,3),F(5,6)] if x==1 else E
          if iso!=exp: bad.append(('SET',N,x,w))
print('cases',cnt,'pure',pure,'bad',bad[:10],len(bad))
print('N8',analyze([1,2,3,4,5,7,12],8)[0],analyze([1,2,3,4,5,7,12],8)[1])
print('N9 x7 w14',analyze([1,2,3,4,5,6,8,14],9)[0])
print('5.2',analyze([1,12,23],4)[0],all(dist(v*F(26,92))>=F(1,4) for v in (1,12,23)))
print('N3 V(4,8)',analyze([4,8],3))
for j in range(1,4):
    N=6*j+2;x=N-2;V=[v for v in range(1,N) if v!=x]+[2*x]; print('6j+2',N,analyze(V,N)[0])
