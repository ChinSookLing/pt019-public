from fractions import Fraction as Fr
from math import gcd
def nd(x): x=x%1; return min(x,1-x)
lists={'A10':([3,6,10,11,13,14,16,17,81],15,10),'A50':([392+i for i in range(1,49) if i!=7]+[7,19208],64,50),
'甲':([1,2,15,28,100,198,1001,2048,9000],17,10),'乙':([3,6,64,65,67,68,70,71,567],15,10),'丙':([1,30,130,131,133,134,136,137,1161],22,10),'丁':([1,6,14,16,17,19,20,22,117],18,10)}
for k,(V,K,N) in lists.items():
  U=[j for j in range(1,K) if gcd(j,K)==1]
  A=[set(j for j in U if nd(Fr(v*j,K))<Fr(1,N)) for v in V]
  votes=sum(len(a) for a in A); blocked=len(set().union(*A))
  # Kruskal max spanning tree
  n=len(V); edges=sorted(((len(A[i]&A[j]),i,j) for i in range(n) for j in range(i+1,n)),reverse=True)
  par=list(range(n))
  def f(x):
    while par[x]!=x: x=par[x]
    return x
  tr=0
  for w,i,j in edges:
    a,b=f(i),f(j)
    if a!=b: par[a]=b; tr+=w
  safe=[j for j in U if all(nd(Fr(v*j,K))>Fr(1,N) for v in V)]
  print(k,K,len(U),votes,tr,votes-tr,blocked,safe)
def run(N,blocks,C):
  p=Fr(2,N);L=(1-p)/p;X=Fr(N-2,N-3) if blocks[0]>1 else Fr(1);s=Fr(1)
  for k in blocks[1:]:
    t=p*k;den=1-t*(1+X/C)
    if den<=0: return None
    s*=den; X=(X/C+L*t*(1+X/C))/den
  return s
print("6.2 N10 C7",run(10,[3,2,2,2],7),run(10,[3,2,2,2],6))
for N,b,c in [(20,[4,5,5,5],24),(100,[24,25,25,25],121),(100,[1,49,49],117700)]:
  print(N,b,c,run(N,b,c) is not None, run(N,b,c-1) is None)
