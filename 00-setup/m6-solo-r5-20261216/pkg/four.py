from fractions import Fraction as F
from math import gcd
from styles import slides
from itertools import combinations
from collections import Counter

def four(V):
    a,b,c=V; g=gcd(a,b); A=a//g; B=b//g; S=A+B
    if B>A+1:
        k=(S//2*pow(A,-1,S))%S
        return 2,'wide',F(k,g*S)
    if c<=3*a:return 2,'left',F(1,4*a)
    if A>=2 or 2*c>=8*a:return 2,'wide0',F(1,g*S)
    if 3*c>=10*a:return 2,'right',F(5,4*c)
    num=c-3*a
    j=max(0,(10*a-3*c-4*num+8*num-1)//(8*num))
    k=3*j+2
    return 0,'switch',F(4*k+1,4*c)

def audit():
    result=Counter()
    # The exact R4 control only needs to be run on residue classes where
    # the algorithm cannot rely on the width guarantee.
    for a,b,c in combinations(range(1,71),3):
        V=(a,b,c);j,kind,t=four(V)
        if kind in ('wide','wide0'):
            x,y=V[:2]
            f=int(x*t);h=int(y*t)
            assert min(t*x-f,f+1-t*x,t*y-h,h+1-t*y)>=F(1,3)
            L=max(F(4*f+1,4*x),F(4*h+1,4*y))
            R=min(F(4*f+3,4*x),F(4*h+3,4*y))
            assert R-L>=F(1,2*c)
            if min(c*L%1,-c*L%1)>=F(1,4):t=L
            else:t=F(4*int(c*L+F(1,2))+1,4*c)
        else:
            q=max(slides(V,j),key=lambda z:(z[3]-z[2],-z[2]))
            assert q[2]<=t<=q[3] and q[4]
        if kind=='switch':
            assert not max(slides(V,2),key=lambda z:(z[3]-z[2],-z[2]))[4]
        assert 0<t<1 and all(min(t*x%1,-t*x%1)>=F(1,4) for x in V),(V,j,kind,t)
        result[kind]+=1
    print('N4',sum(result.values()),sorted(result.items()))
    for a in [4,8,12,10**100]:
        V=(a,2*a,3*a+1)
        j,kind,t=four(V)
        assert all(min(t*x%1,-t*x%1)>=F(1,4) for x in V),(V,j,kind,t)
        print('switch',a,t)
if __name__=='__main__':audit()
