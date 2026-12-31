"""(Mid) 失败表的明细（精确分数）：θ 安全集分量、所在法里对与 x 坐标、各相邻对中点被哪一行哪一圈挡住。"""
import sys
from fractions import Fraction as F
def fd(x): x%=1; return min(x,1-x)
def farey(N):
    a,b,c,d=0,1,1,N; out=[]
    while F(a,b)<F(1,2):
        out.append((a,b,c,d)); k=(N+b)//d; a,b,c,d=c,d,k*c-a,k*d-b
    return out
def comps(V,N):
    th=F(1,N); pts={F(0),F(1,2)}
    for v in V:
        for k in range(v//2+2):
            for s in (-1,1):
                t=F(N*k+s,N*v)
                if 0<=t<=F(1,2): pts.add(t)
    pts=sorted(pts); ok=lambda t: all(fd(v*t)>=th for v in V)
    segs=[]
    for a,b in zip(pts,pts[1:]):
        if ok((a+b)/2):
            if segs and segs[-1][1]==a: segs[-1][1]=b
            else: segs.append([a,b])
    for p in pts:
        if ok(p) and not any(s[0]<=p<=s[1] for s in segs): segs.append([p,p])
    return sorted(segs)
def show(V,N):
    th=F(1,N); fs=farey(N)
    print('V=%s N=%d 行数=%d'%(V,N,len(V)))
    for a,b in comps(V,N):
        m=(a+b)/2; j,d,f,e=[x for x in fs if F(x[0],x[1])<=m<F(x[2],x[3])][0]
        xa,xb=d*e*(a-F(j,d)),d*e*(b-F(j,d))
        print('   安全分量 [%s,%s] 在 %d/%d<%d/%d，x∈[%s,%s]，中间带 x∈(%s,%s)'%(a,b,j,d,f,e,xa,xb,1-F(d,N),F(e,N)))
    for j,d,f,e in fs:
        t=F(2*j*e+1,2*d*e)
        bl=[(v,round(v*t)) for v in V if fd(v*t)<th]
        print('   中点 %d/%d|%d/%d → t=%s 挡住：%s'%(j,d,f,e,t,' '.join('速度%d第%d圈(‖vt‖=%s)'%(v,k,fd(v*t)) for v,k in bl) or '无（安全）'))
if __name__=='__main__':
  for arg in sys.argv[1:]:
    N,*V=map(int,arg.split(',')); show(tuple(V),N)
