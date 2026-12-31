"""Second finite-leaf check. Scale all closed intervals to one integer grid.
No use of the fractional interval routines or feasible-record routines."""
from math import lcm
def direct(P,B):
    m=len(P)+1
    N=m+1
    T=N*m*lcm(*P,B)
    def valid(v,x,n):
        z=v*x%T
        return min(z,T-z)>=T//n
    # A left endpoint witnesses each nonempty beta record.
    for u in P:
        for j in range(u):
            x=(j*T+T//m)//u
            if not all(valid(v,x,m) for v in P):continue
            p=[v*x//T for v in P]
            low=max((i*T+T//N)//v for v,i in zip(P,p))
            high=min(((i+1)*T-T//N)//v for v,i in zip(P,p))
            assert low<=x<=high
            if valid(B,low,N):return True
            # The next entry to B's safe arc, not a scan of times.
            k=(B*low+T//N)//T
            if low<=(k*T+T//N)//B<=high:return True
    return False
