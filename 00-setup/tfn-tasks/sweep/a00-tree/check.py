"""PT-019 SWEEP-TREE. Standard Python 3.9+, integer and rational checks."""
from math import gcd, lcm
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
if not __debug__:
    raise RuntimeError('assertions required')

def fold(a,K):
    return min(a%K,-a%K)

def units(n):
    return [j for j in range(n) if gcd(n,j)==1]

def tree(V,N,K,closed=False):
    U=units(K)
    A=[{j for j in U if N*fold(v*j,K)<K+int(closed)} for v in V]
    total=sum(map(len,A))
    union=set().union(*A)
    # Independent two-row CRT calculation for every edge.
    def reduced(v):
        n=K//gcd(v,K)
        return n,{j for j in units(n) if N*fold((v//gcd(v,K))*j,n)<n+int(closed)}
    rows=[reduced(v) for v in V]
    edges=[]
    for i,j in combinations(range(len(V)),2):
        n,S=rows[i]
        m,T=rows[j]
        g=gcd(n,m)
        count=sum((a-b)%g==0 for a in S for b in T)
        w=len(A[i]&A[j])
        assert count*len(U)==w*len(units(lcm(n,m)))
        edges.append((w,i,j))
    # Kruskal, plus a check of the excess at each grid point.
    parent=list(range(len(A)))
    def root(i):
        while i!=parent[i]:
            i=parent[i]
        return i
    use=[]
    for w,i,j in sorted(edges,reverse=True):
        x,y=root(i),root(j)
        if x!=y:
            parent[x]=y
            use.append((w,i,j))
    assert len(use)==len(A)-1
    W=sum(w for w,i,j in use)
    delta=[]
    for j in U:
        hits={i for i,T in enumerate(A) if j in T}
        left=len(hits)-sum(u in hits and v in hits for _,u,v in use)
        assert left>=int(bool(hits))
        delta.append(left-int(bool(hits)))
    assert total-W==len(union)+sum(delta)
    ans=(len(U),total,W,total-W,len(union))
    return ans,sorted(set(U)-union)

def fixed():
    V50=[392+i for i in range(1,49) if i!=7]+[7,19208]
    sets=[
        ([3,6,10,11,13,14,16,17,81],15,(8,10,4,6,6)),
        (V50,64,(32,48,22,26,26)),
        ([1,2,15,28,100,198,1001,2048,9000],17,(16,18,8,10,10)),
        ([3,6,64,65,67,68,70,71,567],15,(8,8,4,4,4)),
        ([1,30,130,131,133,134,136,137,1161],22,(10,18,10,8,8)),
        ([1,6,14,16,17,19,20,22,117],18,(6,6,4,2,2))]
    for V,K,expect in sets:
        N=len(V)+1
        vals,good=tree(V,N,K)
        assert (vals,good)==tree(V,N,K,True) and vals==expect
        assert vals[3]<vals[0]
        assert all(all(N*fold(j*v,K)>K for v in V) for j in good)
        print('table',N,K,vals,'strict',good)
    assert tree([1,12],6,11)[0][2]==2 and tree([1,2],6,11)[0][2]==0
    # Exact all-(9), all-(16) obstruction on SPLIT D.
    from split import table9,table16
    V=sets[-1][0]
    assert table9(V)==F(83,525)
    assert table16(V)==(1,2)

def families(N,p):
    m=N-1
    D=m//p
    assert N>=55 and m%2==1 and D*p==m
    assert m*(m-1)*N**2>=N**3
    assert 30*210<N**2
    for kap in [1,2]:
        # Test the signed, doubled residues, without expanding the LCM.
        ds=[2*i-m for i in range(1,m) if i!=D]
        assert all(max(abs(d),m*m)<N**2 for d in ds)
        ids=set(map(abs,ds))
        assert ids==set(range(1,m,2))
        triples=[(d,3*d) for d in range(1,18,2)]
        assert len(triples)==len({u for _,u in triples})==9
        assert all(i<j and i in ids and j in ids for i,j in triples)
        # Concrete algebraic test of the congruence at t divisible by 4.
        t=4*m*N**12
        K=2*kap*t+m
        rep={}
        for i in range(1,m):
            if i==D:continue
            v=kap*t+i
            d=abs(2*i-m)
            if d in rep: assert (rep[d]+v)%K==0
            rep[d]=v
        for i,j in triples: assert fold(3*rep[i],K)==fold(rep[j],K)
    a=F(2,N)+F(1,N**3)
    b=F(2,3*N)-F(1,N**3)
    bound=(N//2+1)*a-9*b
    assert bound<1
    P=4*m*N**12-1
    res={(i*P+m)%(3*P) for i in range(1,m+1) if i not in {D,2*D}}
    assert len(res)<=3 and all(gcd(v,3*P)<=3 for v in res)
    assert 4*a<1
    print('ARCS symbolic N',N,'bounds',bound,4*a)

def scale(i):
    return (26,49,36,36,49)[i%5]

def sizes(N):
    D=400*N*N
    R=2*(100*N*N*D*D)**2
    S=D*R
    Rp=2*(100*N*N*D*D*S)**2
    J=(S+1)*lcm(*range(1,max(50,N)+1))
    b=[scale(i)*(1+i*J) for i in range(1,N-2)]
    M=1000*N**4*S*S*max(b)
    A=M**4
    a=[scale(i)*(A+M*i+M**2*i*i+M**3*i**3) for i in range(1,N-2)]
    Z=100*M*A*Rp**2
    return D,R,S,Rp,J,b,M,A,a,Z

def rank_mod(rows,p=1000003):
    # A nonzero minor modulo the prime certifies a rank lower bound over Q.
    assert all(p%i for i in range(2,1001)) and p==1000003
    basis={}
    for r in rows:
        v={k:x%p for k,x in r.items() if x%p}
        while v:
            j=min(v)
            if j not in basis:
                s=pow(v[j],-1,p)
                basis[j]={k:(x*s)%p for k,x in v.items()}
                break
            f=v[j]
            for k,x in basis[j].items():
                a=(v.get(k,0)-f*x)%p
                if a:v[k]=a
                else:v.pop(k,None)
    return len(basis)

def oddrows(N,a,b):
    n=N-3
    rows=[]
    for d in (-9,-4,1,6,11):
        for i in range(5,n+1,5):
            if i-7*abs(d)<1 or i+7*abs(d)>n:continue
            r={i:1,i-7*d:1,i+7*d:1,i-6*d:-1,i+6*d:-1}
            assert len(r)==5 and sum(r.values())==1
            for w in a,b:assert sum(w[j-1]*c for j,c in r.items())==0
            rows.append(r)
    assert len(rows)==sum(max(0,(n-7*abs(d))//5-(7*abs(d))//5) for d in (-9,-4,1,6,11))
    assert len(rows)>=N-94
    assert rank_mod(rows)==len(rows)
    return len(rows)
    
def symbolic(N):
    D,R,S,Rp,J,b,M,A,a,Z=sizes(N)
    gamma=F(1,20*N)
    eps=F(1,40*N)
    assert F(1,2*D*gamma)==eps
    assert 2*(F(N-1,N*N)-gamma)-eps-F(1,100*N*N)>F(9,5*N)
    assert (F(2,N)+2*gamma+eps)**2+F(4,100*N*N)<F(5,N*N)
    assert (N-3)*(F(9,5*N)-N//8*F(5,N*N))>1
    assert 2*(2*D*100*N*N)**2<=R
    assert 2*((2*D)**2*25*N*N)**2<=R
    assert 2*(2*D*S*50*N*N)**2<=Rp
    assert 2*((2*D)**2*S*25*N*N)**2<=Rp
    assert all(gcd(i,j)<=49 for i,j in combinations([1]+b,2))
    assert all(B>S and B%5 in (1,4) for B in b)
    assert all(26*A<=z<50*A and z%5==0 for z in a)
    assert len(a)+2==N-1 and max(b)<Z
    assert all(y-x>N+2 for x,y in zip([1]+sorted(a),sorted(a)))
    assert 4*S*S*max(b)*4*49*N**3<M and 8*S*S*max(b)*max(a)<100*M*A
    assert (N-3)*2>=N and A>N and Rp**2>N**2
    assert max(a)+1<2*min(a)
    assert (N-3)*29>=28*N or N<87
    assert all(F(B%5,5)+F(B,5*Z)<1-F(1,N) for B in [1]+b)
    assert F(1,5)>F(1,N)
    for P in range(2,50):
        signed=[fold(B,P) for B in b if B%P]
        assert len(signed)>len(set(signed))
    assert all(z%5==0 and B%5 in (1,4) and 2*B<Z for z,B in zip(a,b))
    assert {j for j in range(5) if all((j*B+z)%5!=0 for z,B in zip([0,1]+a,[1,0]+b))}=={1,2,3,4}
    r=oddrows(N,a,b)
    print('local obstruction N',N,'parents',N//8,'floor', (N-3)*(F(9,5*N)-N//8*F(5,N*N)), 'odd rank >=',r,'bits Z',Z.bit_length())

def invariant(N,k,C):
    L=F(N-2,2)
    t=F(2*k,N)
    b=C*(1-t)-1-L*t
    return t<1 and b>=0 and b*b>=4*t*C*L*t

def profile(N,ks,C):
    # Worst case first block width ratio two (if singleton use exact one).
    p=F(2,N)
    L=(1-p)/p
    X=F(N-2,N-3) if ks[0]>1 else F(1)
    W=F(1)
    for k in ks[1:]:
        t=k*p
        h=1-t*(1+X/C)
        if h<=0:
            return None
        W*=h
        X=(X/C+L*t*(1+X/C))/h
    return W

def min_int(pred):
    x,y=0,1
    while not pred(y):x,y=y,2*y
    while y-x>1:
        mid=(x+y)//2
        if pred(mid):y=mid
        else:x=mid
    return y

def blocks():
    for N,ks in [(10,[3,2,2,2]),(20,[4,5,5,5]),(100,[24,25,25,25]),(100,[1,49,49])]:
        assert sum(ks)==N-1
        k=max(ks[1:])
        c=min_int(lambda C:invariant(N,k,C))
        d=min_int(lambda C:profile(N,ks,C) is not None)
        assert d<=c
        if d>1: assert profile(N,ks,d-1) is None
        print('profile',N,ks,'first integer',d,'retained factor',profile(N,ks,d),'uniform',c)
    assert invariant(100,25,289) and not invariant(100,25,288)
    assert profile(10,[2,7],10**40) is None
    for N in [5,10,32,100]:
        p=next(j for j in range(1,N**3+1) if 16*j*j>3*N*N*(N-1)**3)
        assert 16*(p-1)**2<=3*N*N*(N-1)**3<16*p*p
        assert F(3*(N-1)*N*N*(N-1)**2,16*p*p)<1
        print('inductive H',N,2*p-1)

def kernel():
    # Fourth power of a geometric sum. Check coefficient second differences.
    for p in [2,3,4,7,12,50]:
        def tri(i):
            return max(0,p-abs(i))
        def co(j):
            return sum(tri(i)*tri(j-i) for i in range(1-p,p))
        for j in range(0,2*p):
            val=co(j)
            assert 2*p*p*val-p*p*(co(j-1)+co(j+1))<=3*val
            if 0<=j<=p:
                assert 6*val==4*p**3+2*p-6*p*j*j+3*j**3-3*j
            if p<=j<=2*p-1:
                z=2*p-j
                assert 6*val==z**3-z
    print('kernel coefficients checked')

def comparable(N):
    d=[(2*i+3)**2 for i in range(1,N)]
    t=lcm(*range(1,2*N+1),d[-1])
    V=[a*t+1 for a in d[:-1]]+[d[-1]*t]
    assert gcd(*V)==1 and V[-1]>(N-1)*V[0]
    assert all(25*w<=49*v for v,w in zip(V,V[1:]))
    assert all(V[-1]%q==0 for q in range(1,2*N+1))
    assert all(gcd(x,y)<=d[-1] for x,y in combinations(V,2))
    Q=4*t
    assert min(fold((t+1)*v,Q) for v in V)==t
    assert {j for j in range(4) if all(N*fold((j*t+1)*v,Q)>Q for v in V)}=={0,1,2}
    width=max(sum(a<=b<=a*2 for b in V) for a in V)
    assert 2*width<=N+2
    print("comparable N",N,"max dyadic occupancy",width,"min distance",F(t,Q))

if __name__=='__main__':
    fixed()
    for n,p in [(82,3),(122,11),(126,5)]:families(n,p)
    for n in [32,55,87,100,125,500]:symbolic(n)
    blocks()
    kernel()
    for n in [32,50,100]:comparable(n)
