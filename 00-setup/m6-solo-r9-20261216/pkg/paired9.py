"""Exact search for a compatible child anchor s and parent time t.
Only the specified symmetric-margin gate is decided. R1 rational branch and bound."""
from transfer import F,good,norm,demand,lift
from decide import search,fresh
from check_no import verify
from math import lcm

def matrix(B,w):
    n=len(B); N=n+2
    assert n>=2 and w>0 and all(u>0 for u in B)
    D=2*N*(N-1)*lcm(*B,w)
    # z=(D*s,D*t, f_i=child winding, h_i=parent winding, g=extra winding)
    rows=[];rhs=[];dim=2*n+3
    def band(pairs,lo,hi):
        a=[0]*dim
        for j,x in pairs:a[j]+=x
        rows.extend((tuple(2*x for x in a),tuple(-2*x for x in a)))
        rhs.extend((2*hi+1,1-2*lo))
    band([(0,1)],0,D);band([(1,1)],0,D)
    y=D//N;x=D//(N-1)
    for i,u in enumerate(B):
        f=2+i;h=2+n+i
        band([(0,u),(f,-D)],x,D-x)
        band([(1,u),(h,-D)],y,D-y)
        band([(0,2*u),(1,-u),(f,-2*D),(h,D)],y,D-y)
    band([(1,w),(-1,-D)],y,D-y)
    return D,tuple(rows),tuple(rhs)

def select(B,w):
    B=tuple(map(abs,B));w=abs(w);N=len(B)+2
    D,A,b=matrix(B,w)
    stats=fresh()
    z,cert=search(A,b,stats)
    if z is None:
        verify(A,b,cert)
        return None,stats
    assert all(sum(x*y for x,y in zip(row,z))<=c for row,c in zip(A,b))
    s=F(z[0],D);t=F(z[1],D)
    assert good(B,s,N-1) and good(B+(w,),t,N)
    assert all(norm(u*(t-s))<=norm(u*s)-F(1,N) for u in B)
    return (s,t),stats

if __name__=='__main__':
    for B,w in [((2,3,4),1),((5,11,12),1),((1,2,3),4),((1,3,4,5),9),((1,3,4,9),5)]:
        print(B,w,select(B,w),flush=True)
