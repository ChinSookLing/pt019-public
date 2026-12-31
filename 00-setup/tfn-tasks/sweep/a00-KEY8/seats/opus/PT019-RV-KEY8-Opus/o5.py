"""O5：定理 C 对抗 reader.narrow（作者分支表＋下降）；返回时间再由本席 D3 复核；异常即为证明／实现缺口。"""
import sys, importlib.util, random
from math import gcd, lcm
sys.path.insert(0, sys.argv[1])
spec=importlib.util.spec_from_file_location('a00r', sys.argv[1]+'/reader.py'); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
def ok(n,V,t): a,d=t.numerator,t.denominator; return 0<a<d and all(n*min(a*v%d,d-a*v%d)>=d for v in V)
random.seed(5); tags={}; bad=[]; tot=0
for N in (49,50,111,112,113,299,300,301):
    L7=lcm(*range(2,N//7+1)); L3=lcm(*range(2,N//3+1))
    for _ in range(250 if N<200 else 120):
        c=random.randint(0,3)
        if c==0: M=random.randint(1,N); D=M
        elif c==1: M=random.randint(N,10**6); D=N
        elif c==2: M=random.choice([10**40+7,2**80,L3*random.randint(1,9)]); D=N
        else: M=random.randint(1,10**4); D=random.randint(0,min(M,N))
        U=[random.choice([M,M+D,random.randint(M,M+D)]) for _ in range(N-3)]
        g=random.choice([1,2,3,4,6,12,30,210,2**20,3**12,random.randint(1,10**9)])
        def pick():
            r=random.randint(0,9)
            return [1,2,random.randint(1,D+2),D,M,2*M,g*random.randint(1,50),L7*random.randint(1,3),L3,random.randint(1,10**30)][r]
        s=pick(); b=random.choice([s,pick(),s*random.randint(2,9)])
        s=max(1,s); b=max(1,b); tot+=1
        try: tag,dep,t=R.narrow(N,U,M,D,g,s,b)
        except Exception as e: bad.append((N,M,D,g,s,b,repr(e)[:60])); continue
        if not ok(N,[g*u for u in U]+[s,b],t): bad.append((N,M,D,g,s,b,'D3 失败'))
        tags[tag]=tags.get(tag,0)+1
print(f'定理 C 对抗：{tot} 次；分支分布 {tags}；异常或 D3 失败 {len(bad)}',bad[:5])
