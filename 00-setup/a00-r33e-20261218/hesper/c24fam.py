from fractions import Fraction as F
import random
def ok(V,t,N):
    return all(N*min((t*v)%1,1-(t*v)%1)>=1 for v in V)
bad=0;n=0
ps=[12*l for l in range(1,400)]+[12*random.randrange(1,10**40) for _ in range(200)]
for p in ps:
    A,B,C=115*p+1,115*p+2,120*p
    U=(p,5*p,A,B,C); V=(6*p,30*p,6*A,6*B,1,3*C+1,2)
    s=F(61,240*p); t=F(240*p+61,1440*p); assert t==(1+s)/6
    n+=1
    if not(ok(U,s,6) and ok(V,t,8)): bad+=1;print("FAIL",p)
print("family p checked",n,"fail",bad)
# p=12 margins against Astra
p=12;V=(72,360,8286,8292,1,4321,2);a,D=2941,17280
print([ (a*v)%D for v in V],[8*min((a*v)%D,D-(a*v)%D)-D for v in V])
print("R32 t=5/14 vs new t", ok(V,F(5,14),8), ok(V,F(a,D),8))
