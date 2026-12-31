from fractions import Fraction as F
from math import floor
def safe(V,t,N): return all(N*min((v*t)%1,1-(v*t)%1)>=1 for v in V)
# §3 N=4 example
print('§3 safe grid', [q for q in range(0,43) if safe([1,3,7],F(q,84),4)])
# §6 N=6 window
V=[1,559872,559874,559876,1135297]; t=F(14185271,80621568); T=F(1,80621568); N=6
def whole(v):
    a=v*t; b=v*(t+T); lo=floor(a-F(1,N)); 
    # safe whole window iff both ends in same safe arc [k+1/N, k+1-1/N]
    k=floor(a); return a-k>=F(1,N) and b-k<=1-F(1,N)
print('§6 N=6 front group whole-window safe',[whole(v) for v in V[:4]],'all safe at t',safe(V,t,N),'last at t',safe([V[4]],t,N))
# §5.3 inequality check k=3..40
ok=all(min(F(k*(k-1)+2,3*k),F((k-1)*(k+2),3*k))>1-F(1,2*k) for k in range(3,200))
print('§5.3 endpoints >1-1/(2k) k=3..199',ok)
# §5.2 (N/2-2)(2/N+5/N^2)<1
print('§5.2', all((F(N,2)-2)*(F(2,N)+F(5,N*N))<1 for N in range(6,400,2)))
print('§6 middle row 1135297 whole-window safe', whole(1135297))
