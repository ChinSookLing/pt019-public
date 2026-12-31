from chk import *
random.seed(2); res=[]
for N in (4,5,6):
    for _ in range(50):
        V=tuple(sorted(random.sample(range(1,25),N-1)))
        if math.gcd(*V)!=1: continue
        h,t,lam,ok,mink=test(V)
        for r in range(1,N-1):
            res.append((float(h-(F(1,N-r)-sum(lam[:r])/2)),V,r,str(h)))
res.sort(); print(res[:5])
