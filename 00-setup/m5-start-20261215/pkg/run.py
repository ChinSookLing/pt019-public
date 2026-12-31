from m5 import gate5,window,middle
from gate_reference import bad,gate
from one_fault import near,repair
from itertools import combinations,combinations_with_replacement
from collections import Counter
from fractions import Fraction
from contextlib import nullcontext
from io import StringIO
from math import gcd
import csv
def ok(V,a,D):
    N=len(V)+1
    return 0<a<D and all(D<=N*((a*v)%D)<=(N-1)*D for v in V)
def audit(V):
    N=len(V)+1
    g=gcd(*V)
    U=sorted({abs(v)//g for v in V})
    proven=False
    e=next((v for v in U if v%2==0),None)
    middle_ok=e is None
    for w in U:
        # Tiny-domain direct check only, independent of floor sums.
        loads=[sum(N*((N*k+1)*v%(N*w))<N*w or N*((N*k+1)*v%(N*w))>(N-1)*N*w for v in U) for k in range(w)]
        l,r=window(N,min(U),w)
        assert 0<=l<r<=w
        assert sum(loads[l:r])==bad(N,U,w,l,r)
        assert all(loads[:l]+loads[r:])
        mid=(l+r)//2
        if sum(loads[l:mid])<mid-l or sum(loads[mid:r])<r-mid:proven=True
        if e is not None:
            pieces=middle(N,e,w,l,r)
            kept=[k for a,b in pieces for k in range(a,b)]
            assert kept==[k for k in range(l,r) if e*abs(2*(N*k+1)-N*w)>=2*w]
            if any(sum(loads[a:b])<b-a for a,b in pieces if a<b):middle_ok=True
    hit=gate5(V)
    if hit: assert ok(V,*hit[:2])
    assert proven==bool(hit and hit[-1] in ("bound","half"))
    assert (proven or middle_ok)==bool(hit and hit[-1]!="choice")
    return hit,proven or middle_ok
def run(name,vs):
    counts=Counter()
    n=0;guaranteed=0;example=None
    with open('certificates.tsv','w') if name=='old73' else nullcontext(StringIO()) as stream:
        print('N','V','a','D','w','k','route','margins',sep='\t',file=stream)
        for V in vs:
            n+=1
            ans,proof=audit(V)
            guaranteed+=proof
            counts[ans[-1] if ans else 'MISS']+=1
            if name=='old73':
                assert gate(V) is None and repair(V,near(V))[1] is None
                a,D=ans[:2]
                margins=[(len(V)+1)*min(a*v%D,-a*v%D)-D for v in V]
                print(len(V)+1,','.join(map(str,V)),*ans,','.join(map(str,margins)),sep='\t',file=stream)
            if not ans and example is None and repair(V,near(V))[1] is None and not gate(V):
                example=V
    print(name,n,dict(sorted(counts.items())),'guaranteed_by_some_anchor',guaranteed,'first_joint_miss',example)
if __name__=='__main__':
    with open('joint_miss.tsv') as f:
        run('old73',(tuple(map(int,r['V'].split(','))) for r in csv.DictReader(f,delimiter='\t')))
    run('old6434',(tuple(w if j%2 else -w for j,w in enumerate(T)) for n in range(1,8) for T in combinations_with_replacement(range(1,9),n)))
    run('distinct16',(T for n in range(1,8) for T in combinations(range(1,17),n)))

    run('fresh24',(T for n in (4,5) for T in combinations(range(1,25),n) if max(T)>16))
    V=(2,3,4,5,6,14)
    assert gate5(V,False) is None and ok(V,8,98)
    print('Original MISS, known witness',V,Fraction(8,98),'now',gate5(V))
    for N in range(4,26):
        V=tuple(range(1,N-1))+(2**1024*N+1,)
        answer=gate5(V)
        assert answer and ok(V,*answer[:2])
    for h in (0,1,10**1000):
        V=(1,3,4,5+20*h)
        assert ok(V,11,20) and gate5(V)
    print('large speed checks passed')

    V=(2,7,10,23)
    assert gate5(V,False) is None and not gate(V) and repair(V,near(V))[1] is None
    print('Original joint MISS',V,'now',gate5(V))
    for h in (0,1,10**1000):
        V=(2,7,10,23+50*h)
        assert ok(V,16,50) and gate5(V)
    # Fresh holdout after revising the window. No changes based on these results.
    run('holdout32',(T for T in combinations(range(1,33),4) if max(T)>24))
