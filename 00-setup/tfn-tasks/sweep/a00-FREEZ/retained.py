"""Recheck a retained core interval from its winding numbers, without scanning the grid."""
from free import check,forest,cost,pick
from fractions import Fraction as F
from math import lcm

def test(N,C,W,p,q):
    M=len(C)+1
    D=N*M*lcm(*C,*W)
    def window(d):
        a=max((p*v//q*d+1)*(D//(v*d)) for v in C)
        b=min((p*v//q*d+d-1)*(D//(v*d)) for v in C)
        return a,b
    l,h=window(M)
    assert l<=h and check(M,C,l,D)
    a,b=window(N)
    assert a<=l<=h<=b
    lines=forest(N,D,W)
    room=b-a+1-cost(D,lines,a,b+1)
    assert room>0
    x,depth=pick(a,b+1,lambda u,v:cost(D,lines,u,v))
    assert check(N,C+W,x,D)
    return F(l,D),F(a,D),F(b,D),room,F(x,D),depth

def run():
    r=test(6,[1,1995840,4989605,8981281],[9979200],3,13)
    print('Six. Retained core anchor, left, right, surplus, readout, depth',*r)
    for m in [30,210,420,630]:
        s=m//3
        t=test(m+2,list(range(1,m-1)),[m-1,m+1,4*m],s,m-1)
        assert t[0]==F(s,m-1) and t[1]==t[4]==F(s+1,m+2)
        assert t[3]==1
        print('Retained interval',m+2,*t)
if __name__=='__main__':run()
