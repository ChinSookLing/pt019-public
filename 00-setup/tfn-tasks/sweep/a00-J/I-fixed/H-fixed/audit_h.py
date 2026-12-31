"""A00, 2026-12-26. Independent audit using closed components.
Input only: A02 Opus 152-row table. No mother-time search beyond this list.
Python 3.10+ standard library. Run without -O.
"""
from ast import literal_eval
from bisect import bisect_left
from collections import Counter
from csv import DictReader
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm, floor, ceil
from pathlib import Path

def intersect(S,T):
    a=b=0
    while a<len(S) and b<len(T):
        l,r=S[a]; h,k=T[b]
        if max(l,h)<=min(r,k): yield max(l,h),min(r,k)
        if r<=k:a+=1
        if k<=r:b+=1

def cells(V,n):
    Q=n*lcm(*V)
    I=[(0,Q)]
    for v in sorted(set(V)):
        w=Q//v; e=w//n
        I=list(intersect(I,[(k*w+e,(k+1)*w-e) for k in range(v)]))
    return Q,I

def merges(V,A):
    out=set()
    for i,j in combinations(range(len(V)),2):
        h,g=A[j]-A[i],V[i]-V[j]
        f=gcd(h,g)
        for z in (1,-1):
            c,d=z*h//f,z*g//f
            W=tuple(c*v+d*a for v,a in zip(V,A))
            if min(W)>0:
                assert len(set(W))<len(V) and gcd(c,d)==1
                out.add((c,d,W))
    return sorted(out)

def records(V,A):
    out=[]
    for c,d,W in merges(V,A):
        q,H=cells(W,len(V))
        assert H
        for l,r in H:
            n=tuple(w*l//q for w in W)
            assert n==tuple(w*r//q for w in W)
            for u in sorted({F(l,q),F(r,q)}):
                out.append((d*u,n,c,d,u))
    return sorted(out)

def linear(V,A,n): # independent real b projection via all pairs
    N=len(V)+1;lo=[];hi=[]
    for v,a,x in zip(V,A,n):
        for w,f,y in zip(V,A,n):
            D=N*(w*a-v*f)
            H=w*(N*x+1)-v*(N*(y+1)-1)
            if D: (lo if D>0 else hi).append(F(H,D))
            else: assert H<=0
    return max(lo),min(hi)

def col(V,A):
    return any(ceil(l)<=floor(r) for l,r in
        (linear(V,A,n) for n in {e[1] for e in records(V,A)}))

def inspect(V):
    N=len(V)+1; A=tuple((v+1)//3 for v in V)
    R=records(V,A)
    Q,I=cells(V,N)
    assert I
    _,strict_child=cells(V,N-1)
    assert not strict_child
    tight=all(l==r for l,r in I)
    isolated=any(l==r for l,r in I)
    G=tuple(Q//(N*v) for v in V)
    assert R
    ds=set(z[3] for z in R)
    Ys=[z[0] for z in R]
    if not any(y.denominator==1 for y in Ys):
        P=(len(ds)==1 and next(iter(ds))%2==1 and
           all(abs(d*(2*u-1))<1 for y,n,c,d,u in R))
        assert (floor(min(Ys))==floor(max(Ys)))==P
    def p(n,b): return tuple(x-b*a for x,a in zip(n,A))
    def lo(h):return max(g*(N*u+1) for g,u in zip(G,h))
    def hi(h):return min(g*(N*(u+1)-1) for g,u in zip(G,h))
    Z=Counter(); ends=[r for l,r in I]
    for s,t in combinations(R,2):
        for b in range(floor(s[0])+1,ceil(t[0])):
            Z['all']+=1
            a=p(s[1],b);h=p(t[1],b)
            L=lo(map(min,a,h));U=hi(map(max,a,h))
            assert L<U
            # All parent components meeting the closed window, including shifts.
            intervals=[]
            for i in range(L//Q,U//Q+1):
                j=bisect_left(ends,L-i*Q)
                for l,r in I[j:]:
                    if l+i*Q>U:break
                    intervals.append((max(l+i*Q,L),min(r+i*Q,U)))
            if not intervals:continue
            assert all(x<=y for x,y in intervals)
            Z['hit']+=1
            x=intervals[0][0]
            if tuple(v*x//Q for v in V) in (a,h):Z['first']+=1
            if lo(a)<=hi(a) or lo(h)<=hi(h):Z['own']+=1
            if all(x==y for x,y in intervals):
                ep=any(x in (L,U) for x,y in intervals)
                inner=any(L<x<U for x,y in intervals)
                Z['both' if ep and inner else 'end' if ep else 'inner']+=1
                Z['first-end' if intervals[0][0] in (L,U) else 'first-inner']+=1
    return Z,tight,isolated,len(R),ds

def guard():
    V=(1,2,3,5); A=(0,1,1,2)
    W=merges(V,A)
    assert W==[(1,-1,(1,1,2,3))]
    tab=records(V,A)
    assert {row[-1] for row in tab}=={F(1,4),F(3,4)}
    assert all(-1<row[0]<0 for row in tab)
    print('W1-prime outside M<beta',[(row[-1],linear(V,A,row[1])) for row in tab])
    assert not col(V,A) and col(V,(0,0,0,1))
    assert cells(V,4)==(120,[(30,30),(90,90)])
    V=(1,3,4,5,7,13,18); A=tuple((v+1)//3 for v in V)
    s,t=[next(row for row in records(V,A) if row[2:]==params) for params in
        [(1,-2,F(6,7)),(1,-1,F(31,42))]]
    assert s[0]<-1<t[0]
    a,h=[tuple(x+y for x,y in zip(A,row[1])) for row in (s,t)]
    def left(z):return max((n+F(1,8))/v for v,n in zip(V,z))
    def right(z):return min((n+F(7,8))/v for v,n in zip(V,z))
    assert (left(map(min,a,h)),right(map(max,a,h)))==(F(5,8),F(119,144))
    assert (left(h),right(h))==(F(33,40),F(119,144))
    for u in [F(5,8),F(33,40)]:
        assert all(8*min(v*u%1,-v*u%1)>=1 for v in V)
    print('same window, second record',h,left(h),right(h))

    V=(1,2,3,4,5,7,12); A=tuple((v+1)//3 for v in V)
    assert merges(V,A)==[(1,-1,(1,1,2,3,3,5,8))]
    for n,vs in [(7,V[:-1]),(8,V[:-1]),(8,V)]:
        q,H=cells(vs,n)
        print('eight-runner',n,vs,[(str(F(l,q)),str(F(r,q))) for l,r in H])
    assert not eb_direct(V)
    W=merges(V,A)[0][2]
    assert all(1<=w%7<=6 for w in W)
    assert all(1<=v-8*(w//7)<=7 for v,w in zip(V,W))
    assert all(F(15,8)<12*x<F(17,8) for x in (F(9,56),F(7,40)))
    print('guard OK')


def eb_direct(V):
    # W for this direction repeats a retained row. On the other rows
    # extend each beta cell to theta with the same circle counts.
    N=len(V)+1; B=V[-1]; C=V[:-1]
    q,I=cells(C,N-1)
    for l,r in I:
        p=tuple(v*l//q for v in C)
        lo=max(F(N*x+1,N*v) for x,v in zip(p,C))
        hi=min(F(N*x+N-1,N*v) for x,v in zip(p,C))
        assert lo<=F(l,q)<=F(r,q)<=hi
        a=floor(B*lo+F(1,N))
        if not (F(N*a-1,N*B)<lo and hi<F(N*a+1,N*B)):
            return True
    return False

def strip(V):
    N=len(V)+1;m=N-1
    A=tuple((v+1)//3 for v in V)
    Hs=set()
    for y,n,c,d,u in records(V,A):
        l,r=linear(V,A,n)
        # Extreme-neighbour rule: some integer iff at least one neighbour.
        near={floor(y),ceil(y)}
        assert (ceil(l)<=r)==any(l<=b<=r for b in near)
        for b in range(ceil(l),floor(r)+1):
            p=tuple(x-b*a for x,a in zip(n,A))
            vmin,i,j=min((F(V[i]*(p[j]+1)-V[j]*p[i],V[i]+V[j]),i,j)
                      for i,j in product(range(m-1),repeat=2))
            H=V[i]*(p[j]+1)-V[j]*p[i]
            S=V[i]+V[j]
            D=V[j]*A[i]-V[i]*A[j]
            assert F(1,N)<=vmin<F(1,m)
            assert 1<=S-m*H<=H and (y-b)*D>0
            Hs.add(vmin)
    assert Hs
    return ' '.join(map(str,sorted(Hs)))

if __name__=='__main__':
    guard()
    C=Counter(); ds0=Counter();noown=[];zeroeb=[];full=Counter();iso=Counter()
    with open(Path(__file__).with_name('w1_table.csv'),encoding='utf8') as f:
        rows=list(DictReader(f))
    assert len(set(row['V'] for row in rows))==len(rows)==152
    for row in rows:
        V=literal_eval(row['V']);N=len(V)+1
        A=tuple((v+1)//3 for v in V)
        Z,tight,isol,r,ds=inspect(V)
        assert (r,Z['all'],Z['hit'])==tuple(int(row[k]) for k in ['records','windows','W1_windows'])
        assert (row['W1']=='True')==bool(Z['hit'])
        assert (row['sol_cell_is_record']=='True')==bool(Z['first'])
        assert (row['single_record_C']=='True')==col(V,A)
        assert tight==(F(row['M'])==F(1,N))
        C.update(['in'])
        if col(V,A):C['C']+=1
        eb=col(V,(0,)*(N-2)+(1,))
        assert eb==eb_direct(V)
        if not eb:
            zeroeb.append(V)
            print('eB fail',V,'window count',Z['all'],'retained heights for C3 hits',strip(V))
        if not Z['all']:ds0[tuple(sorted(ds))]+=1
        if Z['hit'] and not Z['own']:noown.append(V)
        for key in ('all','hit','first','own'):C[key]+=bool(Z[key])
        if tight:
            C['tight']+=1;C['tight-empty']+=not Z['all']
            if Z['all']: print('tight',V,sorted(Z.items()))
        if isol:
            C['isol']+=1;C['isol-empty']+=not Z['all']
            iso.update(Z)
        full.update(Z)
    print('input counts',sorted(C.items()))
    print('labelled windows', sorted(full.items()))
    print('windowless d',sorted(ds0.items()))
    print('no same record in any successful window',noown)
    print('e_B failures',zeroeb)
    assert len(zeroeb)==7 and len(noown)==2 and len(ds0)==2
    assert C==Counter({'C':152,'in':152,'all':104,'hit':104,'own':102,'first':101,
                      'tight':12,'tight-empty':9,'isol':95,'isol-empty':35})
    print('all assertions OK')
