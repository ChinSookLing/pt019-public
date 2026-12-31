#!/usr/bin/env python3
# A03 Hesper independent test of KEY-22 sections 1-3 (exact integers / Fractions).
# Usage: num22.py N count seed maxden
import sys, random, math, json
from fractions import Fraction as F
import numpy as np

def egcd_vec(W):
    # u with u.W = 1 (W primitive)
    u=[0]*len(W); g=W[0]; u[0]=1
    for k in range(1,len(W)):
        # g = u.W[:k]; find x,y with x g + y W[k] = gcd
        a,b=g,W[k]; x0,y0,x1,y1=1,0,0,1
        while b:
            q=a//b; a,b=b,a-q*b; x0,x1=x1,x0-q*x1; y0,y1=y1,y0-q*y1
        u=[x0*t for t in u]; u[k]=y0; g=a
    assert g==1 and sum(a*b for a,b in zip(u,W))==1
    return u

def ceil_div(p,q): return -((-p)//q)

def codes_all(W,N,u,cap):
    m=N-1; Q=N*m//2; H=Q**(m-1)
    uq=np.array([x%Q for x in u],dtype=np.int64); Wn=np.array(W,dtype=np.int64)
    out=[]; lab=[]; left=min(H+1,cap)
    for i in range(m):
        wi=W[i]; n=min(wi,left)
        if n<=0: break
        for st in range(0,n,500000):
            a=np.arange(st,min(n,st+500000),dtype=np.int64)
            num=a[:,None]*Wn[None,:]
            fl=num//wi
            ce=-((-num)//wi)
            y=np.where(np.arange(m)[None,:]<i, fl+1, ce)
            c=(y%Q*uq[None,:]).sum(axis=1)%Q
            rho=(y-c[:,None]*Wn[None,:])%Q
            code=np.zeros(len(a),dtype=np.int64)
            for k in range(m): code=code*Q+rho[:,k]
            out.append(code)
        lab.append((i,n)); left-=n
    return np.concatenate(out),lab

def construct(W,N):
    m=N-1; Q=N*m//2; H=Q**(m-1)
    u=egcd_vec(W)
    cap=1<<14
    while True:
        codes,lab=codes_all(W,N,u,cap)
        order=np.argsort(codes,kind='stable')
        sc=codes[order]
        dup=np.nonzero(sc[1:]==sc[:-1])[0]
        if len(dup): break
        if cap>=H+1: return 'exhausted'
        cap*=4
    # the second occurrence position in label order; earliest
    pos=order[dup+1]; p=int(pos.min()); 
    # first occurrence of same code
    q=int(order[np.searchsorted(sc,codes[p])])
    assert q<p and codes[q]==codes[p]
    def decode(t):
        for (i,n) in lab:
            if t<n: return i,t
            t-=n
    res=[]
    for t in (p,q):
        i,a=decode(t); wi=W[i]
        y=[(a*W[k])//wi+1 if k<i else ceil_div(a*W[k],wi) for k in range(m)]
        X=[y[k]*wi-a*W[k] for k in range(m)]
        assert all(0<=x<=wi for x in X) and X[i]==0 and all(X[k]>0 for k in range(i))
        c=sum(pp*qq for pp,qq in zip(u,y))%Q
        rho=tuple((y[k]-c*W[k])%Q for k in range(m))
        res.append((i,a,y,c,rho))
    (i,a,y,c,r1),(i2,a2,z,f,r2)=res
    assert r1==r2 and (i,a)!=(i2,a2)
    lam=F(a,W[i]); mu=F(a2,W[i2])
    s=[(y[k]-z[k]-(c-f)*W[k]) for k in range(m)]
    assert all(t%Q==0 for t in s); s=[t//Q for t in s]
    alpha=(lam-mu-(c-f))/Q
    e=[alpha*W[k]-s[k] for k in range(m)]
    assert all(abs(t)<=F(1,Q) for t in e)
    return dict(i=i,a=a,i2=i2,a2=a2,s=s,alpha=alpha,e=e,labels=p+1)

def child(W,s):
    m=len(W)
    ratios=sorted(set(F(s[k],W[k]) for k in range(m)))
    assert len(ratios)>=2, 'proportional s'
    r0,r1=ratios[0],ratios[1]
    i=next(k for k in range(m) if F(s[k],W[k])==r0)
    j=next(k for k in range(m) if F(s[k],W[k])==r1)
    P=W[i]+W[j]; R=s[i]+s[j]
    C=[R*W[k]-P*s[k] for k in range(m)]
    assert all(c!=0 for c in C) and C[i]==-C[j]
    Cc=[abs(C[k]) for k in range(m) if k!=j]
    return i,j,P,R,C,Cc

def child_times(Cc,m,maxden):
    out=[]
    Ca=np.array(Cc,dtype=np.int64)
    for d in range(2,maxden+1):
        a=np.arange(1,d,dtype=np.int64)
        a=a[np.gcd(a,d)==1]
        r=(a[:,None]*(Ca[None,:]%d))%d
        fo=np.minimum(r,d-r)
        ok=np.all(m*fo>=d,axis=1)
        for x in a[ok]: out.append((int(x),d))
    return out

LIM=40
import os
DEADLINE=float(os.environ.get('DEADLINE','1e9'))
def run(N,count,seed,maxden):
    rng=random.Random(seed)
    m=N-1; Q=N*m//2; H=Q**(m-1)
    st=dict(N=N,tables=0,lifts=0,eq_child=0,eq_parent=0,fail=0,nochild=0,maxlabels=0,dups=0)
    import time; t0=time.time()
    while st['tables']<count and time.time()-t0<DEADLINE:
        # random primitive table, max<=H, sum>H
        mode=rng.random()
        if mode<0.1:
            # duplicates
            base=[rng.randint(1,H) for _ in range(m-1)]
            W=base+[rng.choice(base)]
        elif mode<0.2:
            # near boundary sum = H+1..H+m
            W=[rng.randint(1,H) for _ in range(m)]
            sm=sum(W); 
            if sm<=H: continue
        else:
            W=[rng.randint(max(1,H//(2*m)),H) for _ in range(m)]
        if max(W)>H or sum(W)<=H: continue
        g=0
        for x in W: g=math.gcd(g,x)
        if g!=1: continue
        rng.shuffle(W)
        st['tables']+=1
        if len(set(W))<m: st['dups']+=1
        r=construct(W,N)
        assert isinstance(r,dict), (W,r)
        st['maxlabels']=max(st['maxlabels'],r['labels'])
        i,j,P,R,C,Cc=child(W,r['s'])
        ts=child_times(Cc,m,maxden)
        if not ts: st['nochild']+=1
        al=r['alpha']; e=r['e']
        st['child_valid']=st.get('child_valid',0)+len(ts)
        eqs=[x for x in ts if any(m*min((x[0]*abs(c))%x[1],x[1]-(x[0]*abs(c))%x[1])==x[1] for c in C)]
        es=set(eqs); rest=[x for x in ts if x not in es] if len(ts)<=LIM else rng.sample(ts,LIM)
        pick=eqs[:LIM]+rest[:LIM]
        for (a,d) in pick:
            tau=F(a,d)
            if any(m*min((a*abs(c))%d,d-(a*abs(c))%d)==d for c in C): st['eq_child']+=1
            # child validity must hold for deleted row too
            assert all(m*min((a*abs(c))%d,d-(a*abs(c))%d)>=d for c in C)
            b=math.floor(P*tau+F(1,2))
            t=R*tau+al*(b-P*tau); t=t-math.floor(t)
            n,q=t.numerator,t.denominator
            mins=[min((n*w)%q,q-(n*w)%q) for w in W]
            if not(n>0 and all(N*x>=q for x in mins)): st['fail']+=1; print('FAIL',W,a,d,file=sys.stderr)
            if any(N*x==q for x in mins): st['eq_parent']+=1
            st['lifts']+=1
    return st

if __name__=='__main__':
    N,count,seed,maxden=map(int,sys.argv[1:5])
    print(json.dumps(run(N,count,seed,maxden)))
