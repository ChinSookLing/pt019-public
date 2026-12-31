import sys,time
sys.path.insert(0,'/workspace/work/r61/e/x/PT019-R61-A00-E')
import witness61 as w
from fractions import Fraction as F
from math import gcd
N=13
t0=time.time()
out=[]
for (i,j,sg) in [(2,7,1),(1,12,-1),(5,6,-1)]:
    g=w.geometry(N,i,j,sg)
    al=g.allowed()
    for b in (al[0],al[-1]):
        for h in (1,7,g.D):
            r=w.counter(N,i,j,sg,b,h)
            # independent: H_b, G_b membership, blockers by H, child thresholds C=N-1
            D=g.D;H=lambda z:w.bound(z,D,N)
            t=r['child'];p=r['p_minus']
            assert w.fold(b*p,D)>H(b) and w.fold(b*(p+1),D)>H(b)
            Y=[z for z in g.Z if z!=b]
            assert any(w.fold(y*p,D)<=H(y) for y in Y) and any(w.fold(y*(p+1),D)<=H(y) for y in Y)
            assert all((N-1)*w.norm(y*t)>=1 for y in Y)
            assert w.norm(h*t)>=F(1,6)
            out.append(f"N=13 (i,j,sign)=({i},{j},{sg}) b-idx={'first' if b==al[0] else 'last'} h={'D' if h==D else h}: TEST pass, ||h u||={float(w.norm(h*t)):.4f}")
print("\n".join(out));print("secs",round(time.time()-t0))
