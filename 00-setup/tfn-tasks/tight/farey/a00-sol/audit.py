"""A00, PT-019. Exact certificates, Python >=3.9. Runs offline."""
from fractions import Fraction as F
from math import gcd, lcm

if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def folded(V,t):
    a,q=t.numerator,t.denominator
    return [min(a*v%q,(-a*v)%q) for v in V]


def check(n,V,t,strict=False):
    assert 0<t<1
    z=n*min(folded(V,t))-t.denominator
    assert z>0 if strict else z>=0
    return z


def units(n):
    return {a for a in range(n) if gcd(a,n)==1}


def setup(n,V):
    assert len(V)==len(set(V))==n-1 and gcd(*V)==1 and min(V)==1
    assert max(V)>max(2*n,(n-1)*min(V))
    D=set(range(1,n))-set(V)
    m={b:min(v//b for v in V if v%b==0) for b in range(1,n+1)}
    U={b for b in D if m[b]*(n-b)>=n}
    assert 0<len(U)<len(D)
    return D,m,U


def make(n):
    assert n>=15 and n%12==3
    Y=lcm(*range(1,2*n+1))
    C=3*(n+1)//4
    V=[Y]
    for c in range(1,n):
        if c==3:
            continue
        m=4 if c==C else (2 if 2*c>n and c%3 else 1)
        assert m*(n-c)<n
        V.append(m*c)
    return sorted(V)


def countbound(n,V,C):
    M={v for v in V if v%n==0}
    Y=min(M)
    A=units(n)-{v%n for v in V}
    cost=0
    bad=set()
    for v in V:
        if v in M: continue
        g=gcd(v,n)
        rset=range(max(2,v//Y),(C*v+Y-1)//Y+1)
        for r in rset:
            x={b for b in units(n) if (r*b-v)%n==0}
            size=(len(units(n))//len(units(n//g))) if gcd(r,n)==g else 0
            assert len(x)==size
            cost+=size
            bad.update(x)
    return A,cost,A-bad


def sol_audit():
    cases=[[8,35,40,45],[1,8,15,63]]
    for n,s in [(12,1),(14,1),(20,3)]:
        B=lcm(*range(1,2*n+1))*s
        cases.append(sorted((set(range(1,n))-{1,n-4,n-2})|{2*(n-4),2*(n-2),B}))
    for V in cases:
        n=len(V)+1
        Y=min(v for v in V if v%n==0)
        labels=units(n)
        for v in V:
            if v%n==0:
                continue
            g=gcd(v,n)
            md=n//g
            cap=sum(g*u<=(v+Y-1)//Y for u in units(md))*len(labels)//len(units(md))
            bad=0
            for b in labels:
                j=pow(b,-1,n)
                R=v*j%n
                bad+=v>(R-1)*Y
                t=F(j*Y-1,n*Y)
                # Exact two-residue formula including wraps
                assert (n*folded([v],t)[0]<t.denominator)==(R in (v//Y%n,(v//Y+1)%n))
            assert cap==bad
    check(5,cases[0],F(34,175))
    check(5,cases[1],F(7,25))
    assert countbound(5,cases[1],1)==({2,4},1,{4})
    check(5,cases[1],F(59,75))
    print("Sol boundary: A={2,4}, cost 1, b=4, 59/75 folded",folded(cases[1],F(59,75)))
    for V in cases[2:]:
        check(len(V)+1,V,F(V[-1]-1,(len(V)+1)*V[-1]))
    print("Sol examples, single-row capacity, wrapped test: OK")


def onechain(n,V,h,verbose=False):
    # For a/b = h/3, oriented right edge has next numerator q.
    d=n-h
    q=(h*d+1)//3
    assert 3*q-h*d==1 and d+3>=n
    ys=([6]+list(range(2*n-4,n+4,-6))+[3*n+3,2*d] if h==1 else
        [6]+list(range(2*n-2,n,-6))+[2*d])
    s=[0]+[1]*(len(ys)-2)+[2]
    if h==1:
        s[-2]=3
    bands=[]
    for idx,(y,u) in enumerate(zip(ys,s)):
        assert y in V and (y-u*d)%3==0
        r=(y-u*d)//3
        assert r>=0 and (idx in (0,len(ys)-1) or r>0)
        k=r*h+u*q
        assert u==3*k-y*h
        lo,hi=F(n*k-1,n*y),F(n*k+1,n*y)
        bands.append((y,k,r,u,lo,hi))
    assert bands[0][4]<F(h,3)<bands[0][5]
    assert bands[-1][4]<F(q,d)<bands[-1][5]
    slacks=[]
    for (y,k,r,u,l,w),(v,j,a,b,m,z) in zip(bands,bands[1:]):
        J=r*b-u*a
        assert J==y*j-v*k>0 and J%gcd(y,v)==0
        assert abs(y-v)<n*J<y+v and l<m<w<z
        slacks.append(y+v-n*J)
    assert sum(F(y*j-v*k,y*v) for (y,k,*_),(v,j,*_) in zip(bands,bands[1:]))==F(1,3*d)
    assert all(y!=max(V) for y in ys)
    if verbose:
        print("edge",F(h,3),F(q,d),"bands (y,k,r,s)",[a[:4] for a in bands],"slacks",slacks)
    return len(ys),min(slacks)


def prefix(n,V,C):
    D,m,U=setup(n,V)
    M={v for v in V if v%n==0}
    Y=min(M)
    own={c:c*m[c] for c in D-U}
    assert len(set(own.values()))==len(own)
    E={v for v in V if v>=n and v not in M and v not in set(own.values())}
    assert len(E)==len(U)-len(M)
    P=D&units(n)
    assert P and C*(n-1)<=Y
    labels=P-{v%n for v in own.values()}
    assert len(labels)>=max(1,len(U&units(n))) and max(P) in labels
    assert all(C*v<=Y for v in V if v not in M)
    assert len(labels)>len(E)
    remain=labels-{v%n for v in E}
    assert all(b not in {v%n for v in V} for b in remain)
    f=sum(C*v>(n-1)*Y for v in M)
    assert 2*C*f <= (C-1)*n and C>1
    return sorted(remain),f


def run(n):
    V=make(n)
    Y=V[-1]
    D,m,U=setup(n,V)
    assert len(D)==4*((n-3)//12)+3
    assert U=={3} and m[3]==m[n-1]==m[n-2]==2
    assert all(Y%q==0 for q in range(1,2*n+1))
    assert all(n*min(folded(V,F(6*n*j+1,6*n)))<6*n for j in (1,2))
    if n==15:
        print("N=15 V",V,"D",sorted(D),"U",sorted(U))
        assert all(n*min(folded(V,F(a,q)))<q for q in range(2,31) for a in units(q))
        t=F(3,37)
        assert F(1,13)<t<F(1,12) and 13*1-12*1==1
        check(n,V,t,True)
        print("3/37 folded",folded(V,t))
    stats=[onechain(n,V,h,n==15) for h in [1,2]]
    b=(n+1)//2
    assert b in D-U and 2*b%n==1
    assert b not in {v%n for v in V}
    assert min(2*y%n for y in V[:-1])>=2
    a=F(2*Y-2,n*Y)
    assert F(1,b)<a<F(1,n-b) and b-(n-b)==1
    check(n,V,a,True)
    labels,f=prefix(n,V,2)
    assert b in labels
    assert countbound(n,V,2)==(set(labels),0,set(labels))
    if n==15:
        print("shift",a,"unused unit residues",labels,"fast multiples",f)
        R=sorted((set(V)-{4})|{n*Y})
        labels,f=prefix(n,R,2)
        assert b in labels and f==1
        assert all(n*min(folded(R,F(j*Y-1,n*Y)))<F(j*Y-1,n*Y).denominator for j in units(n))
        alt=F(4*Y-3,2*n*Y)
        check(n,R,alt,True)
        print("extra multiple",n*Y,"z=3/2",alt,"fast multiples",f)
    return stats


if __name__=='__main__':
    sol_audit()
    for k in range(1,51):
        n=12*k+3
        a=run(n)
        if k in (1,2,3,10,50):
            print("N",n,"(chain size, least overlap numerator)",a)
    print("50 constructed members checked, N = 15,27,...,603. TEST only.")
