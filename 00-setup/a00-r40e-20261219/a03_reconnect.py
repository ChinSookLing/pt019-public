# A03 independent: check NEXT-R40 reconnect criterion u_i L >= e+1/N or u_i R >= 1/N - e
# against direct interval test, exact rationals.
import random, math
from fractions import Fraction as F
random.seed(40)
def frac(x): return x-math.floor(x)
def dist(x): f=frac(x); return min(f,1-f)
def direct(us,i,s,N):
    others=[u for j,u in enumerate(us) if j!=i]
    L=min((frac(u*s)-F(1,N))/u for u in others); R=min((1-F(1,N)-frac(u*s))/u for u in others)
    if L<0 or R<0: return None
    a,b=s-L,s+R; ui=us[i]
    # row i safe set: {t: dist(ui t)>=1/N}; does [a,b] meet it?
    k0=math.floor(ui*a)-1
    for k in range(k0, math.floor(ui*b)+2):
        lo=max(a,F(k*N+1,N*ui)); hi=min(b,F(k*N+N-1,N*ui))
        if lo<=hi: return True,L,R
    return False,L,R
bad=tot=0
for _ in range(4000):
    N=random.randint(4,8); us=sorted(random.sample(range(1,40),N-1))
    i=N-2; D=random.choice([97,101,103,107,109,113])*us[i]
    s=F(random.randint(1,D-1),D)
    if any(dist(u*s)<F(1,N) for j,u in enumerate(us) if j!=i): continue
    r=direct(us,i,s,N)
    if r is None: continue
    ok,L,R=r; ui=us[i]
    x=ui*s; e=x-round(x)
    if dist(x)>=F(1,N): crit=True
    else: crit=(ui*L>=e+F(1,N)) or (ui*R>=F(1,N)-e)
    tot+=1
    if crit!=ok: bad+=1
print('A03 reconnect criterion vs direct interval test: cases',tot,'mismatch',bad)
