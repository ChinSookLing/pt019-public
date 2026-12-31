"""Reverse calculation for all heights above the given retained rows C.
No assumption of a successful mother problem. Endpoints are exact.
"""
from fractions import Fraction as F
from math import floor,ceil,gcd
from itertools import combinations
from collections import Counter
from pathlib import Path
from verify import words,band,pb,good
def possible(C):
    """Every integer B>max C failing PB, using only ONE interval listing of C at beta."""
    N=len(C)+2; theta=F(1,N); M=C[-1]
    old=[band(C,p,N) for p in words(C,N-1)]
    assert old
    # order by smallest integer upper limit
    A=None
    for l,r in sorted(old,key=lambda I:I[1]-I[0],reverse=True):
        assert 0<l<r<1
        if A is None:
            U=2*theta/(r-l)
            A={B for k in range(floor((M+1)*r-theta)+1,ceil(U*l+theta))
               for B in range(max(M+1,floor((k-theta)/l)+1),ceil((k+theta)/r))}
        else:
            A={B for B in A if floor(B*r-theta)+1<B*l+theta}
        if not A:break
    return sorted(A)
def shortwords(C,limit=3):
    # Enumerate ALL oriented contacts of the requested form in C only.
    N=len(C)+2
    for i in C:
        for H in range(1,limit+1):
            for r in range(min(H,2)):
                S=N*H-r;j=S-i
                if j not in C or i==j:continue
                g=gcd(i,S)
                if H%g:continue
                a0=((H//g)*pow(i//g,-1,S//g))%(S//g)
                for a in range(a0,S,S//g):
                    if not (a and all(H<=v*a%S<=S-H for v in C)):continue
                    p=tuple(a*v//S for v in C)
                    assert i*(p[C.index(j)]+1)-j*p[C.index(i)]==H
                    yield p,(H,r,i,j,a,S)
def reverse(C,B,short=True):
    V=C+(B,); N=len(V)+1;m=N-1
    A=tuple((v+1)//3 for v in V); E=tuple(3*a-v for v,a in zip(V,A))
    assert any(E) and 0 in E
    candidates=shortwords(C) if short else ((p,None) for p in words(C,N))
    for p,tag in candidates:
        l,r=band(C,p,N)
        for k in range(ceil(B*l-1+F(1,N)),floor(B*r-F(1,N))+1):
            P=p+(k,)
            for i,j in combinations(range(m),2):
                de=E[i]-E[j]
                if not de:continue
                dv=V[i]-V[j]; da=A[i]-A[j]
                g=gcd(da,dv)*(1 if de<0 else -1)
                c,d=-da//g,dv//g
                assert 3*c+d>0
                if (P[j]-P[i])%g:continue
                Q=(P[j]-P[i])//g
                W=tuple(c*v+d*a for v,a in zip(V,A))
                if min(W)<=0:continue
                def ok(i,j):
                    D=A[i]*V[j]-V[i]*A[j]
                    return m*(W[i]*(P[j]+1)-W[j]*P[i]+Q*D)>=W[i]+W[j]
                if not all(ok(i,j) for i in range(m) for j in range(m)):continue
                K=(Q*pow(d,-1,abs(c)))%abs(c) if c else Q//d
                b=(d*K-Q)//c if c else 0
                assert d*K-c*b==Q
                n=tuple(x+K*v+b*a for v,a,x in zip(V,A,P))
                u,z=band(W,n,m); t,tr=band(V,P,N)
                assert u<=z and t<=tr
                shift=floor(u);u-=shift;b-=d*shift;t+=K-c*shift
                assert all(F(1,N)<=v*t+a*b-floor(w*u)<=1-F(1,N) for v,a,w in zip(V,A,W))
                if abs(d*u-b)>=1:continue
                return tag,(c,d,u,b,t)
def audit():
    L={tuple(map(int,line.split()[1:-1])) for line in Path('inputs.txt').read_text().splitlines()}
    print('distinct retained C',len(L),'by N',sorted(Counter(len(C)+2 for C in L).items()))
    count=Counter(); fails=[]
    for C in sorted(L,key=lambda v:(len(v),v)):
        for B in possible(C):
            V=C+(B,);assert not pb(V)
            if gcd(*V)!=1 or all(v%2 for v in V):
                count['out-of-scope']+=1;continue
            count['PB miss']+=1
            hit=reverse(C,B)
            if hit is None:
                fails.append((V,reverse(C,B,False)))
            else:
                count['short ok']+=1
                (H,r,i,j,a,S),(c,d,u,b,t)=hit
                count['H='+str(H)]+=1
                print('V',V,'H,r',H,r,'i,j',i,j,'a/S',a,S,'c,d,u,b,t',c,d,u,b,t)
    print(sorted(count.items()),'unresolved short',fails)
    for N in (32,62,212,422):
        C=(*range(1,N-2),N-1)
        U=possible(C)
        print('PB miss N',N,'h',N-2,U)
        assert all(reverse(C,B) is not None for B in U)
if __name__=='__main__':audit()

def verify_holes():
    # Named tests of the algebraic boundaries, not enumeration by population.
    cases=[(5,1),(5,2),(6,2),(9,4),(10,4),(14,6),(13,7),
           (12,6),(32,30),(32,31),(35,21),(42,24),(62,60),(61,47),
           (74,68),(122,120),(212,210),(422,420)]
    for N,h in cases:
        C=tuple(v for v in range(1,N) if v!=h)
        d=N-h
        if (N,h)==(6,2):want=[9]
        elif 2*h>N:
            q=next(z for z in range(d,h) if gcd(z,h)==1)
            want=[a*h for a in range(2,1+(q-1)//d)]
        else:want=[]
        got=possible(C)
        assert got==want,(N,h,want,got)
        for B in got:
            from verify import confirm
            confirm(C+(B,),1,-1,F(1,5) if (N,h)==(6,2) else F(3,2*N+2),0,F(1,N))
        print('hole check N,h,B',N,h,got)
if __name__=='__main__':verify_holes()
