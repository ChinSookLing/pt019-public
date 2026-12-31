"""第 2、3、6(a) 项：在 (7.2)/(7.3) 由本席独立算得成立的输入上，对抗外行打 reader.front / reader.sparse。
reader 返回时间都由自己的 check 验过；另以本席 D3 再验。失败模式只有 None / 异常，二者在条件成立时即为证明缺口。"""
import sys, importlib.util, random
from fractions import Fraction as F
from math import gcd, lcm, prod
sys.path.insert(0, sys.argv[1])
spec=importlib.util.spec_from_file_location('a00reader', sys.argv[1]+'/reader.py'); R=importlib.util.module_from_spec(spec); spec.loader.exec_module(R)
def D3(n,V,t): a,d=t.numerator,t.denominator; return 0<a<d and all(n*min(a*v%d,d-a*v%d)>=d for v in V)
def Fc(d,X): return sum(1 for z in range(1,X+1) if gcd(z,d)==1)
random.seed(7); log=[]
def run(name,fn,n,V):
    try: t=fn()
    except Exception as e: log.append((name,'异常',repr(e)[:80],n,V[-3:])); return 'exc'
    if t is None: log.append((name,'None',n,V[-3:] if len(V)>3 else V)); return 'none'
    assert D3(n,V,t); return 'ok'
# ---- near（front）：k=1,2,3；只取全部近端 d<n 满足 (7.2) 的 n ----
st={}
for k in (1,2,3):
    A=32*k*k; ns=[]
    n=32*k*k
    while len(ns)<4 and n<60000:
        if all(Fc(d,d//A)>A for d in range(n-k,n)): ns.append(n)
        n+= 1 if len(ns)==0 else random.randint(50,400)
    for n in ns:
        labels=list(range(n-k,n+1)); H=k
        pools=[]
        for _ in range(60):
            V=[]
            for _ in range(k):
                c=random.randint(0,6)
                if c==0: V.append(random.choice(labels)*random.randint(1,(n*n)//(2*H*max(labels))))   # 非快近端倍数
                elif c==1: V.append(lcm(*labels)*random.randint(1,5))                                # 全部标号公倍数（快）
                elif c==2: d=random.choice(labels[:-1]); z=random.randint(H+1,d//A); r=random.randint(1,16*k); V.append(r*z+d*random.randint(1,50))  # v≡rz
                elif c==3: V.append(n*random.randint(1,10**6))
                elif c==4: V.append(random.randint(n+1,10**12))
                elif c==5: d=random.choice(labels[:-1]); V.append(d*random.randint(1,(n*n)//(2*H*d)))
                else: V.append(prod(labels[:-1]))
            Vt=list(range(1,n-k))+V
            r=run(f'front k={k}',lambda:R.front(n,k,V),n,Vt); st[r]=st.get(r,0)+1
print('near/front（所有近端 d 满足 (7.2) 的 n）：',st)
# ---- far（sparse 给定 J）：k=1，挑 n、J、w 使 4H≤n、w<n−H、(7.3) 成立 ----
st={}
for (n,J) in ((6000,20),(9000,25),(14000,40),(20000,60)):
    k=1; D=32*k*J; H=64*k*J+J; X=2*n-2*D
    for w in (1,2,3,6,30,97,210,n-H-1):
        if not w<n-H: continue
        if not Fc(w,X)-Fc(w,X-J)>k*(16*k+3): continue
        U=[v for v in range(1,n+1) if v!=w and v<=n][:n-2]
        cands=[d for d in range(X-J+1,X+1) if gcd(d,w)==1]
        for c in range(9):
            if c<6: V=[w*(c+2)*1]                     # v=r·w 零差（r=2..7）
            elif c==6: V=[w*(16*k+1)]
            elif c==7: V=[lcm(*cands)]                  # 全部候选分母公倍数（快）
            else: V=[lcm(*cands[:3])-w]                 # v+w 被三个候选整除
            if len(U)+len(V)>=n: U2=U[:n-1-len(V)]
            else: U2=U
            Vt=U2+V
            r=run(f'far n={n} J={J} w={w} c={c}',lambda:R.sparse(n,U2,V,k,J),n,Vt); st[r]=st.get(r,0)+1
print('far/sparse（(7.3) 成立）：',st)
for e in log[:12]: print('  ',e)
