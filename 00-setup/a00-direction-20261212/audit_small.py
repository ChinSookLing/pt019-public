"""Small independent comparison ONLY. Enumeration in this file stays outside the gate."""
from itertools import combinations_with_replacement
from gate_reference import bad, boundary, gate, floor_sum
def check(b):
    if not b: raise AssertionError("audit discrepancy")
def safe(V,a,d):
    N=len(V)+1
    return 0<a<d and all(d<=N*((a*v)%d)<=(N-1)*d for v in V)
f=0
for n in range(9):
 for m in range(1,13):
  for a in range(16):
   for b in range(18):
    check(floor_sum(n,m,a,b)==sum((a*j+b)//m for j in range(n)))
    f+=1
print('floor_sum', f)
hits=miss=intervals=conversions=0
for N in range(2,9):
 for W in combinations_with_replacement(range(1,9),N-1):
    V=tuple(w if i%2 else -w for i,w in enumerate(W))
    target=None
    for i,w in enumerate(W):
        M=N*w
        cnt=[sum(not (w<=(N*k+1)*v%M<=M-w) for v in W) for k in range(w)]
        if target is None and sum(cnt)<w: target=i
        for L,R in [(0,w),(0,w//2),(w//2,w),(w-1,w)]:
            check(bad(N,W,w,L,R)==sum(cnt[L:R]))
            intervals+=1
    t=gate(V)
    if t is None:
        check(target is None)
        miss+=1
    else:
        i,k,a,d=t
        check(target==i and 0<=k<W[i] and (a,d)==(N*k+1,N*W[i]) and safe(V,a,d))
        hits+=1
    for d in range(2,13):
        for a in range(1,d):
            if safe(V,a,d):
                i,k,A,D=boundary(V,a,d)
                check(A*d<=a*D and safe(V,A,D) and A==N*k+1 and D==N*W[i])
                conversions+=1
print('N=2..8, abs speeds 1..8 with repetitions, alternating signs')
print('inputs',hits+miss,'hit',hits,'gate_miss',miss,'interval_checks',intervals,'boundary_conversions',conversions)
for W in ((2,3,4,5,6,7,9),(2,3,4,5,6,7,16)):
    print(W, [bad(8,W,w,0,w) for w in W],gate(W))
check(gate((2,3,4,5,6,7,9))==(1,1,9,24))
check(gate((2,3,4,5,6,7,16)) is None and safe((2,3,4,5,6,7,16),9,128))
for W in [(-1,),(-5,-5,5),(1,2,3,4,5,6,7)]:
    t=gate(W)
    print(W,t)
W=(2,3,4,5,6,7,9)
scale=1<<4096
t=gate(tuple(scale*v for v in W))
check(t is not None and safe(tuple(scale*v for v in W),t[2],t[3]))
print('scaled example 2^4096: certified, anchor index (0-based)',t[0])
