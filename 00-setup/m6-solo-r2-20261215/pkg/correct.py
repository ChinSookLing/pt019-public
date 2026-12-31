"""Optimize a common real time shift for specified integer lifts."""
from multi import *
def repair(u,steps,p,s):
    C,w=compress(u,[m for a,m in steps])
    R=F(1,len(u)+1-len(steps))-F(1,len(u)+1)
    check(accept(w,s,1,len(u)+1-len(steps)))
    t0=s*C[0]+sum((s*b-j)*a for b,j,(a,m) in zip(C[1:],p,steps,strict=True))
    e=[sum((s*b-j)*(a*v-m[i]) for b,j,(a,m) in zip(C[1:],p,steps,strict=True)) for i,v in enumerate(u)]
    lo=max((-R-z)/v for z,v in zip(e,u))
    hi=min((R-z)/v for z,v in zip(e,u))
    if lo>hi:return t0%1,None
    t=(t0+lo)%1
    check(accept(u,t,1,len(u)+1))
    return t0%1,t
if __name__=='__main__':
    u=(1,2,3)
    st=[(F(2,3),(1,1,2)),(F(4,5),(1,2,2))]
    t0,t=repair(u,st,[1,1],F(1,2))
    print(u,t0,t)
    assert t0==F(23,30) and t==F(3,4)
