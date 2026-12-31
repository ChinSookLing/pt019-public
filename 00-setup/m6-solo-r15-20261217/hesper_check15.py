from math import gcd
def ok(N,V,a,D):
    assert 0<a<D
    m=min(min(a*v%D,(-a*v)%D) for v in V)
    return N*m>=D, m, N*m==D
M=720720
print("N11",ok(11,[3,5,6,12,21,24,35,2840,2841,27720],20329,304920))
X=[M//i for i in (16,15,14,13,12,10,8,7,6,5,4,3)]
V=X+[791621,812692,16*M]
print("R14-7 s0",ok(16,V,57,20500480))
print("R14-7 1/363",ok(16,V,1,363), [v%363 for v in (791621,812692,16*M)])
M2=360360
V2=[1]+[M2//i for i in range(3,14)]+[405405,405406,5765760]
print("N16 s0",ok(16,V2,57,10250240), [v for v in V2 if 16*min(57*v%10250240,(-57*v)%10250240)<10250240])
print("N16 t",ok(16,V2,788537,10250240))
from fractions import Fraction as F
print(F(57,10250240)+F(1,13)==F(788537,10250240))
# (1,2,3) N=4 P=4 votes
for k in range(4):
    print(k,[v for v in (1,2,3) if 4*min(k*v%4,(-k*v)%4)<4])
# 11-person orders at D=15
print([15//gcd(15,v) for v in [3,5,6,12,21,24,35,2840,2841,27720]])
# §2 bound: 4(2N+1/N)/(3N-4) <= 3-1/N  iff N>=15
for N in (14,15,16):
    print(N, F(4)*(2*N+F(1,N))/(3*N-4) <= 3-F(1,N))
