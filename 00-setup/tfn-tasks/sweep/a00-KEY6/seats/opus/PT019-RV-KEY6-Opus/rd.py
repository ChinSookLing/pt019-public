"""用 A00 reader.series 读时（从隔离目录以路径载入），本席自写 D3 复核。对抗取值。"""
import sys, importlib.util, random
from fractions import Fraction as F
sys.path.insert(0, sys.argv[1])
spec=importlib.util.spec_from_file_location('a00reader', sys.argv[1]+'/reader.py'); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
def fd(x): x%=1; return min(x,1-x)
random.seed(66); tot=bad=0; ex=[]
from math import lcm
for _ in range(3000):
    N=random.randint(5,12); H=N-3; g=random.choice([1,2,3,4,5,6,8,9,12,16,30,64,random.randint(1,10**4)])
    l3=lcm(H+1,H+2,H+3)
    s=random.choice([random.randint(1,3*H+2),3*H-1,3*H,3*H+1,g,g*H,random.randint(1,10**6)])
    b=random.choice([s,s*random.randint(2,50),l3*random.randint(1,500),g*random.randint(1,H),random.randint(1,10**9),720720])
    t=R.series(N,g,s,b); V=[g*c for c in range(1,H+1)]+[s,b]; tot+=1
    if not (t is not None and 0<t<1 and all(fd(v*t)>=F(1,N) for v in V)): bad+=1; ex.append((N,g,s,b,t))
print(f'reader.series 对抗 {tot} 次（N=5..12，g 至 10^4，s 至 10^6，b 至 10^9），本席 D3 失败 {bad}', ex[:3])
