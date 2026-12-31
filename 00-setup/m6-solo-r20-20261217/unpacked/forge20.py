"""R19 unchanged as first branch; R20 exact compatibility on miss."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys
from gate20 import solve,safe
from cert20 import verify
sys.path.insert(0,str(Path(__file__).resolve().parent/'r19base'))
from forge19 import forge as old
from forge19 import normalized

def models(V):
    u=min(V)
    return (tuple((2*v+u)//(2*u) for v in V),tuple(2*(v//(2*u))+1 for v in V))
def odd(V):
    # Force child s=1/2 at the odd template. No LP is used here.
    u=min(V);J=[v//(2*u) for v in V]
    n=len(V)+1
    l=max(F(n*j+1,n*v) for v,j in zip(V,J))
    r=min(F(n*j+n-1,n*v) for v,j in zip(V,J))
    return l if l<=r else None

def forge(V):
    V=tuple(V);g,U=normalized(V)
    t,_=old(U);extra={}
    if t is not None:branch='R19'
    else:
        A,O=models(U)
        t=odd(U);branch='odd-half'
        if t is None:
            branch='OPEN'
            for name,B in [('round',A),('odd',O)]:
                if B==U or (name=='odd' and B==A):continue
                extra[name]=res=solve(U,B)
                assert verify(U,B,None,res)
                if 't' in res:
                    t=res['t'];branch=name
                    break
    if t is not None:
        t=t/g
        assert safe(V,t,len(V)+1)
    return t,branch,extra

