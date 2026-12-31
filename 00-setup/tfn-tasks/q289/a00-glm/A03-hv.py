from fractions import Fraction as F
def ok(V,N,t): return all(min((v*t)%1,1-(v*t)%1)>=F(1,N) for v in V)
res=[]
for N in range(10,80):
    q=N+1
    if N%2==0: a=2
    else:
        r=q//2; a=r-1 if r%2==0 else r-2
    V=[v for v in range(1,N+1) if v!=a]
    k=next(k for k in range(1,q) if (k*a)%q==q-1); b=q-a
    t=F(k,q)+F(1,N*q*b); res.append(ok(V,N,t))
print("3.2 family time all safe N=10..79:",all(res))
V=[v for v in range(1,61) if v not in (2,3)]+[61]; print("5.9 example 121/240:",ok(V,60,F(121,240)))
V=[1,3]+[2*j for j in range(1,34) if j not in (5,7)]; print("6 N=34 t=4/39:",ok(V,34,F(4,39)))
