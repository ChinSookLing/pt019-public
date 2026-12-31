import itertools,sys
from math import gcd
from fractions import Fraction as F
def run(N,M):
  bad=[];tested=0
  far=sorted({F(p,q) for q in range(1,N+1) for p in range(0,q+1)})
  for S in itertools.combinations(range(1,M+1),N):
    vq={}
    ok=True
    for q in range(1,N+1):
      m=[v for v in S if v%q==0]
      if not m: ok=False;break
      vq[q]=min(m)
    if not ok: continue
    A=set(vq.values())
    L=[q for q in range(1,N+1) if any(s>q and vq[s]==vq[q] for s in range(q+1,N+1))]
    def conn(x,y,speeds):
      a=(x.numerator,vq[x.denominator]*1); a=(x.numerator*vq[x.denominator]//x.denominator,vq[x.denominator])
      b=(y.numerator*vq[y.denominator]//y.denominator,vq[y.denominator])
      nodes=[a,b]
      for v in speeds:
        for k in range(0,v+1):
          if x< F(k,v) <y: nodes.append((k,v))
      def ov(p,r): return N*abs(p[0]*r[1]-r[0]*p[1])<p[1]+r[1]
      seen={0};st=[0]
      while st:
        i=st.pop()
        if i==1: return True
        for j in range(len(nodes)):
          if j not in seen and ov(nodes[i],nodes[j]): seen.add(j);st.append(j)
      return False
    segs=list(zip(far,far[1:]))
    if not all(conn(x,y,S) for x,y in segs): continue
    tested+=1
    Ls=[(x,y) for x,y in segs if x.denominator in L or y.denominator in L]
    rest=[v for v in S if v not in A]
    best=None
    for r in range(0,len(rest)+1):
      for R in itertools.combinations(rest,r):
        if all(conn(x,y,list(A)+list(R)) for x,y in Ls): best=r;break
      if best is not None: break
    if best<len(L): bad.append((S,sorted(A),L,best))
  return tested,bad
for N,M in [(3,40),(4,30),(5,24)]:
  t,b=run(N,M); print(N,M,'full-chain tables',t,'|B|<|L| cases',len(b),b[:5],flush=True)
