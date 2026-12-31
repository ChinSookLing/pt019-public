from bisect import bisect_right
from medium import sieve
from math import gcd
def minr(n,k):
    l=(k+1)//2
    return max((n+2)//3,l+(n-2*l+1)//3)
def cap(N,s,phi,exact):
    if s>N:
        return phi//2+int(s%4==2)
    if 2*s>N:return phi
    k=(N-1)//(2*s)
    r=phi*minr((2*N+s)//(2*s),k)
    w=7 if 7*s>2*N and 3*s<=N else 6
    r=max(r,(2*N*phi+w*s-1)//(w*s))
    if not exact:return r
    tot=0
    for j in range(1,s,2):
        if gcd(j,s)>1:continue
        y=N-s//2
        b=y+1+(j-y-1)%s
        n=(2*N-b)//s+1
        k=(3*N-1-2*b-s)//(2*s)+1
        tot+=minr(n,k)
    return max(r,tot)
def point(N,exact):
    vals={s:cap(N,s,phi[s//2],exact) for s in range(2,2*N,2)}
    A=[];B=[];C=[];D=[]
    for s,r in vals.items():
        if 3*s<=2*N:
            if s%4==2:A.append(r);continue
            if s%8==0 and any(d*s<=2*N<2*d*s for d in (3,12,48)):continue
            if any(d*s<=N<2*d*s for d in (3,12,48)):r=min(r,vals[2*s])
            B.append(r)
        elif 6*s<=5*N:C.append(r)
        else:D.append(r)
    A.sort();BC=sorted(B+C);D.sort()
    # H feasible only if there exists some o<=N//5 with D(o)+B(h)+C(h)>=h
    # and D(o)+A(h)+B(h)+C(h)>=o.
    worst=max(((bisect_right(D,o)-o,o) for o in range(N//8+1,N//5+1)),default=None)
    if worst is None:return []
    cand=[]
    for h in range(N//5+1):
        b=bisect_right(BC,h)
        a=bisect_right(A,h)
        if b+bisect_right(D,N//5)<h or b+a+worst[0]<0:continue
        for o in range(max(h,N//8+1),N//5+1):
            z=bisect_right(D,o)
            if min(a,o-h)+b+z>=o:cand.append((N,o,h))
    return cand
from medium import START
phi=sieve(START)
xs=[n for n in range(4,START) if point(n,False)]
print('N <',START,'coarse survivors',xs)
ys=[p for n in xs for p in point(n,True)]
print('after exact residue paths',ys)
assert ys==[(10,2,2),(11,2,2)]
for N,o,h in ys:
    possible=[s for s in range(2,2*N,2) if (3*s>2*N or s%4==0)
              and cap(N,s,phi[s//2],True)<=o]
    assert possible==[4,12]
    paths=[[b for b in range(N-1,2*N+1) if b%4==i] for i in (1,3)]
    assert all(len(p)==3 for p in paths)
    assert paths[1]==[11,15,19] and phi[6]==4
    print('N',N,'even holes',possible,'forced middle odd rows',
          [p[1] for p in paths],'gcd(15,12)=',gcd(15,12))
print('short arithmetic TEST OK')
