from fractions import Fraction as Fr
def fold(w,t): x=(w*t)%1; return min(x,1-x)
N=1000000040001; d=N-40000; v=2*d
t=Fr(1509609497725771790569682386165753339,2000000160006003200320006003200160002)
K=65536; lam=1+Fr(K,4*N); s=40013; j=(-pow(s,-1,d))%d; print('time matches',Fr(j,d)+lam/(N*v)==t)
rep=[(40000,2),(17000,2),(13001,3),(11003,4),(5001,7),(997,25),(81,127),(6,10001)]
spec=[m*(N-a) for a,m in rep]+[N,v+40009,N*v]
print('special strict',all(fold(w,t)>Fr(1,N) for w in spec))
# low rows u<N with uj mod d near ±1: u≡±s, ±2s... check residues r with |r|<=K small
a=t.numerator;D=t.denominator; bad=0
for r in range(-3000,3001):
  if r==0: continue
  u=(r*(-s))%d   # uj≡r  => u ≡ r*j^{-1} = r*(-s)
  for uu in (u,u+d):
    if 1<=uu<N and fold(uu,t)<=Fr(1,N): bad+=1
print('low rows with residue |r|<=3000 failing:',bad)
# N=32, 90 replaces 30
V=[x for x in range(1,32) if x!=30]+[90]; best=Fr(0)
for Dd in range(2,800):
  for k in range(1,Dd//2+1):
    tt=Fr(k,Dd); m=min(fold(w,tt) for w in V)
    if m>best: best=m
print('N32 peak',best)
