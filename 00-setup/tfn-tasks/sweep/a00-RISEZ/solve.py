"""PT-019 / RISEZ. Pure Python 3.10+. All tests use integers.
    python3 solve.py 6 1 2 3 4 5
    python3 solve.py 7 2 6 8 10 13 14
    python3 solve.py --demo 306
When guaranteed is false, a miss is inconclusive.
"""
from math import gcd, isqrt, lcm
from functools import reduce
import argparse, json

def prime(s):
    return s>=2 and all(s%i for i in range(2,isqrt(s)+1))

def bound(n):
    return max(15*n//7,(9*n-120)//4)

def branches(n,V):
    S=n+1; T=set(V)
    if n<44 or not T or min(T)<=0 or max(T)>bound(n):
        return []
    out=[]
    if len(T)<n and prime(S) and all(w%S for w in T):
        out.append('prime')
    if n not in T and not any(n//6<=b<n and S+b in T for b in T):
        out.append('difference')
    return out

def samples(n):
    S=n+1
    for k in range(2,n+1):
        if gcd(S,k)==1:
            j=(-pow(S,-1,k))%k
            yield 'shift',n*j+1,n*k
    for y in range(n,1,-1):
        yield 'unit',1,y
        yield 'plus2',2*n+1,2*n*y
        yield 'plus4',4*n+1,4*n*y
        yield 'minus3',3*n-1,3*n*y
        yield 'minus4',4*n-1,4*n*y

def check(n,V,a,D):
    return 0<a<D and all(n*min(a*w%D,-a*w%D)>=D for w in V)

def certificate(n,V,a,D):
    u=gcd(a,D); a//=u; D//=u
    residues=[min(a*w%D,-a*w%D) for w in V]
    assert 0<a<D and n*min(residues)>=D
    return {'numerator':a,'denominator':D,'minimum_slack':n*min(residues)-D,
            'folded_residues':residues}

def solve(n,V,fold=False):
    if n<2 or len(V)!=n-1 or not all(isinstance(w,int) and w!=0 for w in V):
        raise ValueError('N>=2 and exactly N-1 nonzero integer speeds required.')
    g=reduce(gcd,V,0); A=sorted({abs(w)//g for w in V})
    W=A
    if fold:
        L=12*n*lcm(*range(1,n+1))
        W=sorted({min(w%L,-w%L) for w in A})
    br=branches(n,W)
    out=dict(N=n,gcd=g,fold=fold,branches=br,guaranteed=bool(br))
    i=0
    for i,(rule,a,D) in enumerate(samples(n),1):
        if check(n,W,a,D):
            assert D<=4*n*n
            out.update(rule=rule,tried=i,raw=[a,D],status='PASS')
            out.update(certificate(n,V,a,D*g))
            return out
    if br:
        raise AssertionError('Unexpected failure under theorem hypotheses')
    # Additional mediants, using the original normalized speeds.
    for S in range(n+1,2*n+1):
        residues={v%S for v in A}
        if 0 in residues:
            continue
        for d in range(S-n,S//2+1):
            if d in residues or S-d in residues or gcd(d,S)!=1:
                continue
            a=pow(d,-1,S)
            a=min(a,S-a)
            out.update(rule='middle',tried=i,raw=[a,S],status='PASS')
            out.update(certificate(n,V,a,S*g))
            return out
    out.update(status='OPEN',tried=i)
    return out

def demo(n):
    S=n+1; T=set(range(1,n))
    p=2
    while p<=n:
        T.remove(S-p)
        T.add(2*S-p)
        p*=2
    x=bound(n)-2*S
    if x in T and x>1:
        T.remove(x)
        T.add(bound(n))
    return sorted(T)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('n',type=int)
    p.add_argument('v',nargs='*',type=int)
    p.add_argument('--demo',action='store_true')
    p.add_argument('--fold',action='store_true')
    a=p.parse_args()
    if a.demo and (a.v or a.n<44):
        p.error('--demo needs N >= 44 with no speeds supplied')
    print(json.dumps(solve(a.n,demo(a.n) if a.demo else a.v,a.fold),indent=2))
