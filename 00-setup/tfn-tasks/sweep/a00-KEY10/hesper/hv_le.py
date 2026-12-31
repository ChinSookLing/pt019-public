import random
from math import gcd
random.seed(7)
mm=0;eq=0
for _ in range(20000):
    N=random.randint(2,12);g=random.randint(1,40);d=N*random.randint(1,5);a=random.randint(1,d-1);v=random.randint(1,200);j=random.randint(0,g-1)
    D=g*d;A=a+d*j;rr=(A*v)%D;fold=min(rr,D-rr);direct=N*fold<D
    h=gcd(v,g);p=g//h;T=N*d*h;AA=N*v*a+D-1
    le=T*((AA//T+j*(v//h))%p)+(AA%T)<=2*D-1
    if N*fold==D: eq+=1
    if le!=direct: mm+=1
print("g2) same test with '<=' instead of '<': equality cases",eq,"mismatches",mm)
