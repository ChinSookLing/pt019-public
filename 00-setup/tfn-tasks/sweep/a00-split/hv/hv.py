from fractions import Fraction as Fr
from math import factorial
def nd(x): x=x%1; return min(x,1-x)
def f(l,x):
  return 1+sum(Fr((-2)**h,factorial(h))*max(Fr(0),x-Fr(h-1,l))**h for h in range(1,l+1))
print("f5",f(5,Fr(1))==Fr(421,46875),"f6",f(6,Fr(1))==Fr(3611,104976),"f10",f(10,Fr(1))==Fr(921513142217,11812500000000))
for l,c in [(5,Fr(2057,1953125)),(6,Fr(88057,3149280)),(10,Fr(219487298696467,2953125000000000))]:
  e=Fr(1,25*l); print(l,(1+e)*f(l,Fr(1))-e==c)
L={'甲':([1,2,15,28,100,198,1001,2048,9000],Fr(4,17),Fr(2,17)),'乙':([3,6,64,65,67,68,70,71,567],Fr(4951,51840),Fr(91,810)),
'丙':([1,30,130,131,133,134,136,137,1161],Fr(101,200),Fr(3,20)),'丁':([1,6,14,16,17,19,20,22,117],Fr(5,18),Fr(1,9))}
for k,(V,x,mn) in L.items(): print(k,min(nd(v*x) for v in V)==mn)
# (9) for 乙: T=63,m=9,N=10
m=9;N=10;T=63;S=1+Fr(1,m)+Fr(1,m*m);k=T//N;x=(k+S/N)/(T+1);print("乙(9) x",x)
# §4.6 components
def comps(V,N):
  segs=[(Fr(0),Fr(1))]
  for v in V:
    out=[]
    for a,b in segs:
      for kk in range(max(0,int(a*v)-1),min(v,int(b*v)+2)):
        c=Fr(kk*N+1,N*v);d=Fr((kk+1)*N-1,N*v);lo=max(a,c);hi=min(b,d)
        if lo<=hi: out.append((lo,hi))
    segs=out
  pos=[s for s in segs if s[0]<s[1]]; iso=set(s[0]%1 for s in segs if s[0]==s[1])
  # merge pos touching across 0/1 not needed
  return len(pos),len(iso)
for k,(V,_,_) in L.items(): print(k,"mother",comps(V,10),"child",comps(sorted(V)[:-1],9) if k!='甲' else '')
print("1..9",comps(list(range(1,10)),10))
