from fractions import Fraction as F
from itertools import combinations
from math import gcd
from collections import Counter
def at(V,t):
    N=len(V)+1
    unit=F(1,N); old=F(1,N-1)
    a=[]
    for u in V:
        p=u*t%1
        A=max(old,(p+unit)/2)
        B=min(1-old,(p+1-unit)/2)
        for k in range(u):
            a.append(((k+A)/u,-1))
            a.append(((k+B)/u,1))
    val=0
    for s,d in sorted(a):
        val-=d
        if val>=N-2:return s
def times(V):
    n=len(V)+1
    for v in V:
        d=v*n
        for k in range((v+1)//2):
            for a in (n*k+1,n*(k+1)-1):
                if 2*a<=d and all(n*min(u*a%d,-u*a%d)>=d for u in V):
                    yield F(a,d)
def screen(V):
    for t in times(V):
        if at(V,t) is not None:return False
    return True
if __name__=='__main__':
    M=0;P=0
    for row in open('r8src/narrow.txt'):
        if not row[0].isdigit():continue
        V=tuple(map(int,row.split()))
        M+=1
        if screen(V):
            print(V, list(times(V)),flush=True)
            P+=1
    print("narrow: total, not found at tested boundary times",M,P)
