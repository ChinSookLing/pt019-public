"""O3 补：N=6、p=11，速度 1..300，每个折叠类恰一行、最大行不在末类、(8.2) 失败、分母 2..12 全失败、menu/end_peak 失手。看最慢解的位置。"""
import sys, importlib.util, random
from fractions import Fraction as F
from math import gcd
sys.path.insert(0, sys.argv[1])
spec=importlib.util.spec_from_file_location('a00r', sys.argv[1]+'/reader.py'); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
def ok(n,V,a,d): return 0<a<d and all(n*min(a*v%d,d-a*v%d)>=d for v in V)
def first(n,V):
    for t in sorted({F(n*k+1,n*w) for w in V for k in range(w) if 2*(n*k+1)<=n*w}):
        if ok(n,V,t.numerator,t.denominator): return t
n=6; p=11; random.seed(31); c={}; ex=[]
fold=lambda v:min(v%p,p-v%p)
for _ in range(300000):
    V=sorted(random.sample(range(1,301),5))
    if sorted(fold(v) for v in V)!=[1,2,3,4,5]: continue
    M=V[-1]
    if fold(M)==5: continue
    if all((n-1)*v<=M for v in V if (v+2*M)%p==0): continue
    c['同型']=c.get('同型',0)+1
    if any(ok(n,V,a,d) for d in range(2,13) for a in range(1,d)): continue
    c['分母≤12全败']=c.get('分母≤12全败',0)+1
    if R.end_peak(n,V) is not None or R.menu(n,V) is not None: continue
    c['菜单也失手']=c.get('菜单也失手',0)+1
    t=first(n,V); assert t is not None,V
    ex.append((t.denominator,V,t))
ex.sort(reverse=True)
print('统计',c)
for d,V,t in ex[:8]: print('  ',V,'首解',t,'余数',[v%p for v in V])
