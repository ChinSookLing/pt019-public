"""Explicit odd zero sums when the reduced core is contained in 1,...,N-1."""
from math import gcd
from fractions import Fraction as F
from lifts import odd_relation,safe,split

def pair(i,z):
    assert z%2==0
    a=next(t for t in range(i) if gcd(t,i)==gcd(z-t,i)==1)
    return [a,(z-a)%i]
def high(N,i):
    if i%2:return [F(1,i),F(1,i),F(-2,i)],'odd hole'
    if N<10:return None
    u=gcd(i,N)
    if (i//u+N//u)%2:
        D,d=(i,N) if (i//u)%2==0 else (N,i)
        return [F(a,D) for a in pair(D,D//u)]+[F(a,d) for a in [1]+pair(d,-d//u-1)],'unit'
    g=u;L=2*((N-2)//4)
    assert gcd(i,2*N)==g and g%2==0 and N>=10
    k=next(a for a in range(1,2*N) if gcd(a,N)==1 and (i*a-g)%(2*N)==0)
    U=[1]*(L-2)+pair(i,(k*i-g)//N-(L-2))
    H=[F(N-i,i-1)]*(L-2)+[F(N-i,N-1)]*2
    assert sum(H)>=g
    R=F(g)
    S=[]
    for a,h in zip(U,H):
        c=min(R,h);R-=c
        S.append(F(a,i)+c/(N*i))
    assert not R
    return S+[F(-k,N)],'high'
def terms(N,holes):
    assert N>=6
    if N%2: return [F(1,N),F(1,N),F(-2,N)],'odd'
    for i in holes:
        assert 0<i<N
        g=gcd(i,2*N)
        d=2*N//g
        if 2*i>=N:
            H=high(N,i)
            if H:return H
            continue
        elif d>=9:L=2*g
        elif d==7:L=3*g//2
        elif d==8 and g>=3:L=2*g-2
        else:continue
        assert L%2==0 and 2*(L+1)<=N
        assert 2*i>=N or F(g,L)>=F(1,2)
        assert F(g,L)<=F(N-i,N),(N,i,g,L)
        k=next(a for a in range(1,2*N) if gcd(a,N)==1 and (i*a-g)%(2*N)==0)
        U=pair(i,(k*i-g)//N)+[1,-1]*(L//2-1)
        s=[F(a,i)+F(g,L*N*i) for a in U]+[F(-k,N)]
        return s,'hole'
    if N<10:
        if N==6 and set(holes)=={2,4}:return [F(1,6),F(5,18),F(5,9)],'small'
        if N==8 and set(holes)=={2,6}:return [F(7,40),F(3,8),F(9,20)],'small'
        assert N==8 and 4 in holes
        return [F(1,8),F(1,8),F(3,4)],'small'
    assert N%30==0 and set(holes)=={N//3,2*N//5}
    i,j=N//3,2*N//5
    s=[F(a,i)+c/(N*i) for a,c in zip([1]+pair(i,4),[F(2,3),F(2,3),F(-1,2)])]
    s+=[F(a,j)-F(1,2*N*j) for a in pair(j,-6)]
    return s,'paired'
def solve(V):
    N=len(V)+1;X,Y=split(V,2)
    if N<6 or len(Y)!=2:return
    g=gcd(*X);Z={x//g for x in X}
    if max(Z)>=N:return
    A,mode=terms(N,sorted(set(range(1,N))-Z))
    assert sum(A)%1==0
    B=[a/g for a in A]
    B[0]-=sum(B)
    t=odd_relation(V,B)
    assert t and safe(V,t,N)
    return mode,t
if __name__=='__main__':
    from collections import Counter
    from itertools import combinations
    C=Counter();mx=0
    for N in range(6,101):
        for i,j in combinations(range(1,N),2):
            S,mode=terms(N,(i,j))
            assert sum(S)%1==0 and len(S)%2==1 and 2*len(S)<=N
            # Same core points can be repeated many times. Check the largest relevant set.
            Z=[x for x in range(1,N) if x not in (i,j)]
            assert all(safe(Z,s,N) for s in set(S))
            C[mode]+=1;mx=max(mx,len(S))
    print('pairs 6..100 (arithmetic)',C,sum(C.values()),'longest used',mx)
    # fully check every pair of holes through 42 and two lifts, with a nontrivial core scale
    n=0
    for N in range(6,43):
        for i,j in combinations(range(1,N),2):
            V=[2*37*x for x in range(1,N) if x not in (i,j)]+[10**100+1,10**101+3]
            mode,t=solve(V)
            assert safe(V,t,N)
            n+=1
    print('full scaled witness checks 6..42',n)
    for N,i,j in [(8,2,3),(12,2,3),(30,10,12),(60,12,20)]:
        A,m=terms(N,[i,j]);V=[2*x for x in range(1,N) if x not in (i,j)]+[1,3]
        print('N,holes,rule,terms',N,i,j,m,[str(a) for a in A], 't',solve(V)[1])
