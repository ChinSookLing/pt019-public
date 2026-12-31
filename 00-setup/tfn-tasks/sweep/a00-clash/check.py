"""PT-019 SWEEP-CLASH. Python 3.9+, only exact integer/rational checks.
The cases are prescribed certificate checks, not an input census.
"""
from fractions import Fraction as F
from math import gcd,lcm
if not __debug__: raise ValueError("assertions required")

def crt(a,b,p,q):
    z=a%p+p*((b-a)*pow(p,-1,q)%q)
    assert z%p==a%p and z%q==b%q and 0<=z<p*q
    return z

def folded(z,d):
    z%=d
    return min(z,d-z)

def bound(r,k):
    assert r>=6 and 0<=k<=max(1,r//25)
    if k<2: return
    z=r//5
    assert r>=4*z+3
    far=4*((r-1-2*z)**2//4)
    kept=far-r*r+(r-k+1)**2
    lost=z+1-2*(k-1)
    assert kept*25>=7*r*r and lost*25>3*r and 5*(r-z-1)<4*r
    assert k*r*(r-z-1)<lost*kept
    print("bands r,k,z,F,lower,upper,integer_upper",r,k,z,far,kept,k*r*(r-z-1)//lost,(k*r//lost)*(r-z-1))

def test_geometry():
    for r in (6,7,10,50,75,100):
        z=r//5
        assert 4*((r-1-2*z)**2//4)==sum(min(abs(i-j),abs(i+j-r+1))>z
                    for i in range(r) for j in range(r))
        for p in (2*r-1,2*r+1):
            # Maximal intersection of an affine progression and [0,r-1].
            for a in range(2,p-1):
                if gcd(a,p)!=1: continue
                m=max(sum(((a*i+b)%p)<r for i in range(r)) for b in range(p))
                assert m<r-z
        bound(r,max(1,r//25))
    print("geometry TEST")

def construct(N,p,q,r,k,T=1,edge=False):
    K=p*q
    assert gcd(p,q)==1 and 2*max(p,q)<N
    assert (r-1)*N<2*K<r*N
    ell=lcm(*range(1,2*N+1))
    R=2*K*ell*T
    n=N-1-(p-r)-(q-r)-(r+k)
    D=(51 if edge else n+1)*R
    P=K*D
    C=[K*(i*R+(i>1)) for i in range(1,n+1)]
    X=[(2*K-crt(a,0,p,q))*D+crt(1,0,p,q) for a in range(r,p)]
    Y=[(2*K-crt(0,b,p,q))*D+crt(0,1,p,q) for b in range(r,q)]
    def line(sign,c):
        h=crt(0,-c,p,q)
        return (4*K-2*h-r+1)*(D//2)+crt(1,sign,p,q)+K
    if edge:
        S=[line(1,c) for c in (-2,0,2)]+[line(-1,c) for c in (1,3,5)[:k+1]]
    else:
        S=[line(-1,c) for c in range(r+k)]
    V=C+X+Y+S
    assert len(S)==r+k and len(V)==N-1==len(set(V)) and gcd(*V)==1
    assert gcd(*C)==K
    assert max(V)>(N-1)*min(V)
    assert all(C[0]%d==0 for d in range(2,2*N+1))
    assert all(v%K==0 for v in C)
    assert all(v%q==0 and gcd(v,p)==1 for v in X)
    assert all(v%p==0 and gcd(v,q)==1 for v in Y)
    assert all(gcd(v,K)==1 for v in S)
    assert all(F(folded(v,P),P)>F(r,2*K) for v in C)
    assert F(2*K,D)<F(1,2*N)
    assert sum(v%p!=0 for v in V)==p+k and sum(v%q!=0 for v in V)==q+k
    single=min((sum(gcd(v,d) for v in V if v%d)-d,d) for d in range(2,N//2+1))
    assert single[0]>0
    def gap(a):return F(min(folded(v*a,P) for v in V),P)
    # Check the exact mask of each row on the common grid by inversion.
    # u=1+n*D, n in Z/K. Core rows are constant in n.
    def hits(v):
        g=gcd(v,K)
        inv=pow(v//g,-1,K//g)
        z=v//D
        cells=set()
        for w in range(z-r-2,z+r+3):
            if w%g or N*abs(v-w*D)>=P:continue
            t=(-w//g*inv)%(K//g)
            for j in range(g):
                n0=t+j*(K//g)
                assert N*folded(v*(1+n0*D),P)<P
                cells.add((n0%p,n0%q))
        return cells
    for a,v in enumerate(X,r):
        assert hits(v)=={(a,b) for b in range(q)}
    for b,v in enumerate(Y,r):
        assert hits(v)=={(a,b) for a in range(p)}
    sq={(a,b) for a in range(r) for b in range(r)}
    covered=set()
    for i,v in enumerate(S):
        h=hits(v)
        assert len(h)==r
        if edge and i<3:
            target={(a,b) for a,b in sq if a-b==(-2,0,2)[i]}
        else:
            c=(1,3,5)[i-3] if edge else i
            target={(a,b) for a,b in sq if a+b==c}
        assert h&sq==target
        covered |= h&sq
    wins=sq-covered
    assert all(a and b for a,b in wins)
    if edge:
        assert wins==({(2,3),(3,2)} if k==1 else set())
        assert gap(2)==F(1,51)-F(2,D)>F(1,N)
        print("boundary N,k,T,winning n,at 2x",N,k,T,sorted(crt(a,b,p,q) for a,b in wins),"1/51 - 2/D")
    else:
        assert wins=={(a,b) for a,b in sq if a+b>=r+k}
        assert 2*len(wins)==(r-k)*(r-k-1)
        assert gap(1+(r-1)*D)>F(1,N)
        print("family N,p,q,k,T,ncore,wins,min surplus",N,p,q,k,T,len(C),len(wins),single[0])
    residues=[(v%P,v%K) for v in V]
    for a,b in wins:
        t=crt(a,b,p,q)
        assert all(2*K*folded(v+(u*t%K)*D,P)>=r*P for v,u in residues)
    if K<400:
        # Independent direct pass, including all denominator and boundary decisions.
        assert wins=={(t%p,t%q) for t in range(K) if gap(1+t*D)>=F(1,N)}
    return C,X,Y,S,P

def main():
    test_geometry()
    for T in (1,2):
        A=construct(72,11,13,4,1,T,True)
        B=construct(72,11,13,4,2,T,True)
        assert A[0][:-1]==B[0] and A[1:3]==B[1:3] and A[3]==B[3][:-1] and A[4]==B[4]
        assert all(F(folded(v*2,A[4]),A[4])>F(1,72) for v in B[0]+B[1]+B[2]+B[3])
    for N,k,T in [(48,1,1),(55,1,3),(56,1,1),(72,1,1),(80,1,2),(400,2,1),(607,3,1)]:
        r=N//8
        assert r>=6 and k<=max(1,r//25)
        construct(N,2*r-1,2*r+1,r,k,T)
    print("CLASH TEST OK")
if __name__=="__main__":main()
