from audit import *
from itertools import combinations
from collections import Counter

def tab(V):
    m=len(V); A=closest(V)
    # only original primitive coefficient merges of the fixed third
    for c,d,W in merges(V,A):
        for _,_,n in words(W,m):
            a,b,*_=comp_peak(W,n)
            for u in set((a,b)):
                yield (d*u,c*u,n,c,d,u)
def crossings(V):
    m=len(V)
    A=closest(V)
    for u,v in combinations(sorted(tab(V)),2):
        if u[0]>=v[0]:continue
        for b in range(floor(u[0])+1,ceil(v[0])):
            ids=[i for i in range(m) if u[2][i]!=v[2][i]]
            if len(ids)!=1:continue
            j=ids[0]
            if abs(u[2][j]-v[2][j])!=1:continue
            p=tuple(min(q,s)-b*a for a,q,s in zip(A,u[2],v[2]))
            t=(u[1]*(v[0]-b)+v[1]*(b-u[0]))/(v[0]-u[0])
            yield j,p,t,b,u,v
def endpoints(V,j,p):
    N=len(V)+1
    a=max(F(N*r+1,N*v) for i,(r,v) in enumerate(zip(p,V)) if i!=j)
    b=min(F(N*r+N-1,N*v) for i,(r,v) in enumerate(zip(p,V)) if i!=j)
    c=F(N*(p[j]+1)-1,N*V[j])
    d=F(N*(p[j]+1)+1,N*V[j])
    return a,b,c,d
def valid(V,p,t):
    N=len(V)+1
    return all(1<=N*(v*t-x)<=N-1 for v,x in zip(V,p))

def kernel(V,j,p,t,b,u,v):
    N=len(V)+1
    A=closest(V)
    lo,hi,c,d=endpoints(V,j,p)
    pp=tuple(x+int(i==j) for i,x in enumerate(p))
    assert u[0]<b<v[0]
    assert (v[0]-u[0])*t==(v[0]-b)*u[1]+(b-u[0])*v[1]
    for r in (u,v):
        base=tuple(n-b*a for n,a in zip(r[2],A))
        assert base in (p,pp)
        assert all(1<=(N-1)*(w*r[1]+e*r[0]-n)<=N-2
                   for w,e,n in zip(V,A,r[2]))
    assert all(1<=(N-1)*(w*t-x)<=N-2+int(i==j)*(N-1)
               for i,(w,x) in enumerate(zip(V,p)))
    assert lo<=t<=hi
    direct=valid(V,p,t) or valid(V,pp,t)
    assert direct==(t<=c or t>=d)
    works=(lo<=c or hi>=d)
    if works:
        witness=min(c,t) if lo<=c else max(d,t)
        assert valid(V,p if lo<=c else pp,witness)
    else:
        B=max(w for i,w in enumerate(V) if i!=j)
        eps=F(1,N*(N-1)*B)
        assert c<lo<=t-eps<=t+eps<=hi<d
        assert t.denominator>N or V[j]%t.denominator==0
    exact=any(max(F(N*x+1,N*w) for w,x in zip(V,P))<=
              min(F(N*(x+1)-1,N*w) for w,x in zip(V,P)) for P in (p,pp))
    assert exact==works
    return direct,works

def blockers(V,n,b):
    A=closest(V)
    p=tuple(a-b*w for a,w in zip(n,A))
    return [(v,w) for v,x in zip(V,p) for w,y in zip(V,p)
            if (v*(y+1)-w*x)*(len(V)+1)<v+w]

def guard(V):
    print('V',V,'M',peak(V)[0],'A',closest(V))
    for c,d,W in merges(V,closest(V)):
        print('W',c,d,W)
        for a,b,n in words(W,len(V)):
            lo,hi,t,_=comp_peak(W,n)
            if lo>=F(1,2): continue
            L,R=entry(V,closest(V),n)
            print('  child',lo,hi,'n',n,'[L,R]',L[0],R[0])
            if W==(1,1,2,3,2,5):
                assert (5,7) in blockers(V,n,-1) and (1,7) in blockers(V,n,0)
            if W==(1,1,2,3,2,5) or W==(1,3,4,5,5,9):
                assert ceil(L[0])>floor(R[0])
    seen=set()
    for j,p,t,b,u,v in crossings(V):
        if b!=-1 or u[-1]!=v[-1]:continue
        dirs=sorted([(u[3],u[4]),(v[3],v[4])])
        if dirs!=[(1,-1),(3,-7)]:continue
        lo,hi,c,d=endpoints(V,j,p)
        print('shared u',u[-1],'b',b,'changed speed',V[j],'p',p,'tau',t,
              'T',lo,hi,'gap',c,d,'tests',kernel(V,j,p,t,b,u,v))
        seen.add((V[j],t,c,d,lo,hi))
    if len(V)==6:
        assert (7,F(4,9),F(20,49),F(22,49),F(3,7),F(41,91)) in seen
        assert valid(V,(0,2,2,3,3,5),F(22,49))
        print('22/49',tuple(22*w%49 for w in V))
    else:
        assert (8,F(1,2),F(19,40),F(21,40),F(12,25),F(13,25)) in seen
        assert valid(V,(0,4,5,9),F(13,20))
        print('13/20',tuple(13*w%20 for w in V))

if __name__=='__main__':
    guard((1,5,6,7,8,13))
    guard((1,7,8,15))
    C=Counter()
    for V in narrow():
        tag={'all'}
        for j,p,t,b,u,v in crossings(V):
            tag.add('have')
            direct,works=kernel(V,j,p,t,b,u,v)
            if direct:tag.add('direct')
            if works:tag.add('works')
        C.update(sorted(tag))
    print('by distinct V',sorted(C.items()))
    assert dict(C)==dict(all=152,have=87,works=79,direct=16)
