"""第 2、4 项补：§6.1 数值独立核；big13 对抗（g 与 6 互素；外行针对 Z 候选与四个标号）。"""
import sys, importlib.util, random
from math import gcd, lcm
from itertools import combinations
sys.path.insert(0, sys.argv[1])
spec=importlib.util.spec_from_file_location('a00reader', sys.argv[1]+'/reader.py'); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
N=30038; Dd=[30030,30036,30037,30038]; Z=[53,59,61,67]
pl=min(lcm(a,b) for a,b in combinations(Dd,2))
print('两两 lcm 最小',pl,'；8×=',8*pl,'> N²=',N*N,8*pl>N*N)
print('Z 与前三标号互素',all(gcd(z,d)==1 for z in Z for d in Dd[:3]),'；d+z>N',all(d+z>N for z in Z for d in Dd[:3]),'；384z≤d',all(384*z<=d for z in Z for d in Dd[:3]))
rz=[r*z for z in Z for r in range(1,49)]; print('192 个 rz 互异',len(set(rz))==192,'最大',max(rz))
U=R.kept13(); print('四标号不整除核心任一行',all(u%d for u in U for d in Dd))
def D3(n,V,t): a,d=t.numerator,t.denominator; return 0<a<d and all(n*min(a*v%d,d-a*v%d)>=d for v in V)
random.seed(13); st={}; bad=[]
L=lcm(*Dd)
for trial in range(40):
    g=random.choice([1,5,7,11,25,35,143,10**6+1 if gcd(10**6+1,6)==1 else 7])
    V=[]
    for _ in range(3):
        c=random.randint(0,5)
        if c==0: V.append(L*random.randint(1,5))
        elif c==1: d=random.choice(Dd[:3]); z=random.choice(Z); V.append(random.randint(1,48)*z+d*random.randint(1,10**6))  # 刚好删去某个 z
        elif c==2: V.append(random.choice(Dd)*random.randint(1,30000//8))          # 非快标号倍数
        elif c==3: V.append(lcm(Dd[0],Dd[3])*random.randint(1,3))
        elif c==4: V.append(random.randint(1,10**15))
        else: V.append(random.choice(Z)*random.randint(1,10**9))
    lg=[]
    try: t=R.big13(g,V,log=lg)
    except Exception as e: bad.append((g,V,repr(e)[:60])); continue
    ok=D3(N,[g*u for u in U]+V,t); st[ok]=st.get(ok,0)+1
print('big13 对抗 40 次：本席 D3 通过/失败',st,'；异常',bad[:3])
