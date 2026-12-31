# A03 checks d) e) f) g) for KEY-11 (own code).
import sys, random
from fractions import Fraction as Fr
from math import gcd, lcm, floor
from functools import reduce
sys.path.insert(0,'/workspace/work/sweep/key11/hesper')
from hv import d3, d3f, mindenom, lcmr, chooseG, legacy_brute, generalG, sigma, P
random.seed(20261227)
P('== d) section 5.2')
five=[(1,14,16,21,24,26,30),(1,14,16,23,24,26,30),(1,16,23,24,26,28,30),(14,16,21,23,24,26,30),(16,21,23,24,26,28,30)]
for W in five: P(W,'13/22 D3:',d3(13,22,W,8),' general G:',generalG(list(W),8),' direct G:',chooseG(list(W),8),' least denom:',mindenom(W,8,40))
T8=(6,13,14,16,19,22,25); T7=(3,5,8,13,18,21)
P(T8,'8/27 D3:',d3(8,27,T8,8),' least denom:',mindenom(T8,8,40),' (3N=24) general G:',generalG(list(T8),8))
P(T7,'7/26 D3:',d3(7,26,T7,7),' least denom:',mindenom(T7,7,40),' (3N=21) general G:',generalG(list(T7),7))
P('== e) section 6 billing')
def fails(t,v,N):
    f=(t*v)%1; return N*min(f,1-f)<1
def bill(q,w,v,N):
    d=N*w; h=gcd(q,v); p=q//h; T=N*d*h; A=N*v*q+q*d-1
    c=(2*q*d-2+T-(A%T))//T
    return h,p,T,A,c
mism=0; eq=0; capviol=0; n=0
while n<20000:
    N=random.randint(2,12); w=random.randint(1,40); d=N*w
    q=random.randint(2,N)
    if not q<d: continue
    v=random.randint(1,120) if random.random()<0.8 else random.choice([w,2*w,q*w,d,d+1,d-1,q])
    h,p,T,A,c=bill(q,w,v,N); nf=0
    for j in range(q):
        t=Fr(1,d)+Fr(j,q)
        f=(t*v)%1
        if N*min(f,1-f)==1: eq+=1
        br=fails(t,v,N); fm=((A//T)+j*(v//h))%p<c
        if br!=fm: mism+=1
        nf+=br
    if nf>h*c: capviol+=1
    n+=1
P('20000 random (N,q,w,v): per-position mismatches formula vs brute:',mism,' equality positions:',eq,' count>h*c violations:',capviol)
L=lcmr(64); X=[1,L,L+2,2*L,2*L+3,3*L+5,4*L+7]
costs=[]
for v in X:
    h,p,T,A,c=bill(3,L,v,8); costs.append(h*c)
P('X bill q=3 w=L costs:',tuple(costs),' sum',sum(costs),'<3:',sum(costs)<3)
for j in range(3):
    t=Fr(1,8*L)+Fr(j,3); P('  j=%d D3=%s'%(j,d3f(t,X,8)), ' (=2/3+1/(8L))' if j==2 else '')
P('== f) section 7 hard tables')
for N,n,tab,tm in [(7,7,lambda L:[L,2*L,3*L+10,4*L+2,7*L+2,7*L+5],lambda L:Fr(1,3)-Fr(20,7*L)),
                   (8,8,lambda L:[L,L+23,2*L,2*L+16,4*L+25,5*L+17,7*L+16],lambda L:Fr(1,2)-Fr(18,8*L))]:
    L=lcmr(8*n); W=tab(L); t=tm(L)
    P('N=%d L=lcm(1..%d): primitive gcd=%d, time D3=%s, least d<=8N=%d: %s, direct G %s, general G (d<=min v+1 would be huge; tested d<=200) %s'%(
      N,8*n,reduce(gcd,W),d3f(t,W,N),8*N,mindenom(W,N,8*N),chooseG(W,N),'see below'))
    # general G: report k-splits availability
    ks=[]
    for k in range(2,N//2+1):
        C=[v for v in W if v%k==0]; V=[v for v in W if v%k]
        ks.append((k,len(V),all(gcd(v,k)==1 for v in V)))
    P('   k-splits (k,|V|,outer coprime):',ks)
    # billing
    best=None
    for q in range(2,N+1):
        for w in W:
            if q<N*w:
                s=0
                for v in W:
                    h,p,T,A,c=bill(q,w,v,N); s+=h*c
                if best is None or s<best[0]: best=(s,q)
    P('   min billing total over q,w:',best,' (needs < q to fire)')
P('== g) chooseG vs brute force over splits')
agree=0; dis=[]; hits=0
for it in range(3000):
    N=random.randint(4,7); 
    base=random.choice([1,2,3,4,6])
    W=[]
    for _ in range(N-1):
        W.append(random.randint(1,30)*(base if random.random()<0.6 else 1))
    a=chooseG(W,N) is not None; b=legacy_brute(W,N) is not None
    hits+=b
    if a==b: agree+=1
    else: dis.append(W)
P('3000 random tables N=4..7, speeds<=180: agree',agree,' brute hits',hits,' disagreements',len(dis),dis[:5])
