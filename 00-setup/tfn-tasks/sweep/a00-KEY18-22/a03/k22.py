import random, json, sys, time
from fractions import Fraction as F
from math import gcd, floor
from functools import reduce
def egcd_vec(W):
    g=0; c=[]
    for w in W:
        # solve u*g + v*w = gcd
        a,b,x0,x1,y0,y1=g,w,1,0,0,1
        while b:
            q=a//b; a,b=b,a-q*b; x0,x1=x1,x0-q*x1; y0,y1=y1,y0-q*y1
        c=[t*x0 for t in c]+[y0]; g=a
    assert g==1 and sum(x*y for x,y in zip(c,W))==1
    return c
def label(W,i,a):
    wi=W[i]
    return [ (a*wk)//wi+1 if k<i else -((-a*wk)//wi) for k,wk in enumerate(W)]
def find_collision(W,R,mode='random',budget=400000):
    m=len(W); N=m+1; Q=N*m//2; u=egcd_vec(W); S=sum(W)
    seen={}
    def proc(i,a):
        y=label(W,i,a); c=sum(p*q for p,q in zip(u,y))%Q
        rho=tuple((v-c*w)%Q for v,w in zip(y,W))
        assert sum(p*q for p,q in zip(rho,u))%Q==0
        key=rho
        if key in seen and seen[key][:2]!=(i,a): return (seen[key],(i,a,y,c))
        seen[key]=(i,a,y,c); return None
    if mode=='random':
        import bisect, itertools
        cum=list(itertools.accumulate(W))
        for _ in range(budget):
            x=R.randrange(S); i=bisect.bisect_right(cum,x); a=x-(cum[i-1] if i else 0)
            r=proc(i,a)
            if r: return r
    # sequential row-major (shuffled row order)
    seen.clear(); order=list(range(m)); R.shuffle(order); cnt=0
    for i in order:
        for a in range(W[i]):
            r=proc(i,a); cnt+=1
            if r: return r
            if cnt>budget*5: return None
    return 'injective'
def descend(W,coll,R):
    m=len(W); N=m+1; Q=N*m//2
    (j0,b0,z,f),(i0,a0,y,c)=coll
    lam=F(a0,W[i0]); mu=F(b0,W[j0])
    s=[]
    for k in range(m):
        t=y[k]-z[k]-(c-f)*W[k]; assert t%Q==0; s.append(t//Q)
    alpha=(lam-mu-(c-f))/Q
    e=[alpha*W[k]-s[k] for k in range(m)]
    assert all(abs(x)<=F(1,Q) for x in e), 'e bound'
    ratios=sorted(set(F(s[k],W[k]) for k in range(m)))
    assert len(ratios)>=2, 's proportional to W'
    q=R.randrange(len(ratios)-1)
    r1,r2=ratios[q],ratios[q+1]
    ii=R.choice([k for k in range(m) if F(s[k],W[k])==r1]); jj=R.choice([k for k in range(m) if F(s[k],W[k])==r2])
    if R.random()<0.5: ii,jj=jj,ii   # either can be deleted
    P=W[ii]+W[jj]; Rr=s[ii]+s[jj]; C=[Rr*W[k]-P*s[k] for k in range(m)]
    assert all(x!=0 for x in C) and C[ii]==-C[jj]
    child=[abs(C[k]) for k in range(m) if k!=jj]
    return dict(alpha=alpha,s=s,P=P,R=Rr,C=C,child=child,ii=ii,jj=jj,Q=Q)
def safe_frac(V,t,n):
    # closed threshold ||v t|| >= 1/n
    for v in V:
        x=(v*t)%1
        if n*min(x,1-x)<1: return False
    return True
def child_solutions(child,R,maxsum=1500,want=10):
    n=len(child)+1  # runners in child
    if n==2:  # one row
        c=child[0]; return [F(1,2*c),F(1,n*c),F(1,c)-F(1,n*c), F(R.randint(1,10**6),10**6*2*c)+F(1,n*c)]
    sols=set(); comps=[]
    cand=[]
    if sum(child)<=maxsum:
        for c in child:
            for j in range(c): cand.append(F(j*n+1,n*c)); cand.append(F((j+1)*n-1,n*c))
    else:
        for _ in range(3000):
            c=R.choice(child); j=R.randrange(c); cand.append(F(j*n+1,n*c) if R.random()<0.5 else F((j+1)*n-1,n*c))
    for t in cand:
        t=t%1
        if t!=0 and safe_frac(child,t,n): sols.add(t)
        if len(sols)>=want*4 and sum(child)>maxsum: break
    sols=list(sols)
    # interior points: for each found point, try random nearby points
    extra=[]
    for t in sols[:want]:
        for _ in range(2):
            d=F(R.randint(1,1000),R.randint(1000,10**7)*max(child))
            for tt in (t+d,t-d):
                tt=tt%1
                if tt!=0 and safe_frac(child,tt,n): extra.append(tt)
    # small-denominator sweep
    for d in range(2,25):
        for a in range(1,d):
            if gcd(a,d)==1:
                t=F(a,d)
                if safe_frac(child,t,n): extra.append(t)
    allp=list(set(sols+extra))
    if len(allp)>want*3: allp=R.sample(allp,want*3)
    return allp
def lift(W,dsc,tau):
    P,Rr,alpha=dsc['P'],dsc['R'],dsc['alpha']
    b=floor(P*tau+F(1,2))
    return (Rr*tau+alpha*(b-P*tau))%1
def check_parent(W,t):
    N=len(W)+1
    if t==0: return False,False
    mn=min(min((w*t)%1,1-(w*t)%1) for w in W)
    return mn>=F(1,N), mn==F(1,N)
def gen(N,R,kind):
    m=N-1; Q=N*m//2; H=Q**(m-1)
    while True:
        if kind=='uniform':
            hi=R.choice([H//m+2, H, 2*H, 10*H])
            W=[R.randint(1,hi) for _ in range(m)]
        elif kind=='maxleH':
            W=[R.randint(1,H) for _ in range(m)]
        elif kind=='repeat':
            x=R.randint(H//m+1,H); W=[x]*(m-1)+[R.randint(1,H)]
            R.shuffle(W)
        elif kind=='mostlyequal':
            x=R.randint(H//(m-1)+1,H); W=[1]+[x+R.randint(0,2) for _ in range(m-1)]
        elif kind=='boundary':
            W=list(range(1,m))+[0]; W[-1]=H+1+R.randint(0,3)-sum(W[:-1])
        elif kind=='small':
            W=[R.randint(1,max(3,3*H//m)) for _ in range(m)]
        if min(W)<1 or sum(W)<=H: continue
        g=reduce(gcd,W); W=[w//g for w in W]
        if sum(W)<=H: continue
        R.shuffle(W); return W
def main(N,ntab,seed,deadline=1e9):
    R=random.Random(seed); m=N-1; Q=N*m//2; H=Q**(m-1)
    st=dict(N=N,H=H,tables=0,collision_fail=0,lifts=0,lift_fail=0,equality=0,maxleH=0,child_equality_inputs=0,fails=[],kinds={})
    kinds=['uniform','maxleH','repeat','mostlyequal','boundary','small']
    t0=time.time()
    while st['tables']<ntab and time.time()-t0<deadline:
        kind=R.choice(kinds); W=gen(N,R,kind)
        coll=find_collision(W,R)
        if coll is None or coll=='injective':
            st['collision_fail']+=1; st['fails'].append(('nocoll',W,str(coll))); st['tables']+=1; continue
        dsc=descend(W,coll,R)
        st['tables']+=1; st['kinds'][kind]=st['kinds'].get(kind,0)+1
        if max(W)<=H: st['maxleH']+=1
        sols=child_solutions(dsc['child'],R)
        for tau in sols:
            n=len(dsc['child'])+1
            if any(min((c*tau)%1,1-(c*tau)%1)==F(1,n) for c in dsc['child']): st['child_equality_inputs']+=1
            t=lift(W,dsc,tau); ok,eq=check_parent(W,t)
            st['lifts']+=1; st['equality']+=eq
            if not ok:
                st['lift_fail']+=1; st['fails'].append(('lift',W,dsc['child'],str(tau),str(t)))
    st['secs']=round(time.time()-t0,1); st['fails']=st['fails'][:10]
    return st
if __name__=='__main__':
    N=int(sys.argv[1]); n=int(sys.argv[2]); seed=int(sys.argv[3]); dl=float(sys.argv[4]) if len(sys.argv)>4 else 1e9
    print(json.dumps(main(N,n,seed,dl),default=str))
