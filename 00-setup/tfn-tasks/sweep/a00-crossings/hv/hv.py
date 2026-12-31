from fractions import Fraction as Fr
N=10**6; K=9574; T=N-6*K; c=2*N-14*K; print('T,c',T,c)
d=N-2; v=d*(N-1); E=[v,N*v,N*v//2+d//2,v+d-9575]
t=Fr(800248199751000001000003,999997000002000000000000)
s=9577; j=pow(s,-1,d); print('j',j); lam=1+Fr(3,N); t2=Fr(j,d)+lam/(N*v); print('t matches',t2==t)
def fold(w,t): x=(w*t)%1; return min(x,1-x)
print('ext strict',[fold(w,t)>Fr(1,N) for w in E])
# C=[1,N-5]: worst rows near residues; check sampled rows u with uj mod d in {1,d-1} plus small u
cands=set(range(1,2000))|set(range(N-2000,N-4))
for r in (1,2,d-1,d-2):
  u=(r*s)%d
  if 1<=u<=N-5: cands.add(u)
print('C sample min fold*N', min(fold(u,t) for u in cands)*N > 1)
a=t.numerator; D=t.denominator; worst=min(min((a*u)%D, D-(a*u)%D) for u in range(1,N-4))
print('full C min fold > 1/N', worst*N > D)
