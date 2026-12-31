"""PT-019 G2. Exact rational local certificates and two small height bounds."""
from fractions import Fraction as F
from math import gcd
from itertools import combinations, permutations
from collections import Counter

X=(1,2,3,5,7,8,12)
Y=(2,5,7,12,17,19)

def peak(V):
    # A peak below 1/2 has an increasing and a decreasing active row.
    # At 1/2 every row has a corner. Include those times too.
    den={v+w for v,w in combinations(V,2)} | {2*v for v in V}
    return max((min(min(v*a%q,-v*a%q) for v in V)*F(1,q),-F(a,q))
               for q in den for a in range(1,q//2+1))

def rad(V,A):
    n,d=0,1
    for i in range(len(V)):
        for j in range(i):
            x,y=abs(V[i]*A[j]-V[j]*A[i]),V[i]+V[j]
            if x*d>n*y:n,d=x,y
    return F(n,d)

def div(V,A):
    return gcd(*(v*b-w*a for (v,a),(w,b) in combinations(zip(V,A),2)))

def dirs(V):
    # All nearest-integer words, grouped at simultaneous half-integers.
    events={}
    for j,v in enumerate(V):
        for k in range(v//2):
            events.setdefault(F(2*k+1,2*v),[]).append(j)
    A=[0]*len(V);L=[]
    for t in sorted(events):
        for j in events[t]:A[j]+=1
        r=rad(V,A)
        assert 0<r<F(1,2)
        L.append((r,tuple(A)))
    return sorted(L)

def merges(V,A):
    W=set()
    for i,j in combinations(range(len(V)),2):
        c,d=A[j]-A[i],V[i]-V[j]
        g=gcd(c,d);c//=g;d//=g
        Z=tuple(c*v+d*a for v,a in zip(V,A))
        if max(Z)<0:c,d,Z=-c,-d,tuple(-z for z in Z)
        if min(Z)>0:W.add((c,d,Z))
    assert W
    return sorted(W)

def words(Z,m):
    seen=set()
    for z in sorted(set(Z)):
        q=m*z
        for k in range(z):
            p=m*k+1
            if all(z<=w*p%q<=q-z for w in Z):
                n=tuple(w*p//q for w in Z)
                if n in seen:continue
                seen.add(n)
                yield p,q,n

def lifts(V,A):
    # Independent of computing F/D extrema. Try the adjacent two integers.
    N=len(V)+1
    for c,d,Z in merges(V,A):
        for p,q,n in words(Z,N-1):
            for b in (d*p//q,d*p//q+1):
                low,lv,up,uv=None,1,None,1
                for v,a,k in zip(V,A,n):
                    l=(k-a*b)*N+1; r=l+N-2
                    if low is None or l*lv>low*v:low,lv=l,v
                    if up is None or r*uv<up*v:up,uv=r,v
                    if low*uv>up*lv:break
                else:
                    return (c,d,Z,F(p,q),n,b,F(low,N*lv))
    return None

def entry(V,A,n):
    N=len(V)+1;L=[];R=[]
    for i,j in permutations(range(len(V)),2):
        v,w=V[i],V[j]
        D=w*A[i]-v*A[j]
        H=w*(N*n[i]+1)-v*(N*n[j]+N-1)
        if D:(L if D>0 else R).append((F(H,N*D),v,w))
        else:assert H<=0
    return max(L),min(R)

def print_table(V):
    N=len(V)+1
    L=dirs(V)
    M,nt=peak(V)
    assert (M,-nt)==((F(2,13),F(3,13)) if V==X else (F(5,31),F(3,31)))
    print("V",V,"M",M,"at",-nt,"directions",len(L))
    assert L[0][0]<L[1][0]<L[2][0]
    if V==Y:
        assert L[1][1]==tuple(v-2*a for v,a in zip(V,L[0][1]))
    else:
        assert V[0]*(L[0][1][1]*L[1][1][4]-L[1][1][1]*L[0][1][4])==1
        assert L[0][1][0]==L[1][1][0]==0
    for r,A in L[:2]:
        assert not lifts(V,A)
        C=merges(V,A)
        assert len(C)==1
        c,d,Z=C[0]
        print(' A',A,'radius',r,'(c,d)',(c,d),'Z',Z)
        for p,q,n in sorted(words(Z,N-1),key=lambda z:F(z[0],z[1])):
            u=F(p,q)
            y=min(F((N-1)*(k+1)-1,(N-1)*z) for k,z in zip(n,Z))
            assert u<=y
            (l,v,w),(h,s,t)=entry(V,A,n)
            assert l<=h and l//1+1>h and {v,w}!={s,t}
            print(' ',u,y,''.join(map(str,n)),l,(v,w),h,(s,t))
    for r,A in L:
        if r==L[2][0]:
            z=lifts(V,A);assert z
            print(" success",r,A,z)
    # Verify all positive primitive merge rays give the same primitive parent
    # direction on reconstruction. Also test the exact projected intervals.
    parent={a for _,a in L if div(V,a)==1}
    rays=set()
    for _,A in L:
        for c,d,Z0 in merges(V,A):
            sz=gcd(*Z0)
            Z=tuple(z//sz for z in Z0)
            rays.add(Z)
    seen=set(); hits=0
    for Z in sorted(rays):
        g=div(V,Z)
        assert 0<g and 2*rad(V,Z)<g and 2*max(Z)<3*max(V)
        c,=[s for s in range(g) if all((z-s*v)%g==0 for z,v in zip(Z,V))]
        A=tuple((z-c*v)//g for z,v in zip(Z,V))
        assert div(V,A)==1 and gcd(c,g)==1
        match=[a for a in parent if any(len({F(ai-s*bi,v) for ai,bi,v in zip(A,a,V)})==1 for s in (1,-1))]
        assert len(match)==1
        seen.add(match[0])
        for p,q,n in words(Z,N-1):
            lo,hi=entry(V,Z,n);l,r=entry(V,A,n)
            assert g*lo[0]==l[0] and g*hi[0]==r[0]
            if -((-l[0])//1)<=r[0]:
                hits+=1
                assert lifts(V,match[0])
    assert seen==parent and hits
    print('primitive directions',len(parent),'primitive child rays',len(rays),'grid hits',hits)

def fails(V):
    L=dirs(V)
    assert len(L)>=2
    r=L[1][0]
    # Classify a failure even if only some tie ordering would fail.
    count=0;success=False
    for s,a in L:
        if s>r:break
        if lifts(V,a):
            if s<r:return False,False
            success=True
        else:count+=1
    return count>=2,not success

def broad():
    num=Counter();bad=[];ties=[]
    for N in range(4,14):
        for V in combinations(range(1,13),N-1):
            if gcd(*V)>1 or all(v%2 for v in V):continue
            num[N]+=1
            any_fail,all_fail=fails(V)
            if any_fail:ties.append(V)
            if all_fail:bad.append(V)
    assert ties==bad==[X]
    print('B<=12 normalized mixed, N:count',sorted(num.items()),'total',sum(num.values()),'fails',bad)

def values(bits):
    while bits:
        one=bits&-bits
        yield one.bit_length()
        bits-=one

def mask(rows):
    return sum(1<<(v-1) for v in rows)

def candidates(B,m):
    # Any V with M<1/m hits all these sets. At a node branch on the
    # first selected row in a missing set. No choice is used twice.
    rows=range(1,B+1)
    obligations=set()
    for q in range(2,2*B+1):
        for j in range(1,q//2+1):
            if gcd(j,q)==1:
                obligations.add(mask(v for v in rows if m*min(j*v%q,-j*v%q)<q))
    def rec(chosen,allowed,pending):
        rem=m-chosen.bit_count()
        if allowed.bit_count()<rem:return
        if not pending:
            for add in combinations(values(allowed),rem):
                yield tuple(values(chosen|mask(add)))
            return
        if rem==0:return
        pivot=min((s&allowed for s in pending),key=int.bit_count)
        for v in values(pivot):
            a=1<<(v-1);allowed^=a
            yield from rec(chosen|a,allowed,[s for s in pending if not s&a])
    yield from rec(0,(1<<B)-1,sorted(obligations))

def narrow():
    num=Counter();bad=[];ties=[];seen=set()
    for N in range(4,21):
        for V in candidates(19,N-1):
            assert V not in seen;seen.add(V)
            if gcd(*V)>1 or all(v%2 for v in V):continue
            M,_=peak(V)
            assert F(1,N)<=M<F(1,N-1)
            num[N]+=1
            any_fail,all_fail=fails(V)
            if any_fail:ties.append(V)
            if all_fail:bad.append(V)
    assert ties==bad==[Y]
    print('B<=19 narrow, N:count',sorted(num.items()),'total',sum(num.values()),'fails',bad)

def two_independent():
    # Compressed check for k=2. Do not enumerate a large speed list.
    from math import prod
    P=prod(p for p in range(2,289) if all(p%d for d in range(2,p)))
    N=32+P
    assert N>12*9*33
    u=F(3*(N-2),(N-1)*(2*N-1))
    assert u>=F(1,N-1) and u*((2*N-1)//3)==1-F(1,N-1)
    for i,a in enumerate([2,32],1):
        m=3**i;B=m*(N-a)
        assert all(gcd(N-a,z)>1 for z in range(2,m*a+1))
        assert m-1+F(1,N-1)<=2*B//3*u<=m-F(1,N-1)
        for s in [1,2]:
            err=abs(F(B,3**s*N)-(3**(i-s) if i>=s else 0))
            assert err<F(1,3)
    print("k=2 compressed arithmetic OK; number of digits in N",len(str(N)))

if __name__=='__main__':
    print_table(X);print_table(Y);broad();narrow();two_independent()
