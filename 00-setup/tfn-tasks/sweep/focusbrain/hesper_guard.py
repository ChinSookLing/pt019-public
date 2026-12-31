from fractions import Fraction as F
from math import floor, ceil
R=[4,11,13,17]; w=30; N=6
# exact safe set of R at threshold 1/N on [0,1]: intersect allowed arcs
def allowed(v):
    iv=[]
    for k in range(v):
        iv.append((F(k,v)+F(1,N*v), F(k+1,v)-F(1,N*v)))
    return iv
S=[(F(0),F(1))]
for v in R:
    A=allowed(v); S=[(max(a,c),min(b,d)) for a,b in S for c,d in A if max(a,c)<=min(b,d)]
S=sorted(S)
def wpass_all(a,b):  # w passes on whole [a,b]?
    # need no k with |w t - k|<1/N for t in [a,b]
    lo,hi=w*a,w*b
    for k in range(floor(lo)-1,ceil(hi)+2):
        if lo< k+F(1,N) and hi> k-F(1,N): return False
    return True
def wpass_some(a,b):
    lo,hi=w*a,w*b
    for k in range(floor(lo)-1,ceil(hi)+2):
        if max(lo,k+F(1,N))<=min(hi,k+1-F(1,N)): return True
    return False
for a,b in S:
    if b<=F(1,2): print(a,b,'len',b-a,'w*len',float(w*(b-a)),'2/N',float(F(2,N)),'w all',wpass_all(a,b),'w some',wpass_some(a,b))
from d3 import d3
G=R+[w]
for a,b in S:
    if b>F(1,2) or b-a==0: continue
    # candidate: endpoints and arc endpoints of w inside
    cands=[a,b]+[ (k+s)/F(w) for k in range(int(w*a)-1,int(w*b)+2) for s in (F(1,N),1-F(1,N))]
    good=[t for t in cands if a<=t<=b and d3(G,t)[0]]
    print(a,b,'pass at',good[:3], [d3(G,t)[1] for t in good[:1]])
