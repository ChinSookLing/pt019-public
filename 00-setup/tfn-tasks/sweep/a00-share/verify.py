"""Independent checking with integer and rational arithmetic, no solver."""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, isqrt, prod
from pathlib import Path

def factors(s):
    v=s
    for j in range(2,isqrt(s)+1):
        if v%j: continue
        if j>=5: yield j
        while v%j==0:v//=j
    if v>=5:yield v

def constants():
    ps=[p for p in range(5,101) if all(p%k for k in range(2,isqrt(p)+1))]
    R=prod(1+(F(p,p-1)**12-1)/p for p in ps)
    assert R<12 and 12*F(101,100)**11<14 and R*F(100,86)<16
    m=65536
    assert 39*8**2<=m and 39*16**2<=2*5*7*11*13
    assert 8*m < 4**12 and 512<F(27,16)**12
    assert F(m,72)>2 and (F(m,72)-2)**2>F(4*m,39)
    gap=F(16,18*27)-F(1,32)
    assert gap>0 and gap**2>F(4,39*m)
    for v in (gap-F(1,2500),F(1,288)-F(1,2**39)-F(1,2500)):
        assert v>0 and v*v>F(4,39*m)
    assert 8<F(11,9)**12
    assert F(1,22)-F(2,2**14)-F(2,6*64)>F(3,100)
    assert 2**43 < 16**12
    print('Euler (floor=1/1000):',int(R*1000),'large-N comparisons OK')

def certificate():
    # For 64*a <= N < 65536 and 2*s <= N,
    #   N <= 18*r_s*(f_s+c_s*a)
    # implies N*(1/(18*r_s)-c_s/64) <= f_s.
    # Use integer cross-products with trial division, separate from generator.
    C={}
    for s in range(1,32768):
        p=list(factors(s))
        rnum=prod(p)
        rden=prod(k-1 for k in p)
        f=(2 if s&1 else 1)*(2**len(p))
        c=1 if s&1 else 2
        if max(64,2*s)*(64*rden-c*18*rnum)<=f*64*18*rnum:
            C[s]=(rnum,rden,f,c)
    print('candidate holes',len(C))
    targets={}
    census={}
    for a in range(1,min(1023,len(C))+1):
        J={}
        for s,(x,y,f,c) in C.items():
            lo=max(2*s,64*a)
            hi=min(65535,18*x*(f+c*a)//y)
            if lo<=hi:J[a,s]=(lo,hi)
        if len(J)>=a:
            targets.update(J)
            census[a]=len(J)
    print('a: potential holes before matching',census)
    M=defaultdict(list)
    boundary=[]
    edges=0
    for line in Path('segments.txt').read_text().splitlines():
        if line.startswith('#'): continue
        a,s,l,r,*bs=map(int,line.split())
        assert (a,s) in targets and l<=r and l>=64*a and l>=2*s
        assert len(bs)==(a if s%2 else 2*a)+1
        used=set()
        for b in bs:
            d=b+s
            assert b>r and 3*b<=4*l and d<2*l and gcd(b,d)==1
            if 3*b==4*l:
                assert l==r and s%2==1 and 3*s>l
                boundary.append((a,s,l,b,d))
            assert not used.intersection((b,d))
            used.update((b,d))
            if s%2: assert b%4==0
            else: assert b%2==1
            assert d%2==1 and (2*d<=3*l or d%3!=0)
            # For all n in [l,r], 3*b<4*n OR b=4*n/3 with 3*s>n.
            # This implies (2*b+s < 3*n) or (b+2*s > 2*n).
            # Also check directly there is no integer n failing both.
            assert max(l,(b+2*s+1)//2)>min(r,(2*b+s)//3)
            edges+=1
        M[a,s].append((l,r))
    assert set(M)==set(targets)
    for key,(lo,hi) in targets.items():
        for l,r in sorted(M[key]):
            assert l==lo
            lo=r+1
        assert lo==hi+1
    print('ranges',len(targets),'segments',sum(map(len,M.values())),'edges',edges,'boundary',boundary)

def dist(v,t):
    a,q=t.numerator,t.denominator
    return F(min(a*v%q,-a*v%q),q)

def exact(V):
    # Endpoint-intersection check for designated examples only.
    best=F(0)
    ts=set()
    for q in {u+v for u in V for v in V}:
        for k in range(1,q):
            t=F(k,q)
            z=min(dist(v,t) for v in V)
            if z>best:best=z;ts.clear()
            if z==best:ts.add(t)
    return best,ts

def example(m,offsets):
    D={m-i for i in offsets}
    V=(set(range(1,m))-D)|{2*b for b in D}
    assert len(V)==m-1
    return V

def tests():
    for m,ds in [(12,[]),(12,[2]),(14,[2]),(74,[2,4]),(14,[3,2])]:
        C=example(m,ds)
        M,ts=exact(C)
        cond=all(3*i<m and all(gcd(m-i,x)>1 for x in range(i,2*i+1)) for i in ds)
        assert (M==F(1,m))==cond
        if cond:assert ts=={F(k,m) for k in range(1,m) if gcd(k,m)==1}
        print('m',m,'offsets',ds,'M',M,'maximizers',len(ts))
    # Two odd-hole steps: 59 -> 63. At q=126 the other replacement blocks.
    n=64
    V=example(n,[5,1])
    for b,x in [(59,8),(63,1)]:
        q=2*b+x
        t=F(pow(b,-1,q),q)
        bad=sorted(v for v in V if dist(v,t)<=F(1,n))
        assert bad==([126] if b==59 else [])
        print('chain b',b,'q',q,'time',t,'weak-blockers',bad)
    # Prime power tight task followed by one arbitrary extra row.
    m=2**14
    C=example(m,[4])
    assert all(gcd(m-4,x)>1 for x in range(4,9))
    for g,B in [(1,3*m),(1,m),(1,3*m+1),(6,3*m*6+1),(6,3*m*6)]:
        N=m+1
        if B%g:
            t=next((F(1,m)+j)/g for j in range(g) if dist(B,(F(1,m)+j)/g)>=F(1,4))
        else:
            v=B//g
            if v%m:x=F(1,m)
            elif v==m:x=F(1,N)
            else:x=F(1,m)-F(1,N*v)
            t=x/g
        V={g*u for u in C}|{B}
        val=min(dist(v,t) for v in V)
        assert val>=F(1,N)
        print('pin',m,'scale',g,'added',B,'t',t,'minimum',val)
    # Disjoint matching at (1,4), with a deliberately failed small-denominator test.
    n=480
    r=n//48
    pairs=[(b,b+1) for b in range(n+4,64*r,4)]
    pairs.extend((b,b+4) for b in range(64*r+3,72*r-4) if (b-64*r)%8 in (3,5))
    assert len(pairs)==6*r-2 and len({x for pair in pairs for x in pair})==2*len(pairs)
    assert all(gcd(b,d)==1 and b+d<3*n for b,d in pairs)
    A={1,4}|set(range(131,186))
    assert len(A)==57
    V=(set(range(1,n//2+1))-A)|set(range(n+2,2*n+1,2))|set(range(n+1,n+114,2))
    V.remove(484)  # 242 is still covered by 726; 121 is retained.
    assert len(V)==n-1 and all(any(v%q==0 for v in V) for q in range(2,n+1))
    b,d=next((b,d) for b,d in pairs if b not in V and d not in V)
    t=F(pow(b,-1,b+d),b+d)
    val=min(dist(v,t) for v in V)
    assert val>F(1,n)
    print('joint a',len(A),'edges',len(pairs),'free pair',b,d,'time',t,'minimum',val)

    # Four rows above 2N, including the exact 5N/2 endpoint.
    n=65536
    Y=set(range(5*n//2-3,5*n//2+1))
    V=set(range(1025,n+1020))|Y
    assert len(V)==n-1 and len(Y)*15000<=n and (n//2**10)<=1024<=n//64
    assert len(set(range(1,n//2+1))-V)==1024
    b=n+1024
    q=2*b+1
    assert not {b,b+1}.intersection(V) and q<3*n
    for y in sorted(Y):
        denoms=[u for u in (3*y-1,3*y,3*y+1) if u%4==0 and 3*n<2*(u//4)<4*n]
        assert len(denoms)<=1
        assert y not in (q,q-1,q+1)
    t=F(pow(b,-1,q),q)
    val=min(dist(v,t) for v in V)
    assert val>F(1,n)
    print('over 2N',n,'height',max(V),'extra',len(Y),'time',t,'minimum',val)

if __name__=='__main__':
    assert __debug__
    constants();certificate();tests()
