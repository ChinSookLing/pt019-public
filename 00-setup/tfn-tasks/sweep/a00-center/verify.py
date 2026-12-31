"""PT-019 CENTER. Exact checks of the named inputs only. Python stdlib."""
from fractions import Fraction as F
from itertools import combinations, permutations
from math import gcd

def distance(t):
    return min(t%1, -t%1)

def radius(V, A):
    return max(F(abs(w*a-v*b),v+w) for (v,a),(w,b) in combinations(zip(V,A),2))

def phases(V,t):
    return tuple(v*t%1 for v in V)

def margin(V,t):
    return min(map(distance,phases(V,t)))

def cells(V,m):
    # Every component starts at a lower endpoint because 0 fails.
    assert min(V)>0 and m>=2
    starts={F(m*k+1,m*v) for v in set(V) for k in range(v)}
    for u in sorted(starts):
        if margin(V,u)<F(1,m):continue
        n=tuple(int(v*u) for v in V)
        right=min(F(m*(j+1)-1,m*v) for v,j in zip(V,n))
        assert u<=right and margin(V,right)>=F(1,m)
        yield u,right,n

def directions(V):
    # All classes with 0<r<1/2, modulo sign and integral multiples of V.
    cuts=sorted({F(0),F(1,2)}|{F(2*j+1,2*v) for v in V for j in range(v//2)})
    ans={}
    for low,high in zip(cuts,cuts[1:]):
        u=(low+high)/2
        A=tuple(int(u*v+F(1,2)) for v in V)
        r=radius(V,A)
        if r:ans[A]=r
    return ans

def positive_merges(V,A):
    ans=set()
    for (v,a),(w,b) in combinations(zip(V,A),2):
        d,c=v-w,b-a
        g=gcd(d,c)
        c,d=c//g,d//g
        if c*V[0]+d*A[0]<0:c,d=-c,-d
        if min(c*s+d*t for s,t in zip(V,A))>0:ans.add((c,d))
    return ans

def window(V,A,n):
    N=len(V)+1
    left,right=[],[]
    for i,j in permutations(range(len(V)),2):
        v,w=V[i],V[j]
        D=w*A[i]-v*A[j]
        num=w*(N*n[i]+1)-v*(N*n[j]+N-1)
        if not D:
            assert num<=0
        else:
            (left if D>0 else right).append((F(num,N*D),v,w))
    return max(left),min(right)

def directed(V,A,c,d,u):
    N=len(V)+1
    Z=tuple(c*v+d*a for v,a in zip(V,A))
    assert 0 not in Z and len(set(map(abs,Z)))<len(V)
    assert margin(Z,u)>=F(1,N-1)
    h=phases(Z,u)
    n=tuple(z*u//1 for z in Z)
    L,R=window(V,A,n)
    pp,pn=[],[]
    for i,j in permutations(range(len(V)),2):
        v,w=V[i],V[j]
        D=w*A[i]-v*A[j]
        U=w*(h[i]-F(1,N))+v*(1-F(1,N)-h[j])
        if D:(pp if D>0 else pn).append(U/abs(D))
    assert (L[0],R[0])==(d*u-min(pp),d*u+min(pn))
    assert L[0]<d*u<R[0]
    return L,R

def lift(V,A,c,d,u,b,t):
    L,R=directed(V,A,c,d,u)
    assert L[0]<=b<=R[0]
    N=len(V)+1
    for v,a in zip(V,A):
        h=(c*v+d*a)*u%1
        z=h+v*(t-c*u)-a*(d*u-b)
        assert F(1,N)<=z<=1-F(1,N) and z==v*t%1

def test32():
    V=tuple(range(1,30))+(31,90)
    A=(0,)*30+(1,)
    assert {k:r for k,r in directions(V).items() if r<F(1,3)}=={A:F(31,121)}
    C=list(cells(V,32))
    assert [(u,v) for u,v,n in C]==[(F(i,32),F(i,32)) for i in range(1,32,2)]
    for u,_,n in C:
        assert sorted(v for v in V if distance(v*u)==F(1,32))==sorted([pow(u.numerator,-1,32),(-pow(u.numerator,-1,32))%32])
    cnt=0
    for c,d in sorted(positive_merges(V,A)):
        Z=tuple(c*v+d*a for v,a in zip(V,A))
        for u,end,n in cells(Z,31):
            L,R=directed(V,A,c,d,u)
            assert L[0]//1+1>R[0] and set(L[1:])!=set(R[1:])
            cnt+=1
    A2=tuple((v+1)//3 for v in V)
    assert radius(V,A2)==F(1,3)
    lift(V,A2,1,-1,F(10,217),0,F(1,32))
    print("N=32 tight points",len(C),"lambda1",radius(V,A),"positive merges",len(positive_merges(V,A)),"blocked components",cnt,"lift at 1/3 OK")

def test8():
    V=(1,2,3,5,6,7,8)
    A=(0,1,1,2,2,2,3)
    W=directions(V)
    assert len(W)==13 and {a:r for a,r in W.items() if r<F(3,8)}=={A:F(1,3)}
    assert positive_merges(V,A)=={(1,-1)}
    Z=tuple(v-a for v,a in zip(V,A))
    C=list(cells(Z,7))
    assert len(C)==6 and sum(u==v for u,v,n in C)==4
    for u,end,n in C:
        L,R=directed(V,A,1,-1,u)
        assert -1<L[0]<R[0]<0 and set(L[1:])!=set(R[1:])
        for y in [end,(u+end)/2]:assert directed(V,A,1,-1,y)==(L,R)
        print("N=8",u,end,"n",''.join(map(str,n)),"L",L[0],L[1:],"R",R[0],R[1:])
    assert margin(V,F(147,640))==F(19,128)>F(1,7)
    A2=(0,0,0,1,1,1,1)
    assert radius(V,A2)==F(3,8)
    lift(V,A2,1,-4,F(1,7),-1,F(9,40))
    print("positive first radius 3/8 OK")
    lift(V,A,1,-4,F(1,7),-1,F(17,64))
    print("signed alternative at 1/3 OK")

def test_odd():
    V=(1,5,100)
    t=F(61,200)
    A=tuple(2*(v*t//1)+1 for v in V)
    assert A==(1,3,61)
    assert positive_merges(V,A)=={(-1,2)}
    assert radius(V,A)<=F(1,2)
    lift(V,A,-60,99,F(1,2),49,t-30)
    print("odd centered example",V,A,"radius",radius(V,A),"signed half OK")
if __name__=='__main__':
    test32()
    test8()
    test_odd()
