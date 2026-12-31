from fractions import Fraction as F
from math import gcd, lcm
from functools import reduce
def dist(x): x%=1; return min(x,1-x)
def ok(V,t,N): return all(N*dist(v*t)>=1 for v in V)
# 4.1 counterexample
N=7;s=F(1,8);V=[6,9,13,15,17,23]
print('4.1 grid', [[v for v in V if N*dist(v*(s+F(k,7)))<1] for k in range(7)], 'alt 1/7', ok(V,F(1,7),N))
# §4 N=10 example
V=[1,9,18,27,36,45,46,54,73];s=F(1,90);N=10
print('N10',[(k,[v for v in V if N*dist(v*(s+F(k,9)))<1]) for k in (1,2,4,5,7)], F(1,90)+F(7,9))
# §5 table distinctness / w(e)
def cols(D):
    A=1;r=D
    for p in (2,3,5):
        while r%p==0: r//=p;A*=p
    B=D//A;out=[]
    for a,b in [(1,1),(-1,-1),(11,2),(-11,-2),(67,3),(-67,-3)]:
        out.append((a+A*(((b-a)*pow(A,-1,B))%B))%D if B>1 else a%D)
    return out
print('D15',cols(15))
bad=[]
for D in range(2,3001):
    c=cols(D)
    assert all(gcd(x,D)==1 for x in c),D
    for e in [d for d in range(2,D+1) if D%d==0]:
        from collections import Counter
        mult=max(Counter(x%e for x in c).values())
        exp=6 if e==2 else 3 if e in(3,4,6) else 2 if e in(5,8,10,12) else 1
        if mult>exp: bad.append((D,e,mult))
        if len(set(x%e for x in c[:5]))<5 and e not in (2,3,4,5,6,8,10,12): bad.append(('five',D,e))
print('table bad',bad[:5],len(bad))
# §5.2 first example N=74
P=[2,3,5,7,11,17,19,23,31,37];D=reduce(lambda a,b:a*b,P);N=74;q=73
cp=pow(1+q,-1,7*q);cm=pow(1-q,-1,7*q);print('c',cp,cm)
V=[D//p for p in P]+[cp*D//7,cm*D//7]+[j*D for j in range(1,N-12)]
print('len',len(V))
s=F(1,q*D)
units=[k for k in range(1,60) if gcd(k,D)==1][:5]
print('first5',units,[ok(V,s+F(k,D),N) for k in units])
k3=5905096661;t=s+F(k3,D);print('k3',ok(V,t,N),t)
# §6.3 N=30 D=15 h=5
D=15;N=30;A0=reduce(lcm,range(1,N+1));c=cols(D);h=5
r=[(-pow(k,-1,D))%D for k in c[:h]]
V=[1,A0]+[A0-j*D+1 for j in range(1,N-3-h+1)]+[2*A0+ri for ri in r]
print('len',len(V),len(set(V)));s=F(1,N*A0)
print([ok(V,s+F(k,D),N) for k in c], s+F(c[5],D))
