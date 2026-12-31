import random
from fractions import Fraction as F
from math import gcd, lcm, floor, ceil
def ok(N,w,t): x=(w*t)%1; return N*min(x,1-x)>=1
def good(N,V,t): return all(ok(N,w,t) for w in V)
out=[]
# 1. N=6 (1,3,4,5,9) prefix table
N=6; V=[1,3,4,5,9]; L=lcm(*V)
out.append(f'1/6 safe for V: {good(N,V,F(1,6))}')
for k in range(1,5):
    core=V[:k]; tail=V[k:]; n=k+1; D=6*n*L
    # safe components of core at 1/n on [0,1]: sample cut points
    cuts=sorted({F(n*j+s,n*v) for v in core for j in range(v+1) for s in (1,-1) if 0<=F(n*j+s,n*v)<=1})
    comps=[]
    for a,b in zip(cuts,cuts[1:]):
        if good(n,core,a) and good(n,core,b) and good(n,core,(a+b)/2):
            if comps and comps[-1][1]==a: comps[-1]=(comps[-1][0],b)
            else: comps.append((a,b))
        elif good(n,core,a) and (not comps or comps[-1][1]!=a) and not good(n,core,(a+b)/2):
            comps.append((a,a))
    if good(n,core,cuts[-1]) and (not comps or comps[-1][1]!=cuts[-1]): comps.append((cuts[-1],cuts[-1]))
    comps=[c for c in comps if c[0]<=F(1,2)] if k>1 else comps
    rows=[]
    for (a,b) in comps:
        m=(a+b)/2; lo=F(0);hi=F(1)
        for v in core:
            j=floor(v*m)
            lo=max(lo,F(6*j+1,6*v)); hi=min(hi,F(6*j+5,6*v))
        cells=[x for x in range(ceil(lo*D),floor(hi*D)+1)]
        blk=sum(sum(1 for x in cells if not ok(6,w,F(x,D))) for w in tail)
        ded=0
        for i,w in enumerate(tail):
            best=0
            for u in tail[:i]:
                g=gcd(u,w); cnt=sum(1 for x in cells if any(abs(F(x,D)-F(c,g))<F(1,6*w) for c in (round(F(x,D)*g),)) )
                best=max(best,cnt)
            ded+=best
        safe=sum(1 for x in cells if good(6,V,F(x,D)))
        rows.append((str(a),str(b),str(lo),str(hi),len(cells),blk,ded,len(cells)-blk+ded,safe))
    out.append(f'k={k}: '+'; '.join(f'comp[{r[0]},{r[1]}]->[{r[2]},{r[3]}] cells {r[4]} blocked {r[5]} maxded {r[6]} balance {r[7]} truesafe {r[8]}' for r in rows))
# 2. §3 (3)
random.seed(3); tot=bad=0
for it in range(20000):
    N=random.randint(4,40); q=random.randint(N+1,3*N//2) if 3*N//2>N else None
    if not q: continue
    ell=q-N
    V=[]
    while len(V)<N-1:
        v=random.choice([random.randint(1,3*N),random.randint(1,10**6)])
        if gcd(v,q)==1: V.append(v)
    found=False
    for H in sorted(set(V)):
        s=sum(1 for v in V if v<H); h=sum(1 for v in V if ell*v>(N-ell)*H)
        if s+2*h<ell: found=True;break
    if not found: continue
    tot+=1
    if not any(good(N,V,F(N*H*a+ell,N*H*q)) for a in range(1,q)): bad+=1; print('FAIL',N,q,H,V)
out.append(f'sec3 (3) random tables meeting (3): {tot}, no t_a works {bad}')
# 3. 46 example
N=46;q=59;H=767
V=[1,2]+[46*H//13*(j)+1 for j in (55,52,49,46,43)]
blocked=set([1,58,29,30])|set(range(3,18))
rest=[a for a in range(1,59) if a not in blocked and a!=2]
V+= [H+((-pow(a,-1,59))%59) for a in rest]
wins=[a for a in range(1,q) if good(N,V,F(N*H*a+13,N*H*q))]
out.append(f'46 example rows {len(V)} coprime59 {all(gcd(v,59)==1 for v in V)} winning a {wins} t2 {F(N*H*2+13,N*H*q)} =5429/160126 {F(N*H*2+13,N*H*q)==F(5429,160126)}')
# 4. non-strict example
for qq in (5,7,11,13):
    N=qq-1;H=N*qq; V=[1]+[H+j for j in range(2,qq-1)]
    w1=[a for a in range(1,qq) if good(N,V,F(N*H*a+1,N*H*qq))]
    V2=[H+1]+V[1:]; w2=[a for a in range(1,qq) if good(N,V2,F(N*H*a+1,N*H*qq))]
    out.append(f'nonstrict q={qq}: wins {w1}, 1/N safe {good(N,V,F(1,N))}; with H+1: wins {w2}')
print('\n'.join(out))
