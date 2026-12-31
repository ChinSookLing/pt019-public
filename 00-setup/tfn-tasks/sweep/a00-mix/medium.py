"""Finite totient inequalities by interval bounds. No velocity lists."""
from array import array
from bisect import bisect_right
from functools import lru_cache
from itertools import accumulate

BIG=2**21
START=800
T=1000
def sieve(n):
    a=array('I',range(n+1))
    for p in range(2,n+1):
        if a[p]==p:
            for j in range(p,n+1,p):
                a[j]-=a[j]//p
    for j in range(2,n+1,2):
        a[j]*=2
    return a  # a[j]=phi(2j)

def runs(a,b):
    # Initially intervals of relative width at most 1/64
    while a<=b:
        r=min(b,a+a//64)
        yield a,r
        a=r+1

# Count the three regions above N/2 via sorted index blocks.
class Index:
    def __init__(self,phi):
        self.phi=phi
        self.table={}
    @lru_cache(maxsize=64)
    def sub(self,lo,hi,kind):
        lo,hi=lo+1,hi+1
        step=(1,2,4)[kind]
        start=lo+((0,1,2)[kind]-lo)%step
        def parts():
            x=start
            while x<hi:
                end=min(hi,x-x%1024+1024)
                key=x//1024,kind
                if x%1024<step and end%1024==0:
                    if key not in self.table:
                        self.table[key]=sorted(self.phi[x:end:step])
                    yield self.table[key]
                else:yield sorted(self.phi[x:end:step])
                x=end+(0,1,2)[kind]
        return list(parts())
    def query(self,lo,hi,kind,v):
        return sum(bisect_right(b,v) for b in self.sub(lo,hi,kind))

# Snapshot prefixes of U(2j)=phi(2j)/j at requested ends.
def ends(l,r):
    for k in (l,r):
        for d in (3,4,6,7,12,24,48,96): yield k//d

def prepare(phi,stages):
    pts=sorted({0}|set(x for l,r in stages for x in ends(l,r)))
    hist=[[0]*202 for _ in range(6)]
    snaps={}
    j=0
    for x in pts:
        while j<x:
            j+=1
            g=0 if j%2 else (1 if j%4 else 2)
            for i,w in enumerate((6,7)):
                a=(phi[j]*T+w*j-1)//(w*j)
                hist[2*g+i][min(a,201)]+=1
        snaps[x]=[array('I',accumulate(b)) for b in hist]
    return snaps

def worst(l,r,snap,idx):
    def low(h,g):
        # s=2j<=N/2. For 8|s keep s<=N/3 only.
        end=r//(6 if g==2 else 4)
        x=l//7
        y=r//6
        def diff(a,b,i):
            return snap[b][2*g+i][h]-snap[a][2*g+i][h]
        val=diff(0,x,0)+diff(x,y,1)+diff(y,end,0)
        if g==2:
            for d in (24,96):
                if r//d<l//(d//2):val-=diff(r//d,l//(d//2),0)
        return val
    def cnt(a,b,typej,R):
        return idx.query(a,b,typej,R)
    D=cnt(5*l//12,r//2,0,r//5)+cnt(l//2,r,0,2*r//5)
    mx=-10**9
    # For the small bins sum A as well. For large h the charge o-h suffices.
    for h in (90,100,105,110,112,115,120,125,130,135,140,143,145,150,155,160,165,166,168,170,175,180,185,190,195,200):
        z=h*r//T
        B=low(h,1)+low(h,2)+cnt(l//4,r//3,2,z)
        C=cnt(l//3,5*r//12,0,z)
        lim=lo*l//T+1 if h!=90 else 0
        if h<=130:
            A=low(h,0)+cnt(l//4,r//3,1,z)
            lim=max(lim,l//8+1-A)
        mx=max(mx,B+C+D-lim)
        lo=h
    return mx

def check(big=BIG):
    phi=sieve(big)
    idx=Index(phi)
    stages=list(runs(START,big-1))
    snap=prepare(phi,stages)
    stats=[]; covers=0
    fails=[]
    for lo,hi in stages:
        k=worst(lo,hi,snap,idx)
        if k>=0:fails.append((lo,hi,k))
        else:stats.append(k);covers+=hi-lo+1
    print('first intervals',len(stages),'to refine',len(fails))
    while fails:
        small=[l for l,r,k in fails if l==r]
        assert not small, small
        stages=[p for l,r,k in fails if l<r for p in [(l,(l+r)//2),((l+r)//2+1,r)]]
        if not stages:break
        snap=prepare(phi,stages)
        fails=[]
        for lo,hi in stages:
            k=worst(lo,hi,snap,idx)
            if k>=0:fails.append((lo,hi,k))
            else:stats.append(k);covers+=hi-lo+1
        print('intervals',len(stages),'to refine',len(fails))
    assert covers==big-START and max(stats)<0
    print('blocks',len(stats),'worst difference',max(stats))
if __name__=='__main__':check()
