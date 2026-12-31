"""Exact finite checks only. No dependency on earlier solvers."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd
def ceildiv(a,b):
    return -(-a//b)
def margin(N,V,t):
    a,D=t.numerator,t.denominator
    return [N*min(a*v%D,-a*v%D)-D for v in V]
def ok(N,V,t):
    return 0<t<1 and min(margin(N,V,t))>=0
def cap(N,b):
    return b*((N-1)//(N-2*b))
def main():
    assert __debug__
    count=0
    for N in range(3,81):
        for b in range(1,(N-1)//2+1):
            upper=(N*b-1)//(N-2*b)
            m=max(i for i in range(1,upper+1) if b*ceildiv(2*i,N)>=i)
            assert cap(N,b)==m
            count+=1
    print('capacity finite checks',count)
    # Abstract orders only. Each g_i divides d and equals gcd(d,v_i).
    for b in (1,2,3):
        M=1
        for j in range(1,b+1):M*=cap(8,j)
        keep={}
        for d in range(2,M+1):
            for gs in combinations_with_replacement([g for g in range(1,d+1) if d%g==0],b):
                if gcd(d,*gs)!=1:continue
                if b==3 and (max(gs)>2 or gs.count(2)>1):continue
                if b==2 and max(gs)>1:continue
                votes=sum(g*ceildiv(2*d,8*g) for g in gs if g<d)
                if votes>=d:keep.setdefault(d,[]).append(gs)
        print('b',b,'product',M,'profiles',keep)
        if b==3:assert list(keep)==[2,3,4,5,6,9,10]
    D2=0
    for V in ((2,),(-4,8,4),(-18,9,27,36,5,7,8)):
        g=gcd(*V)
        U=sorted({abs(v)//g for v in V})
        for D in range(2,40):
            for a in range(1,D):
                t=F(a,D)
                assert ok(len(V)+1,V,t)==ok(len(V)+1,U,g*t%1)
                D2+=1
    print('D2',D2)
    V=[9,18,27,36,5,7,8]
    assert all(any(v%d==0 for v in V) for d in range(2,9))
    s=F(1,6)
    assert ok(6,[1,2,3,4,5],s)
    C=[(s+k)/9 for k in range(9)]
    B=[[k for k,t in enumerate(C) if not ok(8,[v],t)] for v in V[4:]]
    assert len(B[0])<=2 and sum(map(len,B))<=8
    t=next(t for t in C if ok(8,V,t))
    print('N8',V,'veto',B,'first',t,'margin',margin(8,V,t))
    tests=0
    for d in range(6,46,3):
        N=d-1
        for D in range(2,20):
            for a in range(1,D):
                s=F(a,D)
                for v in range(1,2*d):
                    if gcd(d,v)>1:continue
                    r=a*v%D
                    bad=sum(N*min((a*v+k*D)%(D*d),(-a*v-k*D)%(D*d))<D*d for k in range(d))
                    assert bad<=3 and (bad<=2 or N*min(r,D-r)<D)
                    tests+=1
    print('d=N+1 veto checks',tests)
if __name__=='__main__': main()
