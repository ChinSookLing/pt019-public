"""Control for hull count, all set partitions, counterexamples and large tests."""
from lift22 import lift,band,count,partition
from fractions import Fraction as F
from math import lcm
from random import Random
from itertools import combinations
import json
if not __debug__:raise RuntimeError
R=Random(22715)
def valid(V,t):
    n=len(V)+1
    a=t.numerator;d=t.denominator
    return all(d<=n*((a*w)%d)<=(n-1)*d for w in V)
def slow(n,p,D,a,b,l,r):
    # pointwise check of the entire phase segment
    return sum(
               (n*(b*q*p.denominator+p.numerator*D)+D*p.denominator-1)//(n*D*p.denominator)
               ==(n*(a*q*p.denominator+p.numerator*D)-D*p.denominator)//(n*D*p.denominator)
               for q in range(l,r+1))
def partitions(V):
    if not V:
        yield []
    else:
        for P in partitions(V[1:]):
            yield [[V[0]]]+P
            for i,s in enumerate(P):yield P[:i]+[[V[0]]+s]+P[i+1:]
for i in range(7000):
    n=R.randrange(2,23);a=R.randrange(1,40);b=a+R.randrange(0,9)
    p=F(R.randrange(23),23) if i%2 else F(R.randrange(3),3)
    D=n*p.denominator*lcm(a,b)
    l=R.randrange(D);r=l+R.randrange(100)
    if i%5==0:l=0;r=R.randrange(400)
    assert count(band(n,D,p,a,b),l,r)==slow(n,p,D,a,b,l,r)
print('affine endpoint counts',7000)
pc=0
for i in range(160):
    n=R.randrange(4,13);V=sorted(R.sample(range(1,18),R.randint(1,min(7,n-1))))
    p=F(R.randrange(2),2);D=2*n*lcm(*V);M=R.randrange(D)
    costs={(a,b):M+1-count(band(n,D,p,a,b),0,M) for a in V for b in V if a<=b}
    z,w=partition(n,D,p,V,M)
    for P in partitions(V):
        assert sum(costs[min(G),max(G)] for G in P)>=z;pc+=1
    assert z==sum(costs[a,b] for a,b,_,_ in w)
print('optimal partition comparisons',pc,'in',160)
worked=rescued=0
for _ in range(1000):
    V=R.sample(range(1,95),R.randrange(1,12))
    d=R.randint(2,10);s=F(1,d);T=F(R.randrange(0,25),50)
    t,g=lift(V,s,T)
    if t:
        assert s<=t<=s+T and valid(V,t)
        worked+=1;rescued+=g['singles']>g['M']
    else:assert g['cost']>g['M']
print('windows',1000,'hit',worked,'including singleton failure',rescued)
# Strict equality at the beginning. A zero-length empty and nonempty window.
assert lift([1,2],F(1,3),F(0))[0]==F(1,3)
assert lift([1,2],F(1,2),F(0))[0] is None
print('point windows',2)
out=[]
for n in [8,9,10,15,16,23,30,43,64,96,129]:
    for h in [0,12,64]:
        r=(n-5)//2
        K=32*n**3*(2**h)
        V=[1]+list(range(K,K+n-2-r))+[K*2**(3+i)+((n-2-r+i)%2) for i in range(r)]
        assert all((a-b)%2 for a,b in zip(V,V[1:]))
        M=4*n
        t,g=lift(V,F(1,2),F(M,K))
        assert len(V)==n-1 and t and valid(V,t)
        assert g['cost']<g['M']+1<=g['singles']
        assert (g['cost']-r-2)*4*n <= (4*n-1)*g['M']
        assert g['singles']*128*n*4*n >= 255*(n-2)*(4*n-1)*g['M']
        assert any(b-a>=2 and a>=K for a,b,p in g['groups'])
        out.append([n,h,r,t.numerator,t.denominator,g['splits'],len(g['groups']),g['M'].bit_length()])
print('infinite family samples',len(out),'max N',max(a[0] for a in out),'max splits',max(a[5] for a in out))
print('N=8',out[0])
print('N=129',out[-1])
with open("family22.json","w") as f:json.dump(out,f,indent=1);f.write("\n")

