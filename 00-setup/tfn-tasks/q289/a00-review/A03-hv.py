from fractions import Fraction as F
from math import lcm, gcd
N=60;L=16;Q=64;m=30
D={3,5,9,15,21,27}
C={0,-8,8,24}|set(range(1,32,2))|{-a for a in range(1,30,2) if a not in D}
B=1
for b in range(1,2*N+1):
    if b%L: B=lcm(B,b)
T=N*B
V=list(range(1,m+1))+[T+c for c in sorted(C)]
assert len(V)==N-1 and len(set(V))==N-1
def ok(t): return all(min((v*t)%1,1-(v*t)%1)>=F(1,N) for v in V)
t=F(T+3,N*T); print("safe (T+3)/NT", ok(t))
fails=sum(1 for p in range(1,N+1) for k in range(p) if not ok(F(N*k+1,N*p)))
print("old cells", sum(1 for p in range(1,N+1) for k in range(p)), "fail", fails)
print("peak odd k/64 all low", all(not ok(F(k,Q)) for k in range(1,Q)))
print("safe z", [z for z in range(N) if ok(F(T+z,N*T))])
