from fractions import Fraction as Fr
from math import gcd
def fold(v,t): x=(v*t)%1; return min(x,1-x)
def mm(V,t): return min(fold(v,t) for v in V)
def std(N,repl):  # repl: list of (a,m)
    V=[x for x in range(2,2*N-1,2) if x not in {2*(N-a) for a,m in repl}]
    return V+[2*m*(N-a) for a,m in repl]
def chk(N,repl,a,m,y):
    d=N-a; j=pow(y,-1,2*d); t=(Fr(j)-Fr(7,6)/(m*N))/(2*d); V=std(N,repl)
    f=mm(V,t); blk=[v for v in V if fold(v,t)<=Fr(1,N)]
    return j,t,f,blk
print('N64',chk(64,[(29,2)],29,2,37))
print('N1009 y27',chk(1009,[(15,3),(6,3)],15,3,27)[0:3], chk(1009,[(15,3),(6,3)],15,3,27)[3])
print('N1009 y29',chk(1009,[(15,3),(6,3)],15,3,29)[0:3], chk(1009,[(15,3),(6,3)],15,3,29)[3])
# §9.3 N=62: replace 120 by 240
N=62; V=[x for x in range(2,2*N-1,2) if x!=120]+[240]; print('N62 at 1/124',mm(V,Fr(1,124)))
best=Fr(0)
for D in range(2,4*N+1):
    for a in range(1,D//2+1):
        if gcd(a,D)==1: best=max(best,mm(V,Fr(a,D)))
print('N62 max over D<=4N',best)
# §9.4 analogue small d (6|d): N=d+2, replace 2d by 4d; check no strict safe time (scan denominators up to 4N)
for d in (12,18,24,30):
    N=d+2; V=[x for x in range(2,2*N-1,2) if x!=2*d]+[4*d]
    s=[Fr(a,D) for D in range(2,6*N) for a in range(1,D//2+1) if gcd(a,D)==1 and mm(V,Fr(a,D))>Fr(1,N)]
    print('9.4 d',d,'rows',len(V)==N-1,'equality',mm(V,Fr(1,2*N))==Fr(1,N),'strict found ≤6N',len(s))
