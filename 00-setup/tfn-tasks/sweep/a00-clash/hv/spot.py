from fractions import Fraction as Fr
from math import gcd, lcm, floor, ceil
from functools import reduce
def crt(a,b,p,q):
    for n in range(p*q):
        if n%p==a%p and n%q==b%q: return n
def dist(w): w=w-floor(w); return min(w,1-w)
# (a) Section 5 N=72
N=72;p,q=11,13;K=143;r=4;f=51;T=1
ell=reduce(lcm,range(1,2*N+1));R=2*K*ell*T;D0=f*R;x=Fr(1,K*D0)
def build(nC,S):
    C=[K*(i*R+(1 if i>1 else 0)) for i in range(1,nC+1)]
    P=[(2*K-crt(a,0,p,q))*D0+crt(1,0,p,q) for a in range(r,p)]
    Q=[(2*K-crt(0,b,p,q))*D0+crt(0,1,p,q) for b in range(r,q)]
    Sv=[(2*K-crt(0,-c0,p,q)-Fr(r-1,2))*D0+crt(1,e,p,q)+K for e,c0 in S]
    Sv=[int(s) for s in Sv]; return C+P+Q+Sv
S1=[(1,-2),(1,0),(1,2),(-1,1),(-1,3)]
V1=build(50,S1); V2=build(49,S1+[(-1,5)])
for V in (V1,V2):
    assert len(V)==71 and len(set(V))==71 and reduce(gcd,V)==1
    wins=[n for n in range(K) if all(dist(v*(x+Fr(n,K)))>=Fr(1,N) for v in V)]
    strict=[n for n in wins if all(dist(v*(x+Fr(n,K)))>Fr(1,N) for v in V)]
    t2=all(dist(v*2*x)>Fr(1,N) for v in V)
    print("sec5 wins",wins,"strict",strict,"2x strict",t2)
# (b)(c) inequalities (7),(8)
bad=[]
for rr in range(50,3001):
    for k in range(2,rr//25+1):
        z=rr//5;u=ceil(rr*rr/(rr+k));F=4*((rr-1-2*z)**2//4);d0=z+1-2*(k-1)
        L=d0*(F-rr*rr+u*u);Rt=k*rr*(rr-z-1)
        if not(L>Rt and F-rr*rr+u*u>Fr(7*rr*rr,25) and d0>Fr(3*rr,25)): bad.append((rr,k))
print("ineq (7)(8) r 50..3000 bad",bad[:5],len(bad))
# F formula brute
for rr in range(6,60):
    z=rr//5;cnt=sum(1 for X in range(rr) for Y in range(rr) if abs(X-Y)>z and abs(X+Y-(rr-1))>z)
    assert cnt==4*((rr-1-2*z)**2//4),rr
print("F formula OK r 6..59")
# (d) sec3.1 lemma brute
import itertools
viol=0;checked=0
for rr in range(4,14):
  for z in range(1,4):
    if not((z==1 and rr>=6) or rr>=4*z+3): continue
    for P0 in range(2*rr-1, 2*rr+12):
      if z>=1 and not(z==1 and rr>=6) and P0<8*z+5: continue
      for a in range(1,P0):
        if gcd(a,P0)!=1 or a in(1,P0-1): continue
        for b in range(P0):
          good=[i for i in range(rr) if (a*i+b)%P0<rr]
          checked+=1
          if len(good)>=rr-z: viol+=1;print("viol",rr,z,P0,a,b)
print("lemma3.1 checked",checked,"viol",viol)
# (f) sec7 example
for NN in (5,6,7,8):
    D=reduce(lcm,range(1,2*NN+1));V=[D]+[1+i*D for i in range(NN-2)]
    t=Fr(D+1,NN*D);print("sec7",NN,all(dist(v*t)>=Fr(1,NN) for v in V),min(dist(v*t) for v in V)*NN)
# (g) sec6 N=48 family
N=48;r=6;p,q=11,13;K=143;k=1;nC=N-1-3*r-k;f=nC+1;T=1
ell=reduce(lcm,range(1,2*N+1));R=2*K*ell*T;D0=f*R;x=Fr(1,K*D0)
V=build(nC,[(-1,c0) for c0 in range(r+k)])
assert len(V)==N-1 and len(set(V))==N-1 and reduce(gcd,V)==1
wins=[n for n in range(K) if all(dist(v*(x+Fr(n,K)))>Fr(1,N) for v in V)]
print("sec6 N=48 strict wins",len(wins),"has (r-1)",(r-1) in wins)
