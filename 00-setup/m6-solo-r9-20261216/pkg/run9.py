"""Single-guard entry point. R8 is used for smaller instances only."""
from transfer import good,guard,F,norm,demand,lift
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/"r8src"))
import merge8

def first(V):
    if not V or any(type(x) is not int or not x for x in V):raise ValueError("inputs")
    W=tuple(sorted(map(abs,V)));N=len(W)+1
    if N<=3:return merge8.solve(W)[0],None
    for j,w in enumerate(W):
        B=W[:j]+W[j+1:]
        out=merge8.solve(B)
        if out is None:continue
        s,_=out
        # Fixed shifts are shortcuts. The exact query does not depend on them.
        _,_,_,d,z=demand(B,w,s)
        for x in (F(0),F(1,N+1)):
            if norm(w*x)>=z and all(norm(u*x)<=r for u,r in zip(B,d)):
                t=lift(B,w,s,x)
                return t,(w,s,x)
        t,x,stats=guard(B,w,s)
        if t is not None:return t,(w,s,x)
    return None,None
if __name__=="__main__":
    for V in ((1,5,11,12),(1,2,3,4),(-2,10,22,-24),(1,1,-5),(1,),(2,3)):
        t,path=first(V)
        print(V,t,path)
        if V==(1,2,3,4):
            assert t is None and good(V,F(1,5),5)
            for w in V:
                B=tuple(x for x in V if x!=w)
                s=merge8.solve(B)[0]
                assert guard(B,w,s)[0] is None
                print("miss",w,s,demand(B,w,s)[3:])
            assert lift((2,3,4),1,F(3,16),F(1,80))==F(1,5)
            print("reselected",F(3,16),"+",F(1,80),"=",F(1,5))
        else:assert t is not None and good(V,t,len(V)+1)
