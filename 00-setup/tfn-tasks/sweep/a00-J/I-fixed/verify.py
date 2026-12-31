"""PT019 packet I. Independent left-endpoint validation, no floating point.
Python 3.10+, stdlib. inputs.txt tags T=TSTAR, C=CORE B600, O=OS3.
Run without -O. An endpoint is counted once for singleton child cells.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd, floor, ceil
from pathlib import Path
assert __debug__
R=(1,5,6,7,8,11,13,19,54)
def band(V,n,k):
    return (max(F(k*a+1,k*v) for v,a in zip(V,n)),
            min(F(k*(a+1)-1,k*v) for v,a in zip(V,n)))
def words(V,k):
    # Every feasible word has an active left inequality, including isolated cells.
    U=sorted(set(V))
    for i,w in enumerate(U):
        D=k*w
        for t in range(1,D,k):
            for j,v in enumerate(U):
                rem=(t*v)%D
                if rem<w or rem>D-w or (j<i and rem==w): break
            else: yield tuple(t*v//D for v in V)
def good(V,k):
    return next(words(V,k),None) is not None
def peak_cert(V,h):
    a,b=h.numerator,h.denominator
    xs=set()
    for v in V:
        for k in range(v):
            T=b*k+a; D=b*v
            if all(a*v<=u*T%D<=D-a*v for u in V):
                assert max(u*T%D for u in V)==D-a*v
                xs.add(F(T,D))
    # All left ends are also right ends. No positive length is possible at h.
    assert xs
    return sorted(xs)
def turns(B,I,N):
    l,r=I
    return ceil(B*l-1+F(1,N)),floor(B*r-F(1,N))
def pb(V):
    C=V[:-1]; m=len(V)
    for n in words(C,m):
        p,q=turns(V[-1],band(C,n,m+1),m+1)
        if p<=q:return True
    return False
def merges(V):
    # Different route from audit_h. Solve s*(x-y)=d*(Ey-Ex), 3W=sV+dE.
    E=tuple(3*((v+1)//3)-v for v in V)
    assert 0 in E and any(E)
    M=set()
    for i,j in combinations(range(len(V)),2):
        if E[i]==E[j]:continue
        for s in [1,2]:
            d,r=divmod(s*(V[i]-V[j]),E[j]-E[i])
            if r or (s-d)%3 or gcd(d,s)>1:continue
            c=(s-d)//3
            W=tuple(c*v+d*((v+1)//3) for v in V)
            if min(W)>0:
                assert len(set(W))<len(W) and gcd(c,d)==1 and d%3
                M.add((c,d,W))
    return sorted(M)
def projected(V,A,n):
    # Integer bounds via paired affine inequalities. Used for the certificate, 
    # independent of the direct primal tests at the two neighboring integers.
    N=len(V)+1; lo=[]; hi=[]
    for i,x in enumerate(V):
        for j,y in enumerate(V):
            k=y*A[i]-x*A[j]
            t=y*(N*n[i]+1)-x*(N*n[j]+N-1)
            if k==0: assert t<=0
            else:(lo if k>0 else hi).append(F(t,N*k))
    return max(lo),min(hi)
def p3(V,special=False,detail=False):
    m=len(V); N=m+1
    A=tuple((v+1)//3 for v in V)
    E=tuple(3*a-v for v,a in zip(V,A))
    if special:
        delta=min(v for v,e in zip(V,E) if e)-max(v for v,e in zip(V,E) if not e)
        assert 0 in E and len(set(E))==2
        d=-delta*next(e for e in E if e)
        c=(1-d)//3
        W=tuple(c*v+d*a for v,a in zip(V,A))
        assert tuple(3*w for w in W)==tuple(v-delta*(e!=0) for v,e in zip(V,E))
        M=[(c,d,W)]; assert M[0] in merges(V)
    else: M=merges(V)
    rs=[]; counts=[]
    for c,d,W in M:
        num=0
        for n in words(W,m):
            num+=1
            l,r=band(W,n,m)
            if detail:
                L,U=projected(V,A,n)
                assert L<=min(d*l,d*r)<=max(d*l,d*r)<=U
                if V==R:print('  R',c,d,'u',l,r,'n',*n,'b-projection',L,U,'no integer',ceil(L)>floor(U))
            for u in sorted({l,r}) if detail else [l]:
                hits=[]
                for b in sorted({floor(d*u),ceil(d*u)}):
                    p=tuple(t-a*b for t,a in zip(n,A))
                    tl,tr=band(V,p,N)
                    if tl<=tr:
                        if not detail:return True
                        hits.append(b)
                        rs.append((c,d,W,n,u,b,p))
                if detail:assert hits==list(range(ceil(L),floor(U)+1))
        if detail:counts.append((c,d,num))
    if V==R and detail:assert counts==[(1,-2,10),(1,-1,8),(3,-7,8)]
    return rs if detail else False
def signed(V,rs):
    S=set(rs); assert S and len(rs)==len(S)
    m=len(V);N=m+1; T=Counter(); U=set(); P=set(); K=set()
    for c,d,W,n,u,b,p in S:
        rev=lambda w,z:tuple(x-1-y for x,y in zip(w,z))
        mate=(c,d,W,rev(W,n),1-u,d-b,rev(tuple(c*v for v in V),p))
        assert mate in S and mate!=(c,d,W,n,u,b,p)
        h=min(F(v*(y+1)-w*x,v+w) for v,x in zip(V[:-1],p) for w,y in zip(V[:-1],p))
        tags=[]
        assert F(1,N)<=h<F(1,m)
        for i,v in enumerate(V[:-1]):
            for j,w in enumerate(V[:-1]):
                H=v*(p[j]+1)-w*p[i]; s=v+w
                if H!=s*h: continue
                D=w*((v+1)//3)-v*((w+1)//3)
                assert 1<=s-m*H<=H and (d*u-b)*D>0 and (v%3 or w%3)
                assert (b==floor(d*u) and D>0) or (b==ceil(d*u) and D<0)
                tags.append((H,N*H-s))
        assert len(tags)==1
        T.update(tags)
        U.add((c,d,n,b)); K.add((n,b))
        P.add(tuple(x-v*(p[0]//V[0]) for x,v in zip(p,V)))
    assert any(H<=3 and r<=1 for H,r in T)
    print(' PB miss',V,'records / child+b / n+b / normalized parent',len(S),len(U),len(K),len(P),'H,r',sorted(T.items()))
    return T,(len(S),len(U),len(K),len(P))
def confirm(V,c,d,u,b,t,A=None):
    m=len(V);N=m+1
    if A is None:A=tuple((v+1)//3 for v in V)
    W=tuple(c*v+d*a for v,a in zip(V,A))
    assert gcd(c,d)==1 and min(W)>0 and len(set(W))<m
    assert all(F(1,m)<=w*u%1<=1-F(1,m) for w in W)
    assert all(F(1,N)<=v*t+b*a-floor(w*u)<=1-F(1,N) for v,a,w in zip(V,A,W))
    return tuple(floor(w*u) for w in W)
def group():
    C=Counter(); K=Counter(); total=[0]*4;H=Counter(); M=set()
    for line in Path('inputs.txt').read_text().splitlines():
        tag,*s=line.split();V=tuple(map(int,s)); m=len(V)
        assert V not in M and V==tuple(sorted(set(V))) and gcd(*V)==1 and min(V)>0
        M.add(V); assert good(V,m+1) and not good(V,m)
        C[tag]+=1
        if 'O' in tag:assert p3(V,special=True)
        if 'T' not in tag and 'C' not in tag:continue
        f=pb(V);g=p3(V)
        for t in tag:
            if t in 'TC':K[t,not f,not g]+=1
        if not f:
            terms,cnt=signed(V,p3(V,detail=True));H.update(terms)
            total=[i+j for i,j in zip(total,cnt)]
        if not g:assert V==R
    print('membership',sorted(C.items()),'union',len(M))
    print('table,PB miss,P3 miss',sorted(K.items()))
    print('records / child+b / n+b / normalized parent',total,'H,r',sorted(H.items()))
    assert sum(t for s,t in C.items() if 'O' in s)==1054
    assert K=={('T',False,False):4215,('T',True,False):7,('T',False,True):1,('C',False,False):165,('C',False,True):1}
    assert H=={(1,0):20,(2,1):46,(2,0):4,(3,1):2}
def regress():
    print('R maximum',F(8,73),peak_cert(R,F(8,73)))
    assert not p3(R,detail=True)
    print('R PB n',confirm(R,1,-53,F(2,9),-11,F(11,50),(0,)*8+(1,)))
    for C,B,N in [((1,2,8),19,5),((1,2,12),14,5),((1,2,3,15),17,6)]:
        for p in words(C,N):
            l,r=band(C,p,N); x,y=band(C,p,N-1)
            if x<=y:continue
            P,Q=turns(B,(l,r),N)
            if P<Q:print('two turns',C,B,p,l,r,P,Q)
        assert pb(C+(B,))
    for N in (5,6,8,15,32,62):
        m=N-1;V=(*range(1,m-1),3*m,3*N-1)
        p=(0,)*(m-2)+(2,)
        assert turns(V[-1],band(V[:-1],p,N),N)==(2,3)
        assert pb(V)
    V=(1,3,4,5,9)
    print('exception safe',peak_cert(V,F(1,6)))
    print('exception old',[(p,band(V[:-1],p,6)) for p in words(V[:-1],5)])
    assert not pb(V); confirm(V,1,-1,F(1,5),0,F(1,6))
    for N,h,a in ((8,6,2),(32,30,3),(62,60,3),(212,210,4),(422,420,4)):
        m=N-1; V=tuple(i for i in range(1,N) if i!=h)+(a*h,)
        q=next(t for t in range(N-h,h) if gcd(t,h)==1)
        assert a*(N-h)<q and not pb(V)
        assert peak_cert(V,F(1,N))==[F(i,N) for i in range(1,N) if gcd(i,N)==1]
        confirm(V,1,-1,F(3,2*N+2),0,F(1,N))
        print('PB miss P3 return N,h,a,q',N,h,a,q,'time',F(1,N))
if __name__=='__main__':
    regress()
    group()
