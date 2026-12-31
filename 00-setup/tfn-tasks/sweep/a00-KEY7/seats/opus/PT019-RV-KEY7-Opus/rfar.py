"""第 3 项：远端零差 v=r·w（r·w>n，确实进入 far 分支），及 v+w、候选分母公倍数等对抗外行；记录实际分支。"""
import sys, importlib.util, random
from fractions import Fraction as F
from math import gcd, lcm
sys.path.insert(0, sys.argv[1])
spec=importlib.util.spec_from_file_location('a00reader', sys.argv[1]+'/reader.py'); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
def D3(n,V,t): a,d=t.numerator,t.denominator; return 0<a<d and all(n*min(a*v%d,d-a*v%d)>=d for v in V)
def Fc(d,X): return sum(1 for z in range(1,X+1) if gcd(z,d)==1)
random.seed(8); st={}; bad=[]
for (n,J,k) in ((6000,20,1),(9000,25,1),(14000,40,1),(20000,60,1),(60000,40,2)):
    D=32*k*J; H=64*k*J+J; X=2*n-2*D
    ws=sorted({n//17+1+random.randint(0,50) for _ in range(3)}|{n//3,n//2+7,n-H-1})
    for w in ws:
        if not w<n-H or not Fc(w,X)-Fc(w,X-J)>k*(16*k+3): st['(7.3)不成立跳过']=st.get('(7.3)不成立跳过',0)+1; continue
        U=[v for v in range(1,n+1) if v!=w][:n-1-k]
        cands=[d for d in range(X-J+1,X+1) if gcd(d,w)==1]
        Vs=[]
        for r in range(2,16*k+2):
            if r*w>n: Vs.append([r*w]+[r*w+w*(i+1) for i in range(k-1)])
        Vs.append([lcm(*cands)]*k)
        Vs.append([lcm(*cands[:2])-w]*k)
        Vs.append([lcm(*cands[:2])+3*w for _ in range(k)])
        for V in Vs:
            V=V[:k]; lg=[]
            try: t=R.sparse(n,U,V,k,J,log=lg)
            except Exception as e: bad.append((n,J,w,V,repr(e)[:60])); continue
            br=lg[0][0] if lg else 'delete'
            key=(br,'None' if t is None else 'ok'); st[key]=st.get(key,0)+1
            if t is not None: assert D3(n,U+V,t)
            else: bad.append((n,J,w,V,'None'))
print('far 零差与对抗（(7.3) 成立且 r·w>n）：',st); print('异常或 None：',bad[:6])
