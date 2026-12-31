"""O4：定理 A (8.1) 的时间，自写 D3 逐张验；穷举小盒 + 边界定向。"""
import itertools, random
from fractions import Fraction as F
def ok(n,V,t): a,d=t.numerator,t.denominator; return 0<a<d and all(n*min(a*v%d,d-a*v%d)>=d for v in V)
def t81(n,V):
    p=2*n-1; w=V[0]; M=V[-1]
    return F(1,p)+F(n-1,n*p*w) if M<=(n-1)*w else F(2,p)-F(n-1,n*p*M)
def ontoA(n,V): p=2*n-1; return all(V[i]%p==i+1 for i in range(n-1)) and V[-1]==max(V)
tot=bad=edge=0; badex=[]
# 穷举：v_i = i + p·c_i，c_i 0..K
for n,K in ((3,60),(4,25),(5,10),(6,6)):
    p=2*n-1
    for cs in itertools.product(range(K+1),repeat=n-1):
        V=[i+1+p*c for i,c in enumerate(cs)]
        if V[-1]!=max(V): continue
        tot+=1; t=t81(n,V)
        if V[-1]==(n-1)*V[0]: edge+=1
        if not ok(n,V,t): bad+=1; badex.append((n,V))
print(f'穷举（N=3 c≤60、N=4 c≤25、N=5 c≤10、N=6 c≤6）：{tot} 张，(8.1) 时间失败 {bad}，其中恰在分支交界 M=(N−1)w 的 {edge} 张；例 {badex[:3]}')
# 边界定向：M=(N−1)w+δ（δ=−1,0,1），w 极小/极大，前段有接近 M 的值
random.seed(4); tot=bad=0
for _ in range(20000):
    n=random.randint(3,14); p=2*n-1
    w=random.choice([1, 1+p*random.randint(0,3), 1+p*random.randint(10**6,10**7), 1+p*random.randint(10**30,10**31)])
    if w%p!=1: w=1+p*(w//p)
    target=(n-1)*w+random.choice([-1,0,1,random.randint(-p*5,p*5)])
    M=target-((target-(n-1))%p)       # M≡N−1
    if M<=0: M+=p*((-M)//p+1)
    V=[w]
    for i in range(2,n-1):
        x=random.choice([i, i+p*random.randint(0,max(0,(M-i)//p)), M-((M-i)%p) if M-((M-i)%p)>0 else i])
        if x%p!=i: x=i+p*(x//p)
        V.append(min(x,M-((M-i)%p)) if x>M else x)
    V.append(M)
    if not ontoA(n,V) or V[0]<=0: continue
    tot+=1
    if not ok(n,V,t81(n,V)): bad+=1; print('FAIL',n,V)
print(f'边界定向（M=(N−1)w+δ、w 至 10^32、前段贴近 M）：{tot} 张，失败 {bad}')
# N=3、4 的分支交界逐个
for n in (3,4):
    p=2*n-1
    for w in range(1,400,p):
        for M in ((n-1)*w-p,(n-1)*w,(n-1)*w+p):
            if M%p!=(n-1)%p or M<w: continue
            V=[w]+[i for i in range(2,n-1)]+[M]
            assert ok(n,V,t81(n,V)),(n,V)
print('N=3、4 分支交界附近逐个通过')
