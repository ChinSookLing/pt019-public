"""第 2 项补：near 分支强制走 attach（每个标号的倒数都被外行挡，近端只剩快倍数）。"""
import sys, importlib.util, random
from math import gcd, lcm, prod
sys.path.insert(0, sys.argv[1])
spec=importlib.util.spec_from_file_location('a00reader', sys.argv[1]+'/reader.py'); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
def D3(n,V,t): a,d=t.numerator,t.denominator; return 0<a<d and all(n*min(a*v%d,d-a*v%d)>=d for v in V)
def Fc(d,X): return sum(1 for z in range(1,X+1) if gcd(z,d)==1)
random.seed(9); st={}; bad=[]
for k in (1,2,3):
    A=32*k*k; found=0; n=32*k*k
    while found<5 and n<80000:
        n+=1
        if not all(Fc(d,d//A)>A for d in range(n-k,n)): continue
        found+=1; labels=list(range(n-k,n+1)); L=lcm(*labels)
        for trial in range(30):
            # 一行=全部标号的公倍数（快）；其余行：近端非快倍数 / v≡rz 型 / 与公倍数同余
            V=[L*random.randint(1,9)]
            for _ in range(k-1):
                d=random.choice(labels[:-1]); c=random.randint(0,2)
                if c==0: V.append(d*random.randint(1,max(1,(n*n)//(2*k*d)-1)))
                elif c==1: z=random.randint(k+1,max(k+1,d//A)); V.append(random.randint(1,16*k)*z+d*random.randint(1,10**6))
                else: V.append(L*random.randint(1,9)+random.randint(-3,3)*d)
            V=[abs(v) or 1 for v in V]; lg=[]
            try: t=R.front(n,k,V,log=lg)
            except Exception as e: bad.append((k,n,V,repr(e)[:60])); continue
            key=(k,lg[-1][0] if lg else '?','None' if t is None else 'ok'); st[key]=st.get(key,0)+1
            if t is None: bad.append((k,n,V,'None'))
            else: assert D3(n,list(range(1,n-k))+V,t)
print('near 强制 attach：',st); print('None/异常：',bad[:6])
