from fractions import Fraction as F
import itertools, random, math, sys
def dist(x): x=x-math.floor(x); return min(x,1-x)
def h_exact(V):
    best=F(0); bt=None
    cands=set()
    for i in range(len(V)):
        for j in range(i,len(V)):
            for s in {V[i]+V[j], abs(V[i]-V[j])}:
                if s==0: continue
                for m in range(1,s): cands.add(F(m,s))
    for t in cands:
        m=min(dist(v*t) for v in V)
        if m>best: best,bt=m,t
    return best,bt
def rho(Z,V):
    # min_alpha max |z_i - alpha v_i|
    al=set()
    n=len(V)
    for i in range(n):
        al.add(F(Z[i],V[i]))
        for j in range(i+1,n):
            if V[i]!=V[j]: al.add(F(Z[i]-Z[j],V[i]-V[j]))
            al.add(F(Z[i]+Z[j],V[i]+V[j]))
    return min(max(abs(Z[i]-a*V[i]) for i in range(n)) for a in al)
def rank(vecs):
    M=[list(map(F,v)) for v in vecs]; r=0; c=len(M[0]) if M else 0
    for col in range(c):
        p=None
        for i in range(r,len(M)):
            if M[i][col]!=0: p=i;break
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][col]!=0:
                f=M[i][col]/M[r][col]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return r
def minima(V):
    n=len(V); L=math.lcm(*V)
    bps=sorted(set(F(k,v) for v in V for k in range(0,v+1)))
    Zs=set()
    pts=bps+[(bps[i]+bps[i+1])/2 for i in range(len(bps)-1)]
    for a in pts:
        opts=[]
        for v in V:
            x=a*v; lo=math.ceil(x-1); hi=math.floor(x+1)
            opts.append(range(lo,hi+1))
        for Z in itertools.product(*opts): Zs.add(Z)
    lst=sorted(((rho(Z,V),Z) for Z in Zs),key=lambda p:p[0])
    chosen=[tuple(V)]; lam=[]
    for r,Z in lst:
        if len(lam)==n-1: break
        if rank(chosen+[Z])>len(chosen): chosen.append(Z); lam.append(r)
    return lam
def test(V):
    N=len(V)+1; h,t=h_exact(V); lam=minima(V); S=sum(V)
    ok=True
    for r in range(1,N-1):
        bound=F(1,N-r)-sum(lam[:r])/2
        if h<bound: ok=False
    prod=1
    for x in lam: prod*=x
    mink= prod<=F(1,S)
    return h,t,lam,ok,mink
if __name__=="__main__":
    V=(6,7,8,10,13,42); h,t,lam,ok,mink=test(V)
    print("S053",V,"h",h,"t",t,"lam",[str(x) for x in lam],"ineq ok",ok,"mink",mink)
    print("9!8!/2^8 =",math.factorial(9)*math.factorial(8)//2**8, " H9=",36**7)
    random.seed(1); bad=0; cnt=0
    for N in (4,5,6,7):
        for _ in range(60 if N<7 else 25):
            V=tuple(sorted(random.sample(range(1,30 if N<7 else 22),N-1)))
            if math.gcd(*V)!=1: continue
            h,t,lam,ok,mink=test(V); cnt+=1
            if not ok or not mink: bad+=1; print("FAIL",V,h,lam,ok,mink)
    print("random tables",cnt,"fail",bad)
