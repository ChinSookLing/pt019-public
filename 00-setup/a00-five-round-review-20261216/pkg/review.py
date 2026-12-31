"""Finite controls for reviewing five rounds. No selector for arbitrary N is claimed."""
import csv
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import gcd
from random import Random
from pilot import trial

def read(path):
    with open(path,encoding='utf-8',newline='') as fp:
        for row in csv.DictReader(fp,delimiter='\t'):
            u=tuple(map(int,row['V'].split(',')))
            assert len(u)+1==int(row['N'])
            yield u,row
def safe(u,t):
    return 0<t<1 and all((len(u)+1)*min(v*t%1,-v*t%1)>=1 for v in u)
def compare():
    batches={}
    for name in ('same','new','times'):
        data=list(read(name+'.tsv'))
        batches[name]=data
        c=Counter()
        for u,row in data:
            N=len(u)+1; w=max(u); v=min(u)
            assert w<=2048*N-2
            assert row.get('R2','choice')=='choice'
            if row['a']:assert safe(u,F(int(row['a']),int(row['D'])))
            if w<=(N-1)*v:
                assert safe(u,F(1,N*v))
                c['ratio']+=1
            elif any(safe(u,F(1,h)) for h in range(2,N+1)):
                c['unit']+=1
            else:c['other']+=1
            if name=='times' and w>(N-1)*v:
                D={7:11,8:8}[N]
                assert safe(u,F(1,D))
                print('exception to ratio',N,u,'D',D,'residues',tuple(v%D for v in u))
        print(name,len(data),dict(c))
    old=[u for u,row in batches['new'] if row['pieces']=='0']
    assert old==[u for u,row in batches['times']] and len(old)==83
    assert len(set(old))==len(old)
def cells(u,w):
    n=len(u);N=n+1;V=tuple(x for x in u if x!=w)
    results=set()
    for v in V:
        for a in range(1,n*v,n):
            t=F(a,n*v)
            if 2*t>1:break
            if not safe(V,t):continue
            def endpoints(q):
                return (max(F(q*int(t*x)+1,q*x) for x in V),
                        min(F(q*int(t*x)+q-1,q*x) for x in V))
            results.add((endpoints(n),endpoints(N)))
    return sorted(results)
def control():
    u=(1,3,4,5,9)
    assert cells(u,9)==[((F(11,25),F(9,20)),(F(13,30),F(11,24)))]
    assert F(23,54)<F(13,30)<F(11,24)<F(25,54)
    assert ((F(1,5),F(1,5)),(F(1,6),F(11,54))) in cells(u,5)
    assert safe(u,F(1,6))
    print('delete 9',cells(u,9),'delete 5',cells(u,5))
def test_pilot():
    total=0
    for n,W in [(3,24),(4,24),(5,22),(6,20),(7,20),(8,18)]:
        c=0
        for u in combinations(range(1,W+1),n):
            if gcd(*u)!=1:continue
            assert trial(u)
            c+=1
        total+=c
        print('finite',n+1,W,c)
    print('total primitive',total)
    r=Random(379)
    for n in range(3,17):
        for _ in range(3000):
            u=tuple(sorted(r.sample(range(1,20*n),n)))
            assert trial(u)
    print('random draws 42000 (not necessarily distinct or primitive)')
if __name__=='__main__':
    compare();control();test_pilot()
