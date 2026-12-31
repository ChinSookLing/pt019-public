# A03 Hesper exact checks for KEY-11 (own code; no author module imported). Python ints/Fractions only.
import sys, random
from fractions import Fraction as Fr
from math import gcd, lcm
from functools import reduce
from itertools import combinations
random.seed(1127)
def lcmr(n): return reduce(lcm, range(1,n+1),1)
def d3(a,d,W,N):
    for v in W:
        r=(a*v)%d
        if N*min(r,d-r)<d: return False
    return True
def d3f(t,W,N): return d3(t.numerator,t.denominator,W,N)
def mindenom(W,N,dmax):
    for d in range(2,dmax+1):
        for a in range(1,d):
            if d3(a,d,W,N): return (d,a)
    return None
def sigma(z,d):
    while True:
        g=gcd(z,d)
        if g==1: return z
        z//=g
out=[]
def P(*s):
    line=' '.join(str(x) for x in s); print(line); sys.stdout.flush()
# ---------- a) X
P('== a) X')
L=lcmr(64); X=[1,L,L+2,2*L,2*L+3,3*L+5,4*L+7]; S=2*L+3
a=Fr(16*L+17,32*L+56); b=Fr(24*L+30,48*L+80)
P('a passes D3 whole X (N=8):', d3f(a,X,8), ' a in lowest terms denom digits', len(str(a.denominator)))
ret=[1,L,L+2,2*L,3*L+5,4*L+7]; J=[0,L//2-1,L//2,L-1,3*L//2+1,2*L+2]
lo=max(Fr(8*j+1,8*v) for v,j in zip(ret,J)); hi=min(Fr(8*j+7,8*v) for v,j in zip(ret,J))
P('intersection of closed intervals [(8j+1)/(8v),(8j+7)/(8v)] = [a,b]:', lo==a, hi==b)
P('strip b-a >= 2/(8S):', b-a>=Fr(2,8*S), ' 8S(b-a)=', float(8*S*(b-a)))
P('circle numbers consistent with 1/2-2/(8L) on retained rows:', all(int(Fr(1,2)*v - Fr(2,8*L)*v)==j for v,j in zip(ret,J)))
# ---------- direct and general G chooser (own implementation of section 2/3 rules)
def split(W,k):
    C=[v for v in W if v%k==0]; V=[v for v in W if v%k!=0]
    if len(V)!=k or any(gcd(v,k)!=1 for v in V) or not C: return None
    return C,V
def chooseG(W,N):
    for k in range(2,N//2+1):
        s=split(W,k)
        if not s: continue
        C,V=s; H=reduce(gcd,C); A=[c//H for c in C]
        for d in range(2,N+1):
            m=sigma(k,d)
            if m>1 and all(u%d for u in A) and all(v%d in (1,d-1) for v in V):
                return (k,d)
    return None
def legacy_brute(W,N):
    n=len(W)
    for k in range(2,N):
        for idx in combinations(range(n),k):
            V=[W[i] for i in idx]; C=[W[i] for i in range(n) if i not in idx]
            if not C or k>len(C)+1: continue
            H=reduce(gcd,C)
            for g in range(k,H+1,k):
                if H%g: continue
                U=[c//g for c in C]
                if any(gcd(v,g)!=1 for v in V): continue
                for d in range(2,N+1):
                    if any(u%d==0 for u in U): continue
                    if any(v%d not in (1,d-1) for v in V): continue
                    for m in range(2,g+1):
                        if g%m: continue
                        bb=g//m
                        if bb%k==0: continue
                        if any((1+r*d)%m==0 for r in range(m)): return (k,d,g,m)
    return None
def generalG(W,N,dcap=None):
    """section 3: shorter-core check with any c/d, d unbounded but d<=min(v+1) over outer v>1."""
    for k in range(2,N//2+1):
        s=split(W,k)
        if not s: continue
        C,V=s; H=reduce(gcd,C); A=[c//H for c in C]
        big=[v for v in V if v>1]
        if not big: continue
        dm=min(v+1 for v in big)
        for d in range(2,dm+1):
            m=sigma(k,d)
            if m<=1 or any(v%d not in (1,d-1) for v in V): continue
            for c in range(1,d):
                if d3(c,d,A,N): return (k,d,c)
    return None
# ---------- b) section 3 example
P('== b) section 3 example')
W=[1,14,16,21,24,26,30]
P('13/22 D3:', d3(13,22,W,8), ' 3/17 D3:', d3(3,17,W,8))
P('direct G (own chooseG):', chooseG(W,8), ' brute legacy:', legacy_brute(W,8))
P('general G (own):', generalG(W,8))
C,V=split(W,2); H=reduce(gcd,C); A=[c//H for c in C]
P('k=2 split V=',V,'A=',A,' sigma_11(2)=',sigma(2,11),' V mod 11=',[v%11 for v in V],' 2/11 passes A:', d3(2,11,A,8))
# reconstruct time: q=sigma_d(x), x=H/k
x=H//2; q=sigma(x,11); s_=x//q; g=2*s_; m=sigma(2,11); bb=g//m
a_=(2*pow(q,-1,11))%11; r=(-a_*pow(11,-1,m))%m
P('x,q,s,g,m,b,r =',x,q,s_,g,m,bb,r)
for j in range(g):
    t=Fr(a_+11*j, g*11)
    P('  j=%d t=%s D3=%s'%(j,t,d3f(t,W,8)))
