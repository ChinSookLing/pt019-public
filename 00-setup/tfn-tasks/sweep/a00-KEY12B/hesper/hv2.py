"""A03 Hesper independent implementation of KEY-12B §2-3 (own code; no author module imported).
Exact ints / Fractions. Collision search = pigeonhole as stated (h=0..Q^(m-1), first repeat of the
(m-1)-coordinate box code), vectorised with numpy in exact int64 chunks."""
import sys, random, json, math
from fractions import Fraction as Fr
import numpy as np

def F(x,d): r=x%d; return min(r,d-r)
def d3ok(n,W,a,d,strict=False):
    return all((n*F(a*w,d)>d) if strict else (n*F(a*w,d)>=d) for w in W)

def codes_range(others,Q,M,h0,h1):
    k=np.arange(h1-h0+1,dtype=np.int64)
    code=np.zeros(len(k),dtype=np.int64)
    for w in others:
        wm=w%M
        r0=(h0*wm)%M
        out=np.empty(len(k),dtype=np.int64)
        # exact: split k into blocks of 2^15 so k*wm < 2^55
        for st in range(0,len(k),1<<15):
            kk=k[st:st+(1<<15)]-st
            base=(r0+st*wm)%M
            out[st:st+(1<<15)]=(base+(kk*wm)%M)%M
        code=code*Q+(Q*out)//M
    return code

def first_collision(W,p,Q,M,limit):
    """first y in 0..limit whose box code equals that of an earlier x (pigeonhole as stated)."""
    others=[w for k,w in enumerate(W) if k!=p]
    L=4096
    while True:
        L=min(L,limit)
        code=codes_range(others,Q,M,0,L)
        u,first,inv=np.unique(code,return_index=True,return_inverse=True)
        dup=np.nonzero(first[inv]<np.arange(len(code)))[0]
        if len(dup):
            y=int(dup[0]); x=int(first[inv[y]]); return x,y
        if L==limit: return None
        L*=4


def lll(B,delta=0.75):
    """LLL with exact integer basis updates and float Gram-Schmidt (decisions only; results re-checked exactly)."""
    B=[list(r) for r in B]; n=len(B)
    def gs():
        Bs=[];mu=[[0.0]*n for _ in range(n)];nn=[]
        for i in range(n):
            v=[float(x) for x in B[i]]
            for j in range(i):
                mu[i][j]=sum(float(x)*y for x,y in zip(B[i],Bs[j]))/nn[j]; v=[p-mu[i][j]*q for p,q in zip(v,Bs[j])]
            Bs.append(v); nn.append(sum(x*x for x in v))
        return Bs,mu,nn
    Bs,mu,nn=gs(); k=1; it=0
    while k<n and it<10000:
        it+=1
        for j in range(k-1,-1,-1):
            q=round(mu[k][j])
            if q:
                B[k]=[x-q*y for x,y in zip(B[k],B[j])]
                for l in range(j+1): mu[k][l]-=q*(mu[j][l] if l<j else 1.0)
        if nn[k]>=(delta-mu[k][k-1]**2)*nn[k-1]: k+=1
        else:
            B[k],B[k-1]=B[k-1],B[k]; Bs,mu,nn=gs(); k=max(k-1,1)
    return B

def lll_direction(W,p,Q,M):
    """b with 0<|b|<M and Q*|centered(b*w_i mod M)|<M for all i (any such b satisfies every §2 use of the box pair)."""
    others=[k for k in range(len(W)) if k!=p]; m1=len(others)
    B=[[1]+[Q*W[k] for k in others]]+[[0]*(i+1)+[Q*M]+[0]*(m1-i-1) for i in range(m1)]
    R=lll(B)
    import itertools
    best=None
    for rng_ in (range(-1,2),range(-2,3)):
      if best is not None: break
      for co in itertools.product(rng_,repeat=len(R)):
        v=[sum(c*r[i] for c,r in zip(co,R)) for i in range(len(R[0]))]
        if v[0]!=0 and max(abs(x) for x in v)<M:
            if best is None or abs(v[0])<abs(best): best=v[0]
    return best

METHOD={'pigeon':0,'lll':0}
def descend(W,Q):
    m=len(W); M=max(W)
    assert M>Q**(m-1)
    assert Q**(m-1)<2**62
    p=max(k for k in range(m) if W[k]==M)          # last maximal row
    if Q**(m-1)<=5*10**6:
        x,y=first_collision(W,p,Q,M,Q**(m-1)); METHOD['pigeon']+=1
        U=[(y*w)%M-(x*w)%M for w in W]
        if max(U)<=0: x,y=y,x; U=[-u for u in U]
        b=y-x
    else:
        b=lll_direction(W,p,Q,M); METHOD['lll']+=1; x=y=None
        assert b is not None
        U=[((b*w+M//2)%M)-M//2 for w in W]
        if max(U)<=0: b=-b; U=[-u for u in U]
    assert U[p]==0 and any(U) and 0<abs(b)<M and all(Q*abs(u)<M for u in U)
    s=[(b*w-u)//M for w,u in zip(W,U)]
    assert all(b*w==u+M*si for w,u,si in zip(W,U,s))
    cand=[k for k in range(m) if U[k]>0]
    best=min(Fr(U[k],W[k]) for k in cand)
    j=max(k for k in cand if Fr(U[k],W[k])==best)     # last tie
    P=M+W[j]; R=U[j]
    V=[P*u-R*w for u,w in zip(U,W)]
    assert all(V) and V[p]==-M*R and V[j]==M*R and all(v%M==0 for v in V)
    C=[abs(v)//M for k,v in enumerate(V) if k!=j]
    assert len(C)==m-1 and all(c<M for c in C) and all(Q*c<3*M for c in C)
    return dict(M=M,p=p,x=x,y=y,b=b,U=U,s=s,j=j,P=P,R=R,V=V,C=C)

def lift(W,st,a,d,Q):
    M,b,P,R,U,V,s=(st[k] for k in 'M b P R U V s'.split())
    c=(2*a*P+d)//(2*d)                 # floor(aP/d+1/2), midpoint up
    E=c*d-a*P
    assert 2*abs(E)<=d
    D=M*d; T=c*b*d-a*R; A=T%D
    for w,u,v,si in zip(W,U,V,s):
        assert T*w==a*v+E*u+D*c*si
    return A,D,c,E,(2*E==d or 2*E==-d)

def check_return(W,st,a,d,Q,uniform):
    n=len(W)+1; m=n-1
    A,D,c,E,tie=lift(W,st,a,d,Q)
    assert 0<A<D
    mn=min(Fr(F(A*w,D),D) for w in W)
    assert mn>Fr(1,m)-Fr(1,2*Q)>=Fr(1,m+1)
    assert d3ok(n,W,A,D,strict=True)
    if uniform: assert mn-Fr(1,n)>Fr(1,2*n*(n-1))
    return mn,tie

def rand_table(rng,n,Q):
    m=n-1; H=Q**(m-1)
    hi=min(10**12,max(H*10**4,H+50))
    while True:
        if rng.random()<0.1: M=H+1+rng.randrange(50)
        else: M=int(math.exp(rng.uniform(math.log(H+1),math.log(hi))))
        if M<=H: continue
        W=[M]+[rng.randint(1,M) for _ in range(m-1)]
        if rng.random()<0.15: W[rng.randrange(1,m)]=W[rng.randrange(m)]   # duplicates allowed
        rng.shuffle(W)
        if math.gcd(*W)==1: return W

def solve_child(C,depth=0):
    """some safe time for child (len(C)+1 people) via own descent (small mode) / endpoint search; returns a/d or None"""
    n=len(C)+1
    g=math.gcd(*C); Cp=[c//g for c in C]
    Q=n*(n-1)//2
    if n==2: return (1,2*Cp[0]*g)
    if max(Cp)>Q**(n-2):
        st=descend(Cp,Q); sub=solve_child(st['C'],depth+1)
        if sub is None: return None
        A,D,*_=lift(Cp,st,sub[0],sub[1],Q); return (A,D*g)
    # endpoint search, ascending w then k, capped
    tries=0
    for w in sorted(set(Cp)):
        for k in range(w):
            if 2*(n*k+1)>n*w: break
            a,d=n*k+1,n*w; tries+=1
            if d3ok(n,Cp,a,d): return (a,d*g)
            if tries>200000: return None
    return None

if __name__=='__main__':
    seed=int(sys.argv[1]); count=int(sys.argv[2]); ns=[int(x) for x in sys.argv[3].split(',')]
    uni_every=int(sys.argv[4])
    rng=random.Random(seed)
    stats=dict(tables=0,tables_uniform=0,neg_b=0,qual_d30=0,qual_ties=0,qual_equality_child=0,
               tables_with_qual=0,full_returns=0,full_none=0,rand_identity=0,minmargin_ratio=None,byN={})
    for t in range(count):
        n=ns[t%len(ns)]
        modes=[('small',n*(n-1)//2)]+([('uniform',n*(n-1))] if rng.randrange(uni_every)==0 else [])
        for mode,Q in modes:
            W=rand_table(rng,n,Q)
            st=descend(W,Q)
            stats['tables']+=1; stats['tables_uniform']+=(mode=='uniform')
            bN=stats['byN'].setdefault(f"{n}{mode[0]}",[0,0,0]); bN[0]+=1
            if st['b']<0: stats['neg_b']+=1
            C=st['C']; got=0
            for d in range(2,31):
                for a in range(1,d):
                    if math.gcd(a,d)!=1: continue
                    if d3ok(n-1,C,a,d):
                        mn,tie=check_return(W,st,a,d,Q,mode=='uniform'); got+=1
                        stats['qual_ties']+=tie
                        if not d3ok(n-1,C,a,d,strict=True): stats['qual_equality_child']+=1
            stats['qual_d30']+=got; stats['tables_with_qual']+=(got>0); bN[1]+=got
            # algebraic identity + |E U|/D < 1/(2Q) for random (not nec. safe) a/d
            for _ in range(3):
                d=rng.randint(2,10**6); a=rng.randint(1,d-1)
                A,D,c,E,tie=lift(W,st,a,d,Q)
                assert all(Fr(abs(E*u),D)<Fr(1,2*Q) for u in st['U']); stats['rand_identity']+=1
            if mode=='small' and rng.randrange(5)==0:
                sub=solve_child(C)
                if sub is None: stats['full_none']+=1
                else:
                    a,d=sub; gg=math.gcd(a,d); a//=gg; d//=gg
                    assert d3ok(n-1,C,a,d)
                    check_return(W,st,a,d,Q,False); stats['full_returns']+=1; bN[2]+=1
    stats['method']=METHOD; print(json.dumps(stats))
