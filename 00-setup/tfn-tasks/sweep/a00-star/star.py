"""PT-019. All thresholds and comparisons are exact. No external dependencies."""
from g2 import F, gcd, permutations, combinations, Counter, peak, rad, div, dirs, merges, words, entry, candidates, X, Y
from collections import defaultdict, namedtuple
from math import ceil, floor
Rec=namedtuple('Rec','A c d n lo hi b')
def norm(V,word):
    h=word[-1]//V[-1]
    return tuple(a-h*v for a,v in zip(word,V))
def vertex(V,e):
    return norm(V,tuple(k-e.b*a for a,k in zip(e.A,e.n)))
def window(V,p):
    N=len(V)+1
    return (max(F(N*k+1,N*v) for v,k in zip(V,p)),
            min(F(N*(k+1)-1,N*v) for v,k in zip(V,p)))
def safe(V,t):
    return all((len(V)+1)*min(v*t%1,-v*t%1)>=1 for v in V)
def star(V,check=False):
    m=len(V); inc=defaultdict(list); direct=0
    for _,A in dirs(V):
        if div(V,A)!=1:continue
        for c,d,W in merges(V,A):
            for a,l,n in words(W,m):
                lo=F(a,l)
                hi=min(F(m*(k+1)-1,m*z) for k,z in zip(n,W))
                assert lo<=hi
                left,right=sorted((d*lo,d*hi))
                if ceil(left)<=right:
                    u=F(ceil(left),d)
                    assert lo<=u<=hi and safe(V,c*u)
                    direct+=1
                    continue
                k=floor(left); valid=[]
                for b in [k,k+1]:
                    e=Rec(A,c,d,n,lo,hi,b); p=vertex(V,e)
                    inc[p].append(e)
                    if check:
                        l0,r0=window(V,p)
                        valid.append(l0<=r0)
                        if valid[-1]:assert safe(V,l0)
                if check:
                    L,R=entry(V,A,n)
                    assert any(valid)==(ceil(L[0])<=R[0])
    return inc,direct

def pairs(V):
    return tuple(permutations(range(len(V)),2))
def H(V,p,i,j):
    return V[i]*(p[j]+1)-V[j]*p[i]
def cap(V,i,j):
    g=gcd(V[i],V[j])
    return g*((V[i]+V[j]-1)//((len(V)+1)*g))
def cost(V,e,i,j):
    D=V[j]*e.A[i]-V[i]*e.A[j]
    return min((e.d*e.lo-e.b)*D,(e.d*e.hi-e.b)*D)
def possible(V,e):
    return {(i,j) for i,j in pairs(V) if cost(V,e,i,j)>=F(V[i]+V[j],len(V))-cap(V,i,j)}
def names(V,P):
    return sorted((V[i],V[j]) for i,j in P)
def bounds(V,p,inc,verbose=False):
    m=len(V); P=pairs(V)
    L={}
    for i,j in P:
        g=gcd(V[i],V[j])
        b=F(V[i]+V[j],m)-min(cost(V,e,i,j) for e in inc)
        L[i,j]=g*ceil(b/g)
        assert L[i,j]<=H(V,p,i,j)
    def left():
        return {u for u in P if L[u]<=cap(V,*u)}
    live=left()
    truth={u for u in P if H(V,p,*u)<=cap(V,*u)}
    assert live==set.intersection(*(possible(V,e) for e in inc))
    if verbose:
        print(' V',V,'p',p,'incidences',len(inc),'window',*(str(a) for a in window(V,p)))
        print(' potential',names(V,live),'true blockers',names(V,truth))
        if len(V)==3:print(' start (vi,vj,L,H)',[(V[i],V[j],L[i,j],H(V,p,i,j)) for i,j in P])
    original=L.copy()
    while True:
        changed=False
        for i,j,k in permutations(range(m),3):
            v,w,z=V[i],V[j],V[k]
            g=gcd(v,w)
            numer=w*L[i,k]+v*L[k,j]-v*w
            t=-((-numer)//(z*g))*g
            if t>L[i,j]:
                if verbose and L[i,j]<=cap(V,i,j)<t:
                    print(' eliminated',v,w,'via',z,'old',L[i,j],'inputs',L[i,k],L[k,j],'new',t)
                changed=True;L[i,j]=t
            assert L[i,j]<=H(V,p,i,j)
        if not changed:break
    assert truth<=left()<=live
    if verbose:print(' after closure',names(V,left()))
    return live,left(),original,L
def certify(V,inc):
    # Returns a certificate by intersection alone, no parent window in selection.
    m=len(V)
    P=[(i,j,V[i],V[j],V[i]+V[j]-m*cap(V,i,j)) for i,j in pairs(V)]
    anypair=None; many=None
    for p,edges in inc.items():
        remaining=(1<<len(P))-1
        signatures=set()
        for e in edges:
            h=min(abs(e.d*e.lo-e.b),abs(e.d*e.hi-e.b))
            z=(1 if e.d*e.lo>e.b else -1)*m*h.numerator
            a=e.A; q=h.denominator
            M=sum(1<<idx for idx,(i,j,v,w,r) in enumerate(P) if z*(w*a[i]-v*a[j])>=q*r)
            if not M:return 'one',p
            if anypair is None and any(not M&t for t in signatures):anypair=p
            signatures.add(M);remaining&=M
        if not remaining:many=p
    if anypair is not None:return 'two',anypair
    if many is not None:return 'many',many
    return 'undecided',None
def local():
    V=tuple(range(1,8));p=(0,)*7
    adj,d=star(V,True); groups=[]
    for A in [(0,1,1,2,2,2,3),(0,0,1,1,1,1,2)]:
        e,=[e for e in adj[p] if (e.A,e.c,e.d,e.b)==(A,1,-1,0)]
        P=possible(V,e)
        print(' N8',e.A,'r',rad(V,A),'interval',e.lo,e.hi,'potential',names(V,P))
        groups.append(P)
    assert [names(V,u) for u in groups]==[[(5,4)],[(2,7)]]
    assert window(V,p)==(F(1,8),)*2
    assert certify(V,adj)[0]=='two' 
    for V,p in [((12,20,27),(0,1,1)),((1,5,22,25,28),(0,0,3,4,4)),((12,17,22,23),(4,6,8,9))]:
        adj,d=star(V,True)
        a,b,_,_=bounds(V,p,adj[p],True)
        assert safe(V,window(V,p)[0])
        if len(V)==3:
            assert len(adj[p])==8 and names(V,a)==[(20,27)] and not b
        if len(V)==5:
            assert names(V,b)==[(22,5)]
    for V in (X,Y):
        adj,d=star(V,True); kind,p=certify(V,adj)
        print(' G2 regression',V,'vertices',len(adj),'direct',d,'certificate',kind,p)
        assert p is not None and safe(V,window(V,p)[0])
def regression():
    seen=set();stats=Counter(); nums=Counter()
    for m in range(3,20):
        for V in candidates(19,m):
            if gcd(*V)!=1 or all(v%2 for v in V):continue
            assert V not in seen
            seen.add(V)
            M,_=peak(V)
            assert F(1,m+1)<=M<F(1,m)
            inc,d=star(V)
            assert d==0
            kind,p=certify(V,inc)
            stats[kind]+=1;nums[m+1]+=1
            if p is not None:
                assert window(V,p)[0]<=window(V,p)[1] and safe(V,window(V,p)[0])
            else:print(' undecided',V)
    print(' sample from G2 B<=19',len(seen),sorted(nums.items()),sorted(stats.items()))
    assert len(seen)==163 and stats=={"one":146,"two":17}
if __name__=='__main__':
    local()
    regression()
