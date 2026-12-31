from fractions import Fraction as F
from math import gcd
def d(x): x%=1; return min(x,1-x)
def M(V):
    # exact max of min dist: candidate points = intersections of tent functions
    B=max(V); best=F(0); bt=None
    cands=set()
    for v in V:
        for w in V:
            for k in range(-v-w,v+w+1):
                for s in (v+w,v-w):
                    if s>0: 
                        t=F(k,s)
                        if 0<=t<=1: cands.add(t)
        for k in range(2*v+1): cands.add(F(k,2*v))
    for t in cands:
        f=min(d(v*t) for v in V)
        if f>best: best,bt=f,t
    return best,bt
print("N5 (1,2,3,8):",M([1,2,3,8]), min(d(v*F(4,19)) for v in [1,2,3,8]))
print("N4 (1,2,3):",M([1,2,3]),"(1,2,4):",M([1,2,4]))
# T0 §3.1 corollary spot check: N prime 7, all lists of form (1)
import itertools
for N in (5,7,11):
    opts=[[a*b for a in range(1,(N-1)//(N-b)+1)] for b in range(1,N)]
    tight=[]
    for V in itertools.product(*opts):
        if M(list(V))[0]<=F(1,N): tight.append(V)
    print(N,"form-(1) lists:",len(list(itertools.product(*opts))),"tight:",tight)
