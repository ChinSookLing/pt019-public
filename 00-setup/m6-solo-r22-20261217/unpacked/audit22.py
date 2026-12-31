"""Finite controls only. Separate direct integer endpoint and grid calculations."""
from fractions import Fraction as F
from math import gcd
from itertools import combinations
from random import Random
from collections import Counter
from gate22 import windows,guide,first,strips,block,read,hits,value,fs,center
if not __debug__:raise RuntimeError
R=Random(221219)
def first_ref(V,L=F(0),U=F(1,2)):
    N=len(V)+1
    def safe(a,d):
        return all(d<=N*(a*w%d)<=(N-1)*d for w in V)
    if safe(L.numerator,L.denominator):return L
    best=None
    for v in sorted(set(map(abs,V))):
        d=N*v
        for j in range(v):
            a=N*j+1
            if a*L.denominator<d*L.numerator:continue
            if a*U.denominator>d*U.numerator or best and a*best.denominator>=best.numerator*d:break
            if safe(a,d):
                best=F(a,d);break
    return best
def check():
    for _ in range(5000):
        n=R.randrange(80);m=R.randrange(1,500);a,b=[R.randrange(-500,500) for i in range(2)]
        assert fs(n,m,a,b)==sum((a*i+b)//m for i in range(n))
    print('signed floors',5000)
    for _ in range(3000):
        v=R.randrange(1,65);B=R.randrange(1,6);t=R.randrange(0,v//2+1);w=R.randrange(-500,501)
        W=windows(w,v,B,t)
        assert [i for a,b in W for i in range(a,b+1)]==[x for x in range(v) if any(min((w-j*x)%v,(-w+j*x)%v)<=t for j in range(-B,B+1))]
    print('guide windows',3000)
    c=Counter()
    for _ in range(2400):
        N=R.randint(2,10);v=R.randint(2,150);B=R.randint(1,5);d=R.randint(1,5)
        k0=R.randrange(v);J=R.randint(0,(v-1-k0)//d)
        V=[R.randrange(1,550) for j in range(R.randint(1,min(5,N-1)))]
        k=guide(V,v,d,B,J)
        def works(W):
            return all(any(abs(center(w*d-i*W,v))*J<=B*v for i in range(-B,B+1)) for w in V)
        assert (k is None)==(not any(works(W) for W in range(v)))
        expect=next((j for j in range(J+1) if all(v<=((N*(k0+d*j)+1)*w)%(N*v)<=(N-1)*v for w in V)),None)
        if k is not None:
            assert works(k[0])
            assert strips(N,V,v,k0,d,J,k,Counter())==expect
            c['strips']+=1
        action,j,history=block(N,V,v,k0,d,J,B,Counter())
        if action=='open':assert k is None and (expect is None or j<=expect)
        else:assert j==expect
        c[action]+=1
    print('direct blocks',dict(c))
    c=Counter()
    for N in range(2,9):
        for V in combinations(range(1,14),N-1):
            t,ex,q,_,_=first(V)
            assert ex and t==first_ref(V)
            c[N]+=1
    print('small',dict(c),sum(c.values()))
    c=Counter()
    for _ in range(1800):
        N=R.randrange(2,10)
        V=[R.choice([-1,1])*R.randrange(1,201) for i in range(N-1)]
        L=F(R.randrange(0,57),64);U=L+F(R.randrange(0,64-64*L.numerator//L.denominator),64)
        B=R.choice([1,2,4]);A=R.choice([1,2,3])
        t,ex,q,_,_=first(V,B,A,L,U)
        e=first_ref(V,L,U)
        if ex:assert t==e
        else:assert q is not None and (e is None or q<=e)
        if t is not None:assert L<=t<=U and all(N*min(t*w%1,-t*w%1)>=1 for w in V)
        c['exact' if ex else 'open']+=1;c['reference_empty']+=int(e is None)
    print('windows',dict(c))
if __name__=='__main__':check()
