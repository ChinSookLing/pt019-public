from fractions import Fraction as Fr
def nd(x): x=x%1; return min(x,1-x)
N=101;m=100;r=25;k=12
Z=[z for z in range(1,k+1)]+[-z for z in range(1,k+1)]
def h(z):
  zi=pow(z%N,-1,N); x=(-1-zi)%N; return x if x else N
B0=N*N-1; SL0=(m-1)**2; Sz0=[h(z)*m-1 for z in Z]
J=[25,26,27,33,34,35,50]+list(range(73,99))
Istar=[28,29,36,30,31,32,37,38]+list(range(39,50))+list(range(51,73))
fac=[261,148,355,469,427,295,282,473,328,403,53,437,17,199,197,193,191,181,179,173,167,163,471,151,149,139,137,131,127,113,109,107,103,101,97,89,83,79,73,143]
assert len(Istar)==41 and len(fac)==40
e={28:1}
for i,(a,b) in enumerate(zip(Istar,Istar[1:])): e[b]=e[a]*fac[i]
T=500*e[72]
print('2..202 | T', all(T%q==0 for q in range(2,203)))
C=[]
for i in sorted(J+Istar):
  C0=0 if i==28 else i*N
  f=0 if i in J else e[i]+(1 if 30<=i<=47 and i!=36 else 0)
  C.append(T*C0+f)
S=[T*SL0]+[T*s for s in Sz0]; B=T*B0
V=C+S+[B]; print('rows',len(V),'distinct',len(set(V))==len(V),'B max',max(V)==B,'odd rows',sum(v%2 for v in V), 'has1', 1 in V)
u=Fr(1,2)+Fr(1,100*T)
print('u: B',nd(B*u),'Cmin>1/100',min(nd(c*u) for c in C)>Fr(1,100),'S',set(nd(s*u) for s in S))
safe=[l for l in range(0,101) if all(nd(v*(u+Fr(l,101*T)))>Fr(1,101) for v in V)]
print('safe labels',len(safe))
fs=lambda sg: next(l for l in range(1,101) if all(nd(v*(u+sg*Fr(l,101*T)))>Fr(1,101) for v in V))
print('first safe +/-',fs(1),fs(-1))
for sg in (1,-1):
  t=u+sg*Fr(13,101*T); print('witness min',min(nd(v*t) for v in V))
