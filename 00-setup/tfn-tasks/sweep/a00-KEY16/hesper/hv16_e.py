"""A03: e=h-1 case of step 1, counted over ALL k (not only k with middle rows safe)."""
from math import gcd
def safe(N,v,k,D):
    r=k*v%D; return N*min(r,D-r)>=D
for N in (6,8,10,12):
    h=N//2; tot=0; killed=0; small=0
    for q in [x for x in range(1,200) if gcd(x,N)==1][:25]:
        D=N*q
        for k in range(1,D):
            r0=k*N%D; rl=k*(N+2*q*(h-1))%D
            if r0==rl:
                tot+=1
                assert not safe(N,2*q,k,D); killed+=1
            # e<=h-2 coincidence r_i==r_{i+e} implies row 2qe fails
            for e in range(1,h-1):
                if k*N%D==k*(N+2*q*e)%D:
                    small+=1; assert not safe(N,2*q*e,k,D)
    print(f"N={N}: e=h-1 coincidences r_0=r_(h-1) over all k: {tot}, all fail row 2q ({killed}); e<=h-2 coincidences {small}, all fail row 2qe")
