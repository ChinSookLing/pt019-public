"""Independent finite checks and statement comparisons. Python 3.9+."""
from pathlib import Path
import re
from zipfile import ZipFile
from hashlib import sha256
from math import gcd
from fractions import Fraction as F
root=Path(__file__).resolve().parents[1]
data=root/'source'/'PT019-DOUBLE-A02.zip'
assert sha256(data.read_bytes()).hexdigest()=='5a17db3c4f37661f2a6237e2e927a525fa26cecfe19e56b02cab5ad5e1fa2048'
with ZipFile(data) as f:
    assert f.testzip() is None
    lines=f.read('SHA256SUMS').decode().splitlines()
    assert len(lines)==8
    for line in lines:
        h,name=line.split()
        assert sha256(f.read(name)).hexdigest()==h
    assert (root/'lean'/'Double.lean').read_bytes()==f.read('lean/Double.lean')
    before=f.read('lean/Double2.lean').decode()
    after=(root/'lean'/'D1.lean').read_text()
    def head(text,key):
        return text.split('theorem '+key+' ',1)[1].split(':= by',1)[0]
    for key in ('D1','D1S'): assert head(before,key)==head(after,key)
    def norm(txt):
        return re.sub(r'\s+','',txt.replace('ℕ','Nat').replace('p.Prime','PrimeP p'))
    alt=(root/'lean'/'LayerLift.lean').read_text()
    assert norm(head(before,'D2'))==norm(head(alt,'D2'))
    print("Opus SHA and 8 entries checked. Double unchanged. D1,D1S headers identical.")
    print("D2 outer header matches after normalizing notation. S=List, PrimeP by divisors.")
def dist(t):return min(t%1,(-t)%1)
def failures(V,n,t):return [v for v in V if n*dist(v*t)<1]
def score(V,t):return min(dist(v*t) for v in V)
def family(k,d):
    assert k>=3 and k%2 and d in (k,k+1)
    n=3*d+1
    L=3*d*d
    B=[1+(-j%d)*(L//d) for j in range(k)]
    C=[L//3+h*L for h in range(n-1-k)]
    V=B+C
    t,s=F(1,L),F(1,d)
    assert len(set(V))==n-1 and gcd(*V)==1 and min(V)>0
    assert all(v%d==1 for v in B)
    assert all((v%d)==0 and (3*v)%L==0 and v%L==L//3 for v in C)
    assert all(n*dist(r*s)>3 for r in range(1,d))
    for j in range(k):
        assert failures(B,n,t+j*s)==[B[j]]
    assert n*score(V,F(d+int(d%3==0),L))>1
    old=2*t+(k-1)*s
    new=old+s
    assert score(C,old)==score(C,new)==F(1,3)
    assert failures(V,n,old)==[B[k//2]]
    if d==k+1:
        assert n*dist(k*s)>3 and n*score(V,new)>1
    else:
        assert dist(k*s)==0 and failures(V,n,new)==[1]
def small():
    V=[1,37,25,4,8,12,16,20,28,32,36,40]
    z=(1,13,25,26,38)
    bad=[failures(V,13,F(j,48)) for j in z]
    assert bad==[[1],[37],[25],[37],[]]
    print("N=13 k=3, /48 numerators",z,"vetoes",bad,"minima",*[str(score(V,F(j,48))) for j in z])
    n=6;p=2;a=e=1;q=p**a;B=[1,3];C=[2,4,8]
    W=sorted({p**r*(v//q) for v in C for r in range(e+1)})
    u=F(1,3)
    assert len(W)<=n-2 and score(W,u)>=F(1,len(W)+1)
    labels=[(p**r*u+j)/q for r in range(e+1) for j in range(q) if not r or j%p]
    assert sum(gcd(v,q) for v in B)<len(labels)==q+e*(q-q//p)
    safe=[t for t in labels if n*score(C+B,t)>=1]
    assert safe==[F(1,6),F(5,6)]
    print("D2 N=6, reduced",W,"u =",u,"safe",*[str(t) for t in safe])
small()
for k in range(3,64,2):
    for d in (k,k+1): family(k,d)
print("31 odd k values 3..63. 31 repairs + 31 failures without r=k.")
