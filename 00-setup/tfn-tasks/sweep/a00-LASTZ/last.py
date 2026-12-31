"""PT-019 LASTZ. Integer-only. Default search is sufficient, not complete."""
from math import gcd
from argparse import ArgumentParser
from json import dumps
from solve import certificate, check

def left(n,q,H,A,w):
    # Targets are values of the slot, not values of a.
    P=n*H
    j,r=divmod(A*w,P)
    out={0,q-1}
    if P+r<q*H:out.add(1)
    elif 2*P<q*H+r:out.add(q-2)
    out.discard(j%q)
    return out

def shifted(n,V,q,H,A):
    assert 3<=q and 2*q<=3*n and H>0 and 0<=A<n*H
    assert all(gcd(q,w)==1 for w in V)
    labels=set()
    budget=0
    for w in V:
        t=left(n,q,H,A,w)
        budget+=len(t)
        j=A*w//(n*H)
        labels.update((z-j)*pow(w,-1,q)%q for z in t)
    out=sorted(set(range(1,q))-labels)
    return budget,out

def sector(n,V):
    for q in range(3*n//2,n,-1):
        if any(gcd(q,w)>1 for w in V):continue
        A=q-n
        for H in V:
            b,free=shifted(n,V,q,H,A)
            if free:
                a=free[0]
                return n*H*a+A,n*H*q,dict(rule='sector',q=q,H=H,A=A,label=a,
                    budget=b,quota=b<q-1,free=len(free))

def blocked(n,V,a,D,w):
    r=a*w%D
    z=(D-n*r) if n*r<D else (n*D+D-n*r)
    guard=any((n-1)*min(a*v%D,-a*v%D)>=D and
              n*(D-a*v%D)*w<D*w+z*v for v in V)
    return guard,(n*w*a+z)%(n*w*D),n*w*D

def mass(n,V,D):
    # Eligible and trapped counts with an indicator for "at least one trap".
    total=0; excess=0; risk=0; answer=None
    for a in range(D):
        rows=[v for v in V if (n-1)*min(a*v%D,-a*v%D)<D]
        total+=len(rows)
        excess+=max(0,sum(a*v%D==0 for v in rows)-2)
        trap=False
        if not rows and answer is None:answer=(a,D,dict(rule='all',anchor=[a,D]))
        for w in rows:
            if n*min(a*w%D,-a*w%D)>=D:
                if len(rows)==1 and answer is None:answer=(a,D,dict(rule='direct',anchor=[a,D],row=w))
                continue
            x,p,d=blocked(n,V,a,D,w)
            y,r,f=blocked(n,V,D-a,D,w)
            if x and y:trap=True;break
            if len(rows)==1 and answer is None:
                ans=(p,d) if not x else (f-r,f)
                answer=(*ans,dict(rule='exit',row=w,anchor=[a,D],sign='+' if not x else '-'))
        risk+=int(trap)
    gain=2*D+excess-total-risk
    if gain>0:assert answer is not None
    if answer:
        assert check(n,V,answer[0],answer[1])
        answer[2].update(gain=gain)
    return (total,excess,risk,gain),answer

def solve(n,V):
    if n<2 or len(V)!=n-1 or not all(isinstance(w,int) and w!=0 for w in V):
        raise ValueError('Require N>=2 and N-1 nonzero integer speeds.')
    g=gcd(*V);U=sorted(abs(w)//g for w in V)
    def finish(a,d,t):
        return dict(N=n,gcd=g,status='PASS',**t,**certificate(n,V,a,d*g))
    if n==2:return finish(1,2,dict(rule='single'))
    for j in (1,2,3,4):
        if sum(w%(j*(n-1))==0 for w in U)>=2:continue
        _,result=mass(n,U,j*(n-1))
        if result:return finish(*result)
    result=sector(n,U)
    if result:return finish(*result)
    # The remaining small denominators give additional anchors.
    for d in range(2,4*n+1):
        if sum(w%d==0 for w in U)>=2:continue
        if d in {j*(n-1) for j in (1,2,3,4)}:continue
        _,result=mass(n,U,d)
        if result:return finish(*result)
    return dict(N=n,gcd=g,status='OPEN')

if __name__=='__main__':
    p=ArgumentParser(description=__doc__)
    p.add_argument('N',type=int);p.add_argument('V',nargs='+',type=int)
    a=p.parse_args()
    print(dumps(solve(a.N,a.V),indent=2))
