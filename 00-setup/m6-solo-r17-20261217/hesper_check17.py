from fractions import Fraction as F
from math import gcd
def dist(x): x%=1; return min(x,1-x)
def safe(v,t,N): return N*dist(v*t)>=1
# §4.1 tables
N=16; s=F(1,17)
for P,start in [(3,[17,5,22]),(4,[34,21,55]),(8,[17,76,42,25])]:
    V=list(start); j=0
    while len(V)<15: V.append(P*(1+17*j)); j+=1
    rows=[]
    for k in range(P):
        t=s+F(k,P); bad=[v for v in V if not safe(v,t,N)]; rows.append(bad)
    print(P,rows, [all(safe(v,F(*w),N) for v in V) for w in {3:[(1,16)],4:[(7,25)],8:[(1,27)]}[P]])
# §1 counter N=4 V=(1,7,4) t=3/8
print('N4', all(safe(v,F(3,8),4) for v in (1,7,4)))
# §7 N=6 V=(1,15,29,43,30**5) t=3/7 residues
print('N6', [ (3*v)%7 for v in (1,15,29,43,30**5)], all(safe(v,F(3,7),6) for v in (1,15,29,43,30**5)))
# §5 42-person: P=8 s=1/43 grid empty
N=42; V=[43,236,322,193]+[8*(1+43*j) for j in range(37)]; s=F(1,43)
print('N42 len',len(V),'safe k',[k for k in range(8) if all(safe(v,s+F(k,8),N) for v in V)])
# §6 first family member N=43 (l=3,m=24), P=60*4+45=285
from math import lcm
from functools import reduce
l=3;m=3*2**l;N=19*m//12+5;P=285;A=reduce(lcm,range(1,m+1));M=P*A
J=sorted(set(list(range(3,m+1))+[2*j for j in range(3,m+1) if j%2]+[2*m]))
H=[M//j for j in J];B=[1,P//5]+[i*P//3 for i in range(1,m//2+1) if i%3]
x=9*M//8+1;y=x+1;W=N*M;V=B+H+[x,y,W]
s0=F(2*N*N+1,N*N*M)
print('N',N,'count',len(V),len(set(V)))
good=[k for k in range(P) if all(safe(v,s0+F(k,P),N) for v in V)]
a=-(-P//N); kst=min(a+i for i in range(3) if gcd(a+i,15)==1)
print('blocked',P-len(good),'good',len(good),'first',good[0],'formula',kst, 'votes',sum(1 for k in range(P) for v in V if not safe(v,s0+F(k,P),N)))
t=s0+F(good[0],P); print('t',t)
