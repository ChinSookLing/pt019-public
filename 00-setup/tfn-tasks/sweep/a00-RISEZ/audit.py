"""Independent checks by nearest integer, deterministic boundary cases and regressions."""
from math import gcd,lcm
from random import Random
from solve import solve, samples, bound, demo, prime, branches
from fractions import Fraction as F

def accepted(n,V,a,D):
    if not 0<a<D:return False
    for w in V:
        k=(2*a*w+D)//(2*D)
        if n*abs(a*w-k*D)<D:return False
    return True

def verify(n,V,tag,fold=False):
    r=solve(n,V,fold)
    assert r['status']=='PASS'
    a,D=r['numerator'],r['denominator']
    assert accepted(n,V,a,D)
    assert len(V)==len(r['folded_residues'])==n-1
    witness=[abs(a*w-D*((2*a*w+D)//(2*D))) for w in V]
    assert r['folded_residues']==witness
    assert r['minimum_slack']==n*min(witness)-D
    if r['guaranteed']:
        assert r['rule']!='middle' and D<=4*n*n*r['gcd']
    if tag:
        print(tag,n,'max',max(map(abs,V)),'branches',r['branches'],'step',r['rule'],
              'tried',r['tried'],'time',str(F(a,D)),'slack',r['minimum_slack'])
    return r

def main():
    assert verify(2,[-7],None)["denominator"]==14
    v=[2,6,8,10,13,14]
    assert accepted(7,v,3,11)
    assert verify(7,v,'CROSSZ')['raw']==[15,56]
    assert verify(46,list(range(2,47)),'prime-only')['branches']==['prime']
    for n in [44,46,90,306,1008]:
        v=demo(n)
        assert len(v)==n-1 and max(v)==bound(n)
        assert all(any(w%d==0 for w in v) for d in range(1,n+1))
        r=verify(n,v,'packed')
        assert r['raw']==[2*n+1,2*n*n] and r['minimum_slack']==0
    v=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,24,25,26,27,28,30,31,32,34,35,36,37,38,39,40,41,42,46,47,66,79,83,86,87,88,89,90,91,94]
    assert len(list(samples(46)))==270 and not any(accepted(46,v,a,D) for _,a,D in samples(46))
    assert accepted(46,v,5,48)
    assert verify(46,v,'46-miss')['rule']=='middle'
    n=46
    L=12*n*lcm(*range(1,n+1))
    V=[L*i+(-1)**i*w for i,w in enumerate(demo(n),1)]
    assert max(V)>bound(n) and gcd(*V)==1
    assert verify(n,V,'folded',True)['guaranteed']
    n=46
    L=12*n*lcm(*(d for d in range(1,2*n+1) if d!=n+1))
    U=[1]+[j*L for j in range(1,n-1)]
    assert solve(n,U)['status']=='OPEN'
    assert accepted(n,U,n*L+2,2*n*L)
    assert not any(w%(n+1)==0 for w in U)
    print('Guardrail: misses samples and mediants. Independent witness 1/2 + 1/(N L) PASS.')
    rng=Random(20261226)
    rows=0
    # Difference branch, repeated, mixed signs, and exact scaling.
    for n in range(44,145):
        for _ in range(3):
            c=[w for w in range(1,n+1+int(n/6)) if w!=n]
            v=[rng.choice(c)*rng.choice([-11,11]) for _ in range(n-1)]
            assert verify(n,v,None)['guaranteed']
            rows+=1
        if prime(n+1):
            c=[i for i in range(1,bound(n)+1) if i%(n+1)]
            for _ in range(3):
                v=rng.sample(c,n-1)
                assert verify(n,v,None)['guaranteed']
                rows+=1
    print('Seeded rows of inputs',rows)
    # Folded distance check for every allowed speed in each shift at these sizes.
    ct=0
    for n in range(4,100):
        for kind,a,D in samples(n):
            assert 0<a<D<=4*n*n
            if kind!='shift':continue
            k=D//n
            for w in range(1,3*n-1):
                if not accepted(n,[w],a,D):
                    assert w%(n+1) in (0,n+1-k)
                ct+=1
    print('Directed residue tests',ct)
    for n in range(60,20001):
        t=1
        while 90*t<=n:t*=3
        z=(2*n+5*t-1)//(5*t)
        z+=((n+1-z)%2)
        assert 0<z<=38 and 2*n<=5*t*z and 2*t*z<=n
        while t>1:
            assert 6*z<=n and (18*z<=n or 2*n<=15*z)
            z*=3;t//=3
        d=(n+1-z)//2
        assert 2*d+z==n+1 and 2*d<=n and 3*d<=n and 4*d+40>=n
    print('Triple-step interval tests N=60..20000 PASS')
    print('PASS. These computations are separate from the Lean proof.')
if __name__=='__main__':main()
