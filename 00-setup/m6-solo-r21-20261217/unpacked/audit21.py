"""TEST only. Independent endpoints and circle order via the next pair meeting."""
from fractions import Fraction as F
from math import ceil,floor,gcd
from random import Random
from itertools import combinations
from collections import Counter
from gate21 import slab,window,walk,forge,middle
if not __debug__:raise RuntimeError
rng=Random(20261217)
def allowed(n,V,t,P):
    return all(1<=n*((v*t+p)%1)<=n-1 for v,p in zip(V,P,strict=True))
def first(n,V,L,R,P=None):
    P=P or (0,)*len(V)
    if allowed(n,V,L,P):return L
    z=F(1,n); ans=None
    for v,p in zip(V,P):
        j=ceil(v*L+p-z); u=floor(v*R+p-z)
        while j<=u:
            t=(j+z-p)/v
            if ans!=None and t>=ans:break
            if allowed(n,V,t,P):
                ans=t;break
            j+=1
    return ans
def hitEnd(V,L,R):
    return min([R]+[F(floor((y-x)*L)+1,y-x) for x,y in combinations(sorted(set(V)),2)])
def audit():
    ct=Counter()
    for n in range(2,17):
        for _ in range(160):
            r=rng.randint(1,n//2)
            V=[rng.randint(1,33) for i in range(r)]
            P=[F(rng.randint(-49,49),rng.randint(1,19)) for v in V]
            l=F(rng.randint(-15,15),rng.randint(1,9))
            t,k=walk(n,V,l,P)
            assert l<=t and first(n,V,l,t,P)==t
            ct['walk']+=1;ct['critical']+=int(2*r==n)
            ct['max_steps']=max(ct['max_steps'],k)
    print('walk',dict(ct))
    ct=Counter()
    for n in range(2,14):
        for _ in range(180):
            V=[rng.randint(1,35) for i in range(n-1)]
            l=F(rng.randint(-10,10),rng.randint(1,12))
            r=l+F(rng.randint(0,12),24)
            t,e,edge=slab(n,V,l,r)
            assert e==hitEnd(V,l,r) and t==first(n,V,l,e)
            ct['slab']+=1
            ct['empty']+=int(t==None)
            lim=1+sum(ceil(abs(x-y)*(r-l)) for x,y in combinations(V,2))
            ans,last,j,_=window(n,V,l,r,lim)
            assert ans==first(n,V,l,r) and (ans!=None or last==r)
            ct['window']+=1;ct['max_slabs']=max(ct['max_slabs'],j)
    print('order',dict(ct))
    ct=Counter()
    for n in range(3,16):
        for _ in range(40):
            k=n//2
            S=sorted(rng.sample(range(1,20),n-1-k))
            from gate21 import horizon
            Y=ceil(n*(n-1)*horizon(n,k)*S[-1]/2)
            V=S+[Y+i*i for i in range(k)]
            t,(flag,s,j,(l,r,c))=middle(V)
            assert flag and t is not None and allowed(n,V,t,[0]*(n-1))
            ct['guaranteed']+=1;ct['evenN']+=int(n%2==0)
    print('middle',dict(ct))
    for n in (4,5,6,7,8):
        ct=Counter();miss=None
        for V in combinations(range(1,15),n-1):
            if gcd(*V)!=1:continue
            t,name,meta=forge(V)
            if t is not None:
                assert 0<t<1 and allowed(n,V,t,[0]*(n-1))
                if name in ('order','full-order'):assert first(n,V,F(0),t)==t
            elif miss==None:miss=(V,first(n,V,F(0),F(1,2)))
            ct[name]+=1
        print('fixed domain',n,sum(ct.values()),dict(ct),'first miss',miss)
    for V in ([-2],[6,-12,6,18],[5,17,20,24],[12782735067,52956711763,74098394437,96015415931,118158868381,129859329600]):
        t,name,meta=forge(V)
        assert t and allowed(len(V)+1,V,t,[0]*len(V))
        if min(V)>0: assert first(len(V)+1,V,F(0),t)==t
        print('exit',V,t,name,meta)
if __name__=='__main__':audit()


if __name__=='__main__':
    for V in ((8,23,34,98),(6,24,28,106,193),(4,19,44,53,71,106),(7,36,61,89,105,143,165)):
        n=len(V)+1
        t,name,meta=forge(V)
        assert t is None and name=='OPEN'
        f=first(n,V,F(0),F(1,2))
        assert f and f>meta[1]
        print("OPEN",V,"through",meta[1],"first",f)
