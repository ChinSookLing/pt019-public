"""Directed checks with exact fractions. Not an enumeration of speed lists."""
from math import gcd,lcm
from fractions import Fraction as F

def residues(q):
    return [j for j in range(1,q) if gcd(q,j)==1]
def witness(N,V,t):
    A,D=t.numerator,t.denominator
    fold=min(min(A*v%D,-A*v%D) for v in V)
    assert 0<A<D and N*fold>D
    return fold

def family(m):
    N=48*m
    Q=[q for q in range(N+2,2*N,2) if len(residues(q))>12*m]
    holes=set(Q[:3*m])
    assert len(holes)==3*m
    C=(set(range(2,2*N,2))-holes)|set(range(1,4*m,2))
    L=lcm(*range(1,2*N+1))
    E={k*L for k in range(1,m+1)}
    assert all(L%k==0 for k in range(1,2*N+1))
    assert len(E|C)==N-1 and len(E)==m and min(E)>2*N
    q=min(holes)
    j=next(j for j in residues(q) if all(j*v%q not in (0,1,q-1) for v in C))
    t=F(j,q)+F(1,2*m*L)
    fold=witness(N,C|E,t)
    print('N',N,'m',m,'eligible',len(Q),'q',q,'j',j,'t=j/q+1/(2mL)',
          'denominator bits',t.denominator.bit_length(),'all strict',N*fold>t.denominator)
    assert all(2*(e//q)*N-e>4*N for q in holes for e in E)

def hit(N,e,q,j,a,b):
    # exact fraction of (a,b) where N ||e (j-lambda/N)/q|| <= 1
    x,y=j*e-e*b/N,j*e-e*a/N
    c=F(q,N)
    def integ(x):
        k,r=divmod(x+c,q)
        return k*2*c+min(r,2*c)
    y0=(integ(y)-integ(x))/(y-x)
    assert 0<=y0<=1
    return y0

def check_rows():
    n=0
    for N,q in [(37,42),(37,70),(48,50),(48,64),(48,90),(48,94),
                (75,84),(75,144),(127,180),(128,240),(128,254),
                (500,504),(500,900),(500,998)]:
        u=residues(q)
        for a,b,M in [(F(2*N-q,4*N),F(2*N-q,2*N),8),
                      (F(2*N-q,2*N),F(5*(2*N-q),8*N),20)]:
            for e in [2*N+1,2*N+2,2*q,3*q,2*N*q+q//2,2*N*q,10**35*q+7,q*10**25]:
                if e%q==0 and (e//q)*a<1:continue
                cost=sum(hit(N,e,q,j,a,b) for j in u)
                assert cost<=M
                n+=1
        # possible unit labels for +2 in the wide window
        labels={j for j in u if any((v*j-2)%q==0 for v in range(2*(4*N//5+1),2*N+1,2))}
        err=1
        t=q
        for p in range(2,q+1):
            if t%p==0:
                err*=2
                while t%p==0:t//=p
        assert len(labels)<=F(2*N,5*q)*len(u)+2*err
    print('integrated nonexceptional costs checked',n,'wide +2 tests',14)

def edge_cases():
    # N=24, e=72. m=2,3 give q=36,24, the second not in the open range.
    # N=25, e=84. q=42 and 28 are both narrow exceptions. Wide leaves only q=42.
    N,e=25,84
    for den,expected in [(4,[28,42]),(2,[42])]:
        ex=[]
        for q in range(N+1,2*N,2):
            if e%q==0 and (e//q)*(2*N-q)<den*N:ex.append(q)
        assert ex==expected
        print('den',den,'N',N,'e',e,'exceptional q',ex)
    # equality case m*a=1 is not a zero-turn exception, lambda>a
    N,e,q=24,96,32
    a=F(2*N-q,2*N)
    assert e//q*a==1 and all(hit(N,e,q,j,a,5*a/4)==0 for j in residues(q))
    print('m*a=1 wide, no loss')
if __name__=='__main__':
    edge_cases()
    check_rows()
    for m in (1,2,4,16):family(m)
