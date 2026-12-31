from fractions import Fraction as F
from math import ceil,floor
if not __debug__:raise RuntimeError('assertions required')
n=5
V=(1000000,1000002,1000004,10)
L=F(1,5);t=F(550003,2500010)
def ok(V,n,t):return all(1<=n*(v*t%1)<=n-1 for v in V)
assert ok(V,n,t) and not ok(V,n,L)
cnt=0
for v in V:
    for j in range(floor(v*L),floor(v*t)+1):
        a=F(5*j+1,5*v)
        if L<=a<t:
            assert not ok(V,n,a)
            cnt+=1
print('earlier endpoints',cnt)
for n in (6,8,10):
    k=n//2;K=12*n**6
    W=[1]+[K+2*j for j in range(k)]
    U=[2*K+K//(n*n)+i for i in range(1,k-1)]
    H=4*n*n*K
    i=ceil(F(K,n)+F(K,3*n*n)+F(1,n))
    j=floor(F(K,n)+F(K,2*n*n)+F(1,n))
    votes=[0]*len(U);valid=0
    for z in range(i,j+1):
        a=(4*n*n*z-4*n-1)
        def safe(w):return H<=n*(a*w%H) and n*(a*w%H+w)<=(n-1)*H
        assert all(map(safe,W))
        valid+=all(map(safe,U))
        for idx,w in enumerate(U):votes[idx]+=not safe(w)
    print(n,j-i+1,votes,j-i+1-sum(votes),valid)
    assert j-i+1-sum(votes)=={6:1656,8:3968,10:7640}[n]
print('edge', [q for q in range(21,43) if ok((1,3,7),4,F(q,84))])
