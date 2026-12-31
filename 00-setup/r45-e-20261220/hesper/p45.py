from fractions import Fraction as F
import itertools, random
def fd(x): x=x%1; return min(x,1-x)
def G_check(V,i,s,t,N):
  q=N-1; C=[v for v in V if v!=i]
  return all(fd(v*s)>=F(1,q) for v in C) and all(fd(v*t)>=F(1,N) for v in V) and all((v*s)//1==(v*t)//1 for v in C)
def rule(V,N):
  q=N-1
  cls={}
  for v in V: z=min(v%N,(-v)%N); cls.setdefault(z,[]).append(v)
  for z in range(1,(N-1)//2+1):
    rows=cls.get(z,[])
    if len(rows)<=1:
      a=pow(z,-1,N); t=F(a,N); i=rows[0] if rows else V[0]
      return i,t,t
  w=max(V); z=min(w%N,(-w)%N)
  if len(cls[z])==2:
    i=[v for v in cls[z] if v!=w][0]; a=pow(w,-1,N); t=F(a,N); s=t+F(1,N*q*w)
    return i,s,t
  return None
random.seed(1); tot=bad=none=0
for N in (5,7,11,13):
  q=N-1
  for trial in range(3000 if N<11 else 800):
    V=sorted(random.sample([v for v in range(1,8*N) if v%N],q))
    r=rule(V,N); tot+=1
    if r is None: none+=1; continue
    if not G_check(V,*r,N): bad+=1; print("BAD",N,V,r)
print("tested",tot,"fail",bad,"rule-none",none)
