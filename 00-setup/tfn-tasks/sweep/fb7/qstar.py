import random,math
from math import gcd
def ok(N,v,a,q): return all(N*min((a*x)%q,q-(a*x)%q)>=q for x in v)
def qstar(N,v):
  q=2
  while True:
    for a in range(1,q):
      if gcd(a,q)==1 and ok(N,v,a,q): return q,a
    q+=1
def nu(v):
  q=2
  while any(x%q==0 for x in v): q+=1
  return q
random.seed(1);worst={}
for N in range(3,9):
  for H in [10**3,10**6,10**12]:
    mx=0
    for _ in range(300):
      v=[random.randint(1,H) for _ in range(N-1)]
      q,a=qstar(N,v); d=q-nu(v); mx=max(mx,q)
      worst[(N,H)]=max(worst.get((N,H),(0,)),(q,nu(v),v))
    print(N,H,'max q*',worst[(N,H)][:2],flush=True)
for N,Q in [(5,10),(6,20),(7,30),(8,40)]:
  L=1
  for i in range(1,Q+1): L=L*i//gcd(L,i)
  v=list(range(1,N-1))+[L]; print('F',N,Q,'q*',qstar(N,v),'nu',nu(v),'bits',L.bit_length())
