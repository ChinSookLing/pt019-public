"""PT-019 A00. All arithmetic used for decisions is rational or integral."""
from fractions import Fraction as F
from math import ceil, floor, gcd, lcm
from collections import Counter
from functools import reduce

from data import cases
def dist(t): return min(t%1,(-t)%1)

# Forward calculation. Generate only beta cells of one/two deletions.
def closed(V,z):
    ans=[(F(0),F(1),())]
    for v in V:
        nxt=[]
        for l,r,p in ans:
            for a in range(ceil(v*l-1+z),floor(v*r-z)+1):
                s,t=max(l,(a+z)/v),min(r,(a+1-z)/v)
                if s<=t:nxt.append((s,t,(*p,a)))
        ans=nxt
    return ans

def expand(V,p,z):
    return max((a+z)/v for a,v in zip(p,V)),min((a+1-z)/v for a,v in zip(p,V))

def make(C,N):
    theta,beta=F(1,N),F(1,N-1)
    ref=[expand(C,p,theta) for l,r,p in closed(C,beta)]
    # The deleted retained row j has no beta requirement.
    tabs=[]
    for j in C:
        D=tuple(x for x in C if x!=j)
        for s,t,p in closed(D,beta):
            a,c=expand(D,p,theta)
            for h in range(ceil(j*a-1+theta),floor(j*c-theta)+1):
                l,r=max(a,(h+theta)/j),min(c,(h+1-theta)/j)
                if l<=r:tabs.append((j,l,r,s,t))
    return ref,tabs
def permits(l,r,b,z):
    return ceil(b*l-1+z),floor(b*r-z)
def forward(P,N,b):
    ref,tabs=P
    theta,beta=F(1,N),F(1,N-1)
    A=any(L<=R for L,R in (permits(l,r,b,theta) for l,r in ref))
    B=set()
    for j,l,r,s,t in tabs:
        L,R=permits(l,r,b,theta); U,W=permits(s,t,b,beta)
        if max(L,U)<=min(R,W):B.add(j)
        lo,hi=min(b*r-theta,b*t-beta),max(b*l+theta,b*s+beta)
        assert (max(L,U)>min(R,W))==(floor(lo)+1<hi)
    return A,B

# Reverse check. Cut real time only at home times of the full list,
# and recompute all directed pair comparisons. No beta panel is read.
def reverse(V,N):
    cuts=sorted(set(F(a,v) for v in V for a in range(v+1)))
    good=set(); total=0
    for x,y in zip(cuts,cuts[1:]):
        p=[floor(v*x) for v in V]
        common=set(range(len(V)))
        ok=True
        for i,v in enumerate(V):
            for j,w in enumerate(V):
                H=v*(p[j]+1)-w*p[i]
                if N*H<v+w:ok=False;break
                if (N-1)*H<v+w:common.intersection_update([i,j])
            if not ok:break
        if ok:
            total+=1
            good.update(common)
    return total,good

def check_tables():
    cnt=Counter(); unique=set(); totalC=set(); entries=0
    for V in cases:
        N=len(V)+1
        for v in V:
            C=tuple(a for a in V if a!=v); totalC.add(C)
            P=make(C,N)
            length=max(r-l for l,r in P[0])
            stop=ceil(F(2,N)/length)
            assert length>0
            exc=[]
            for b in range(1,stop):
                A,B=forward(P,N,b)
                W=C+(b,); sol,hit=reverse(W,N)
                expected={i for i,u in enumerate(C) if u in B}
                if A:expected.add(len(C))
                assert sol and hit and hit==expected
                unique.add(tuple(sorted(W)))
                cnt['old' if A else 'exchange']+=1
                if not A:exc.append(b)
            assert forward(P,N,stop)[0]
            entries+=1
            a,ds=forward(P,N,v)
            print('C',C,'v',v,'tail',stop,'needs exchange',exc,'original',a,sorted(ds))
    print('tables with multiplicity',entries,'distinct C',len(totalC),'distinct inputs in finite parts',len(unique),'finite checks',cnt)
    assert (entries,sum(cnt.values()),cnt['exchange'],len(unique))==(46,531,28,450)

def edges(V,N,x):
    p=[floor(v*x) for v in V]
    return {(a,b) for a,i in zip(V,p) for b,j in zip(V,p) if (N-1)*(a*(j+1)-b*i)<a+b}

def families():
    for N,Q in [(16,32),(10,19)]:
        L=lcm(*range(1,N+1))
        d=(N-4)//2 if Q==2*N else (N-2)//2
        plus=tuple(k*Q+2 for k in range(1,d+1))
        minus=tuple(k*Q-2 for k in range(1,d+1))
        if Q==2*N:
            other=(3,5,L)
            z=3
            assert L%Q==N
        else:
            H=L*(2*pow(L,-1,Q)%Q)
            plus=plus+(H,);other=();z=2
        V=plus+minus+other
        assert len(set(V))==N-1 and reduce(gcd,V)==1
        assert all(any(v%q==0 for v in V) for q in range(2,N+1))
        x=F(1,Q);y=F(z,Q)
        r=min(dist(v*x) for v in V);s=min(dist(v*y) for v in V)
        assert r==F(2,Q) and s>=F(1,N-1)
        E=edges(V,N,x)
        assert E>={(a,b) for a in plus for b in minus}
        print('component',N,'V',sorted(V),'x',x,'min',r,'edges',len(E),'cover at least',d,'y',y,'min',s)
def sample():
    C=(1,3,4,5);N=6;b=9
    I,T=make(C,N)
    print('N6',I,forward((I,T),N,b))
    for j,l,r,s,t in T:
        a,c=permits(l,r,b,F(1,N));d,e=permits(s,t,b,F(1,N-1))
        if max(a,d)<=min(c,e) and l<=F(1,2):
            print('exchange j',j,'I',l,r,'J',s,t,'turn',max(a,d))
    assert forward((I,T),N,b)==(False,{1,5})
if __name__=='__main__':
    sample();families();check_tables()

def bridge_check():
    V=cases[0]
    assert V==(1,3,4,5,9)
    a,f=1,5
    D=(3,4,9)
    x,z,y=F(2,15),F(1,6),F(1,5)
    assert any((l,r)==(x,y) for l,r,p in closed(D,F(1,5)))
    assert all(dist(v*x)>=F(1,5) for v in V if v!=a)
    assert all(dist(v*y)>=F(1,5) for v in V if v!=f)
    assert dist(a*x)<F(1,6) and dist(f*y)<F(1,6)
    assert [ (l,r) for l,r,p in closed(V,F(1,6)) if x<=l<=y ]==[(z,z)]
    assert floor(f*z)==floor(f*x) and floor(a*z)==floor(a*y)
    print('bridge',x,z,y,'J tight recovery',sorted(edges(V,6,z)))
def fork_audit():
    # A local four-row fork can pass while another row forbids
    # the entire prescribed common interval. A positive mask is not a solution.
    Q=16;N=8
    T=(14,18,30,34); x=F(1,Q)
    E=edges(T,N,x)
    assert E=={(18,14),(18,30),(34,14),(34,30)}
    p=tuple(floor(v*x) for v in T)
    assert expand(T,p,F(1,N))==(x,x)
    assert dist(16*x)==0
    print('local fork',T,'time',x,'extra veto',16)
if __name__=='__main__':
    bridge_check();fork_audit()

def winding(C,v,N):
    pts=closed(C,F(1,N-1))
    total=0; d=[]; good=True
    for idx,(l,r,p) in enumerate(pts):
        nl=pts[(idx+1)%len(pts)][0]+int(idx+1==len(pts))
        z=v*(nl-r)
        a=floor(z+F(1,2))
        d.append(a);good &= (N*abs(z-a)<2)
        total+=a
    return good,total,d
if __name__=='__main__':
    for V in cases:
        C,v=V[:-1],V[-1]
        ok,total,d=winding(C,v,len(V)+1)
        assert ok and total==v
        print('fastest-only winding',V,d,total)
