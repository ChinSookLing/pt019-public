"""第 2、4、5 项：定理 C（N=2..300、每个缺值 w）、§4 一行两标号（穷举）、各取等处。自写 D3，不用作者脚本。"""
from fractions import Fraction as F
from math import gcd, lcm
def ok(n,v,a,d): r=a*v%d; return n*min(r,d-r)>=d
# 定理 C
tot=bad=veto=0; pbad=0; cases={'2w>N':0,'2w<=N':0,'2w=N':0,'w=N':0}
for N in range(2,301):
    for w in range(1,N+1):
        if 2*w>N: a,d=1,w; cases['2w>N']+=1
        else:
            a=(2*N-1)//w; d=a*w+1; cases['2w<=N']+=1
            if not (N+w<d<=2*N): pbad+=1
        if 2*w==N: cases['2w=N']+=1
        if w==N: cases['w=N']+=1
        V=[v for v in range(1,N+1) if v!=w]; tot+=1
        if not all(ok(N,v,a,d) for v in V): bad+=1
        if not ok(N,w,a,d): veto+=1
print(f'定理 C：N=2..300 每个缺值 w 共 {tot} 张；时间失败 {bad}；缺值 w 本身被否决 {veto}/{tot}；p=aw+1∉(N+w,2N] 的 {pbad}；分支计数 {cases}')
# 全列 1..N 无解（端点族）
for N in range(2,13):
    V=range(1,N+1); has=any(all(ok(N,v,N*k+1,N*w) for v in V) for w in V for k in range(w) if 2*(N*k+1)<=N*w)
    assert not has
print('全列 1..N（N 行）：N=2..12 端点族全部无解')
# §4 一行两标号：N≤600，4h≤N，近端 x<y∈[N−h,N]，非快 2hv<N² 的 v 是否能被 x,y 同时整除（含 y=N）
cnt=0; minmargin=None
for N in range(8,601):
    for h in range(1,N//4+1):
        for x in range(N-h,N+1):
            for y in range(x+1,N+1):
                L=lcm(x,y)
                m=F(2*h*L,N*N)        # 最小公倍数行的 2hv/N²，须 ≥1（即必为快行）
                if minmargin is None or m<minmargin[0]: minmargin=(m,N,h,x,y)
                if 2*h*L<N*N: cnt+=1
print(f'§4 spread：N=8..600、全部 h≤N/4、全部近端对：非快行同时整除两标号的情形 {cnt}；2h·lcm/N² 最小值 {float(minmargin[0]):.4f}（N={minmargin[1]},h={minmargin[2]},x={minmargin[3]},y={minmargin[4]}）')
