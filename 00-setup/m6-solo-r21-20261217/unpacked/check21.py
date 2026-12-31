"""Read hard21.json. Verify the family, the time, and the no-earlier inequalities. No solver."""
from pathlib import Path
from fractions import Fraction as F
from math import gcd
import json
if not __debug__:raise RuntimeError

def verify(row):
    N,K,a,d,(x,y,h,z),l,steps=row
    if N<5 or K%N or a<=0 or a>=d or gcd(a,d)!=1:return False
    m=N//2+1
    p=N-m
    D=p*(N-2)
    if K<D+2*N*N:return False
    H=[K-i*(N-2) for i in range(p+1)]+([K-1] if N%2==0 else [])
    V=list(range(1,p))+H
    if len(V)!=N-1 or not all(N*min(a*v%d,-a*v%d)>=d for v in V):return False
    if x!=min(H) or y!=K-int(N%2==0):return False
    # Check all cyclic gaps, including one-sided ties on the initial face.
    order=sorted(H,key=lambda v:(v%N,v))
    t=F(a,d);start=F(1,N)
    if not start<t<F(1,N-2):return False
    seen=0
    for i,u in enumerate(order):
        v=order[(i+1)%len(order)]
        c=v//N-u//N-int(i+1==len(order))
        l0=(v-u)*start-c
        l1=(v-u)*t-c
        if min(l0,l1)<0:return False
        if (u,v)==(x,y):
            if c!=h or not l0<F(2,N)<=l1:return False
            enter=(c+F(2,N))/(y-x)
            # Before enter, insufficient gap. After it, z-1 cannot reach left;
            # z cannot be reached on the right strictly before t.
            if not z-1<x*enter+F(1,N)<=x*t+F(1,N)<=z:return False
            if y*t-c-F(1,N)!=z:return False
            seen+=1
        elif not (l0<=F(2,N) and l1<F(2,N)):return False
    return seen==1 and (l-1)*2*(y-x)<x<=l*2*(y-x) and (steps is None or steps>=l)
rows=json.loads(Path('hard21.json').read_text())
assert all(map(verify,rows))
print('verified first answers',len(rows),'small-step records',sum(r[-1]!=None for r in rows))
for j in [0,-1]:
    for i in [2,3,5]:
        row=rows[j].copy();row[i]+=1
        assert not verify(row)
    row=rows[j].copy();row[4]=row[4].copy();row[4][-1]+=1
    assert not verify(row)
print('tamper rejected 8/8')

