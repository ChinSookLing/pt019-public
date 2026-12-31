"""N−1 行、满足前提的表：安全集总长、各分量的 x 坐标、哪些中点安全（证书）。按安全集总长升序。"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from detail import comps, farey, F, fd
rows=[]
for f in sys.argv[1:]:
    N=int(f.split('_')[1])
    for line in open(f):
        V=tuple(int(x) for x in line.split() if x.isdigit())
        if V: rows.append((N,V))
rows=sorted(set(rows))
out=[]
for N,V in rows:
    cs=comps(V,N); L=sum(b-a for a,b in cs); fs=farey(N)
    mids=[(j,d,fn,e,F(2*j*e+1,2*d*e)) for j,d,fn,e in fs if all(fd(v*F(2*j*e+1,2*d*e))>=F(1,N) for v in V)]
    xs=[]
    for a,b in cs:
        m=(a+b)/2; j,d,fn,e=[x for x in fs if F(x[0],x[1])<=m<F(x[2],x[3])][0]
        xs.append(('%d/%d|%d/%d'%(j,d,fn,e),str(d*e*(a-F(j,d))),str(d*e*(b-F(j,d)))))
    out.append((L,N,V,xs,[('%d/%d|%d/%d'%(j,d,fn,e),str(t)) for j,d,fn,e,t in mids]))
for L,N,V,xs,m in sorted(out): print('N=%d V=%s 安全集总长(半圈)=%s 分量(对,x 起,x 止)=%s 安全中点=%s'%(N,V,L,xs,m))
