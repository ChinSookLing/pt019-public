from fractions import Fraction as F
from math import gcd,lcm
from collections import Counter
from itertools import combinations
from random import Random

def bad(v,n,t):
    return n*min((v*t)%1,(-v*t)%1)<1

def grid(V,s,P):
    n=len(V)+1
    return [tuple(v for v in V if bad(v,n,s+F(k,P))) for k in range(P)]
M=360360; N=16; W=N*M; H=tuple(M//j for j in range(3,14)); x,y=405405,405406; s=F(2*N*N+1,N*W)
for b in (1,6006):
    V=(b,)+H+(x,y,W)
    assert tuple(v for v in V if bad(v,N,s))==(b,)
    results=[]
    for u in H:
        P=gcd(W,*(v for v in H if v!=u)); a=grid(V,s,P)
        if any(not row for row in a): results.append((u,P,sum(not row for row in a)))
    print('N16',b,'successful single releases',sorted(results))
    assert len(results)==(5 if b==1 else 0)
    if b==6006:
        t=s+F(1,5); assert not any(bad(v,N,t) for v in V)
        assert sum((u*(t-s))%1!=0 for u in H)==2
        print('two release',t)
N=30; M=15*lcm(*range(1,25)); W=N*M; H=tuple(M//j for j in range(3,25)); B=(3,5,10,20); x=9*M//8+1; y=x+1; V=B+H+(x,y,W); s=F(2*N*N+1,N*W); P=gcd(W,*H); rows=grid(V,s,P)
print('N30 P',P,'veto rows',rows)
print('N30 votes',sum(map(len,rows)),'safe',[k for k,r in enumerate(rows) if not r])
assert P==15 and sum(map(len,rows))==20 and sum(not r for r in rows)==6
print('N30 distinct veto patterns',sorted((v,tuple(k for k,r in enumerate(rows) if v in r)) for v in V if any(v in r for r in rows)))
# Independent arithmetic exception enumeration.
S={d for a in (360,720,1080,1440,2520) for d in range(619,a+1) if a%d==0}
assert S=={630,720,840,1080,1260,1440,2520}
assert F(5,6)+F(154,3*309)<1 and F(5,6)+F(154,3*308)==1
print('exception ratios',sorted(S),'margin309',1-F(5,6)-F(154,3*309))
# Exhaustively check minimum movement formula on small abstract integer instances.
rng=Random(1617); checked=0
for _ in range(1500):
    M=rng.randint(2,100); N=rng.randint(2,12); W=N*M; J=tuple(j for j in range(1,M+1) if M%j==0 and rng.randrange(2))
    if not J: continue
    b=rng.randint(1,2*M); R=M//gcd(M,b); L=lcm(*J)
    # if b divides every permitted shift (R=1), no solution within M grid; check W grid separately
    if R==1: continue
    powers=[]; r=R; p=2
    while p*p<=r:
        q=1
        while r%p==0: q*=p; r//=p
        if q>1:powers.append(q)
        p+=1
    if r>1:powers.append(r)
    expected=0 if L%R else min(sum(j%q==0 for j in J) for q in powers)
    actual=min(sum((M//j*k)%W!=0 for j in J) for k in range(W) if b*k%W!=0)
    assert actual==expected,(M,N,b,J,actual,expected)
    checked+=1
print('minimum movement independent cases',checked)
