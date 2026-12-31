"""Build compact interval certificates. Reproduction does not need this generator."""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import sys

def candidates():
    n=2**15
    r=[F(1) for _ in range(n)]
    e=[1]*n
    prime=[True]*n
    for p in range(2,n):
        if not prime[p]:continue
        for m in range(2*p,n,p):prime[m]=False
        if p>=5:
            for m in range(p,n,p):
                r[m]*=F(p,p-1)
                e[m]*=2
    C=[]
    for s in range(1,n):
        f=(1+s%2)*e[s]
        c=2-s%2
        t=1/(18*r[s])-F(c,64)
        if t<=0 or max(64,2*s)*t<=f:C.append((s,r[s],f,c))
    return C

def edges(n,s):
    limit=(4*n-1)//3
    if s%2 and 3*s>n:limit=4*n//3
    used=set()
    for b in range(limit,n,-1):
        d=b+s
        if (s%2 and b%4) or gcd(b,s)>1:continue
        if 2*d>3*n and d%3==0:continue
        if d in used:continue
        used.add(b)
        yield b

def build():
    yield '# a  s  Nlo  Nhi  b_1 ... b_j   (d_i=b_i+s)'
    C=candidates()
    for a in range(1,len(C)+1):
        intervals=[(s,max(a*64,2*s),min(65535,int((f+c*a)*18*r))) for s,r,f,c in C]
        possible=[z for z in intervals if z[1]<=z[2]]
        if len(possible)<a:continue
        for s,n,hi in possible:
            need=(2-s%2)*a+1
            while n<=hi:
                bs=list(edges(n,s))[:need]
                assert len(bs)==need
                end=min(hi,min(bs)-1)
                if 3*max(bs)==4*n:end=n
                yield ' '.join(map(str,[a,s,n,end]+bs))
                n=end+1

if __name__=='__main__':
    Path(sys.argv[1]).write_text('\n'.join(build())+'\n',encoding='utf8')
