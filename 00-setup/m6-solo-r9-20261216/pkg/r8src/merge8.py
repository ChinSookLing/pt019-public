"""R8 §6.1. Exact two-block lift and a finite, partial selector.
No D-sized arrays and no loops over all g translations.
"""
from math import gcd,lcm,ceil,floor
from selector8 import valid,bounded,shrink,F

def join(A,tA,B,tB):
    """Keep A in its present safe windows. Translate B by integer multiples of 1/g."""
    assert A and B and valid(A,tA) and valid(B,tB)
    N=len(A)+len(B)+1
    g=gcd(*B)
    intervals=[(abs(x),floor(abs(x)*tA)) for x in A]
    left=max(F(N*f+1,N*x) for x,f in intervals)
    right=min(F(N*f+N-1,N*x) for x,f in intervals)
    assert 0<left<=tA<=right<1
    s=tB*g%1
    assert 0<s<1
    for z in (s,1-s):
        j=ceil(g*left-z)
        t=(j+z)/g
        if t<=right:
            assert left<=t and valid(tuple(A)+tuple(B),t)
            return t
    assert (right-left)*g<max(2*s%1,1-(2*s%1))
    return None

def window(A,t,N):
    rows=[(abs(x),floor(abs(x)*t)) for x in A]
    lo=max(F(N*f+1,N*x) for x,f in rows)
    hi=min(F(N*f+N-1,N*x) for x,f in rows)
    assert 0<lo<=t<=hi<1
    return lo,hi

def merge(A,tA,B,tB):
    """Exact for overlaps of the two given windows, shifts by group periods and reflection."""
    assert A and B and valid(A,tA) and valid(B,tB)
    N=len(A)+len(B)+1
    h=gcd(*A);g=gcd(*B);L=lcm(h,g)
    a,b=window(A,tA,N)
    c,d=window(B,tB,N)
    for e,f in ((c,d),(1-d,1-c)):
        z=ceil(L*(a-f))
        if z>L*(b-e):continue
        # k*(L/g) - j*(L/h) = z
        P=L//g;Q=L//h
        k=(z*pow(P,-1,Q))%Q if Q>1 else 0
        j=(k*P-z)//Q
        assert k*P-j*Q==z
        t=max(a+F(j,h),e+F(k,g))
        assert t<=min(b+F(j,h),f+F(k,g))
        t=t%1
        assert valid(tuple(A)+tuple(B),t)
        return t
    assert L*(b-a+d-c)<1
    return None

def solve(V,compression=True):
    """Only sorted consecutive blocks. One certificate per block.
    Returns (time, construction tree) or None for this selector's failure.
    """
    U=tuple(sorted(map(abs,V)))
    assert U and all(U)
    table={}
    for k in range(1,len(U)+1):
        for i in range(len(U)-k+1):
            j=i+k
            S=U[i:j]
            mode,t=bounded(S)
            if t is None:
                # Direct inexpensive tests work even for a block with large speeds.
                g=gcd(*S)
                for d in [2*(k+1),*range(k+1,1,-1)]:
                    if valid(S,F(1,d*g)):
                        t,mode=F(1,d*g),'direct-wide'
                        break
            if t is None and compression:
                ar=shrink(S)
                if ar:t,mode=ar[0],'compress'
            if t is not None:
                table[i,j]=(t,(mode,i,j))
                continue
            for h in range(i+1,j):
                if (i,h) not in table or (h,j) not in table:continue
                a,p=table[i,h]
                b,q=table[h,j]
                t=merge(U[i:h],a,U[h:j],b)
                if t is not None:
                    table[i,j]=(t,(h,p,q))
                    break
    ans=table.get((0,len(U)))
    if ans:assert valid(V,ans[0])
    return ans
