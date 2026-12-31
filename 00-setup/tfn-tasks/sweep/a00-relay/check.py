"""PT-019 RELAY. Exact finite guards, no search through populations."""
from math import gcd, lcm
from fractions import Fraction as F
if not __debug__: raise RuntimeError('run Python without -O')
def fold(x):return min(x%1,(-x)%1)
def check_time(V,t):
    ls=[fold(v*t) for v in V]
    assert min(ls)>=F(1,len(V)+1)
    return min(ls)
def build(V,closed=False):
    n=len(V)+1
    # A state is (previous speed, current speed, determinant).
    to={v:[] for v in V}
    for i in V:
        for w in V:
            if i==w: continue
            g=gcd(i,w)
            first=(abs(i-w)//(n*g)+1)*g
            hi=(i+w-(0 if closed else 1))//n
            for h in range(first,hi+1,g):
                to[i].append((w,h))
    graph={(w,i,h):set() for i in V for w,h in to[i]}
    for w,i,h in graph:
        for z,j in to[i]:
            num=w*j+z*h
            if num%(i*gcd(w,z)):continue
            c=num//i
            if n*c >= w+z:
                graph[w,i,h].add((i,z,j))
    return graph
def trim(E):
    counts=[]
    A=set(E)
    while True:
        counts.append(len(A))
        B={t for s in A for t in E[s] if t in A}&{s for s in A if E[s]&A}
        if B==A:return counts,A
        A=B
def dist(P):return sum(F(h,w*i) for w,i,h in P)
def ok(P):return (dist(P)*lcm(P[0][0],P[-1][1])).denominator==1
def extension(P):
    return all(ok(P[i:]) for i in range(len(P)))
def exact_times(P,t):
    assert (P[0][0]*t).denominator==1
    for w,i,h in P:
        assert (w*t).denominator==1
        t+=F(h,w*i)
        assert (i*t).denominator==1
    return t
def ap(n):
    N=12*n; L=16*n+1; R=6*n+1
    V=sorted(set(range(1,4*n))|set(range(R,N+1))|set(range(12*n+4,16*n+1,2))|{L})
    assert len(V)==N-1 and gcd(*V)==1 and max(V)<=2*N
    assert all(any(v%d==0 for v in V) for d in range(2,N+1))
    T=F(4,16*n+3)
    assert check_time(V,T)>=F(2,16*n+3)>F(1,N)
    seq=[L]+list(range(16*n,12*n+3,-2))+[R]
    P=list(zip(seq,seq[1:],[1]+[2]*(2*n-2)+[1]))
    assert len(P)==2*n and set(seq)<=set(V)
    for w,i,h in P:
        assert h%gcd(w,i)==0 and abs(w-i)<N*h<w+i
    for (w,i,h),(ii,z,j) in zip(P,P[1:]):
        c=F(w*j+z*h,i)
        assert i==ii and c%gcd(w,z)==0 and (N-1)*c>=w+z
    assert exact_times(P[:-1],F(1,L))==F(1,12*n+4)
    assert exact_times(P[1:],F(1,16*n)+F(1,2))==F(1,2*R)+F(1,2)
    assert not ok(P) and (dist(P)*lcm(L,R))%1==F(1,2)
    print('slip n=',n,'N=',N,'edges=',len(P),'error=1/2','safe=',T,'min=',check_time(V,T))
def main():
    for V,t in [(list(range(1,14)),F(1,14)),([*range(1,12),13,24],F(1,14)),([*range(3,34,3),146,158,170],F(1,45)),([1,104,208,312,416,520,2489],F(37,56))]:
        ct,rest=trim(build(V))
        assert not rest
        print('N=',len(V)+1,'B=',max(V),'trim=',ct,'t=',t,'min=',check_time(V,t))
        if check_time(V,t)==F(1,len(V)+1) and max(V)<=24:
            closed=trim(build(V,True))[1]
            assert closed
            print('  closed graph survivors=',len(closed))
    V=[2,3,5,7,8,9,10,11,12,21,24]
    assert all(any(v%d==0 for v in V) for d in range(2,13))
    E=build(V)
    ct,A=trim(E)
    assert {i for w,i,h in A}==set(V)
    turns=sorted((w,i,z,h,j,(w*j+z*h)//i) for w,i,h in A for _,z,j in E[w,i,h]&A if i==12)
    assert turns==[(5,12,7,1,1,1),(7,12,5,1,1,1)]
    cyc=[(2,24,2),(24,21,3),(21,5,2),(5,12,1),(12,7,1),(7,9,1),(9,11,1),(11,2,1)]
    assert all(b in E[a] for a,b in zip(cyc,cyc[1:]+cyc[:1]))
    assert 10*dist(cyc[:3])==F(2,3)
    assert min(fold(F(v,13)) for v in V if v!=12)>=F(1,11)
    assert check_time(V,F(1,14))==F(1,7)
    print('N=12, trim=',ct,'rows=',len({i for w,i,h in A}),'turns centered on 12=',turns)
    print('cross-block 2,24,21,5: lcm*distance=',10*dist(cyc[:3]),'X12 contains 1/13; safe t=1/14')
    V=[1,3,4,8,10,11,14,18,21,22,24]
    assert all(any(v%d==0 for v in V) for d in range(2,13))
    E=build(V)
    counts,A=trim(E)
    assert counts==[70,42,40]
    for s in A:
        seen={s}
        for r in range(len(A)):
            seen |= {e for t in seen for e in E[t] if e in A}
        assert seen==A
    goodrows={i for w,i,h in A for _,z,j in E[w,i,h]&A if 11*(w*j+z*h)>=i*(w+z)}
    assert goodrows==set(V)
    print('N=12 second case, trim=',counts,'SCC=',len(A),'rows with (3)=',len(goodrows))
    P=[(e,) for e in sorted(A)]
    table=[]
    for k in range(1,17):
        D={p:set() for p in P}
        Q=[p+(e,) for p in P for e in sorted(E[p[-1]]&A) if extension(p+(e,))]
        if k<=4:
            for q in Q:D[q[:-1]].add(q[1:])
            table.append((k,len(P),len(trim(D)[1])))
        if not Q:break
        P=Q
    assert table==[(1,40,40),(2,50,48),(3,58,48),(4,64,0)]
    assert k==15 and not Q
    assert check_time(V,F(2,13))==F(2,13)
    print('edge memory, states, survivors=',table,'length-16 paths=0; 2/13 min=2/13')
    V=[8,35,40,45]
    G=build(V)
    ct,A=trim(G)
    print('N=5, trim=',ct,'t=5/12 min=',check_time(V,F(5,12)))
    print('survivors',sorted(A))
    assert len(A)==8
    f=[(35,40,10),(40,8,8),(8,40,8),(40,35,10)]
    assert all(b in G[a] for a,b in zip(f,f[1:]))
    assert all(ok(f[i:j]) for i in range(4) for j in range(i+1,5) if j-i<4)
    assert dist(f)==F(9,140) and not ok(f)
    print('bad four edges',dist(f),'times 35=',35*dist(f))
    P=[(e,) for e in sorted(A)]
    counts=[len(P)]
    for length in range(2,10):
        P=[p+(e,) for p in P for e in sorted(G[p[-1]]&A) if extension(p+(e,))]
        counts.append(len(P))
    print('lengths 1 to 9, counts=',counts)
    assert counts==[8,9,10,9,6,3,2,1,0]
    for n in (2,5,32,200):ap(n)
    print('OK')
if __name__=='__main__': main()
