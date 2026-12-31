from fractions import Fraction as F
def dist(x): x=x-(x.numerator//x.denominator); return min(x,1-x)
def f(V,t): return min(dist(v*t) for v in V)
for T in (8,10,12):
    N=T-1; V=list(range(3,T-1))+[T*T+1,T*T+T-1]
    assert len(V)==N-1
    a=F(1,T); eps=F(1,10**6)
    print(T,"f(1/T)",f(V,a),"local",f(V,a+eps)<f(V,a)>f(V,a-eps),"f(1/N)",f(V,F(1,N)),">=1/N",f(V,F(1,N))>=F(1,N))
    # all integer multiples k/T value <= 1/T
    print(" max over k/T:",max(f(V,F(k,T)) for k in range(T)))
V=[2,5,7,8,9]; print("mirror t=5/16:",f(V,F(5,16)))
V=[1,3,4,5,6,7,11]; print("t=7/15:",f(V,F(7,15)),"t=14/15:",f(V,F(14,15)))
