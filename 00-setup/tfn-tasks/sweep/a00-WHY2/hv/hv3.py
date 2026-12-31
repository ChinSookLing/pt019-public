import random
from math import gcd
def F(t,m,c,d): return sum((c*i+d)//m for i in range(t))
def veto(N,w,a,D): r=a*w%D; return N*min(r,D-r)<D
random.seed(5); tot=bad=0
for it in range(3000):
    N=random.randint(3,12); g=random.randint(2,30); D=random.randint(2,40); a=random.randint(1,D-1)
    w=random.randint(1,400); h=gcd(w,g); p=g//h; u=w//h
    S=N*D; C=2*D*p-1; q,c=divmod(C,S); t=random.randint(1,3*p)
    batch=h*(q*t+F(t,S,N*u,D*p-1)-F(t,S,N*u,D*p-1-c))
    # brute over first t*h layers? paper: first t core numerators -> count over j blocks; compare with direct count over j in [0,t*h) using r formula per block
    brute=0
    for x in range(t):
        Z=(N*u*x+D*p-1)%S
        brute+= h*(1 if Z<C else 0) if C<=S else h*(q+(1 if Z<c else 0))
    tot+=1
    if batch!=brute: bad+=1
print(f'§3 batch formula h(qt+F-F) vs per-step count: {tot} cases, mismatches {bad}')
