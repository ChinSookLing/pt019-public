"""Necessary return indices for counterexamples minimal in (N, sum of speeds).
All operations exact. Run in the project bundle via replay.sh."""
from fractions import Fraction as F
from math import floor,ceil
def normmod(x,q):return min(x%q,(-x)%q)
def crit(V,v,outer=True,detail=False):
    C=tuple(w for w in V if w!=v);N=len(V)+1
    K0=[];K1=[];K2=[];K3=[]
    # k=0 gives no witness for a smaller replacement, so omit it.
    for k in range(1,v//2+1):
        if not all(N*normmod(w*k,v)>v-w for w in C):continue
        K0.append(k)
        L=[];R=[]
        for w in C:
            for e,side in [(1,L),(-1,R)]:
                # |N(wk-vj) - ev|<w is open
                for j in range((N*w*k-e*v-w)//(N*v)+1,(N*w*k-e*v+w-1)//(N*v)+1):
                    assert abs(N*(w*k-v*j)-e*v)<w
                    side.append((w,j))
        if not L or not R:continue
        K1.append(k)
        def blocked(i,a,e):
            if not outer or i>=v or 2*v>(N-2)*i:return True
            X=N*a-e
            blockers=[w for w in C if w!=i and normmod(w*X,N*i)<i]
            assert normmod(v*X,N*i)>=i
            if detail:print(' outer',k,i,e,F(X,N*i),blockers)
            return bool(blockers)
        pairs=[(i,a,j,c) for i,a in L for j,c in R if (N*a+1)*j<=(N*c-1)*i]
        if pairs:K2.append(k)
        if any(blocked(i,a,1) and blocked(j,c,-1) for i,a,j,c in pairs):K3.append(k)
    return K0,K1,K2,K3
def choices(N,v,K):
    return [b for b in range(1,v//2+1) if all(N*normmod(b*k,v)<=v-b for k in K)]
def descent(V,outer=True):
    for v in reversed(V):
        if v==1:continue
        H=crit(V,v,outer)
        R=choices(len(V)+1,v,H[-1])
        if R:return v,R[0],H
    return None

def height_check(V,words,band):
    # Check the height and return-index bounds separately, with exact fractions.
    N=len(V)+1;m=N-1
    count=[0,0,0]
    for v in V:
        C=tuple(w for w in V if w!=v)
        for n,l,r in words(C,N):
            if band(C,n,m)[0]<=band(C,n,m)[1]:continue
            count[0]+=1
            assert N*m*(r-l)<1
            h,H,S,a=min((F(i*(q+1)-j*p,i+j),i*(q+1)-j*p,i+j,p+q+1)
                    for i,p in zip(C,n) for j,q in zip(C,n))
            assert m*H<S<=N*H and l<=F(a,S)<=r
            assert all(normmod(a*w,S)>=H for w in C)
            turns_gap=floor(v*r-F(1,N))-ceil(v*l-1+F(1,N))
            if v<=m*(N+2):
                assert turns_gap<=1
            if v*(r-l)<F(2,N) or (N>=5 and max(C)<v<=3*N-2):
                assert turns_gap<=0
            if ceil(v*l-1+F(1,N))<=floor(v*r-F(1,N)):continue
            count[1]+=1
            k=round(v*l)
            assert N*abs(v*a-k*S)<S and abs(v*a-k*S)<H
            assert all(normmod(k*S,q)<H for q in range(2,v+1) if v%q==0)
            if H==1:
                count[2]+=1
                assert S==N and v%N==0 and k*N==v*a
    return tuple(count)

def check_packing(N,v,K):
    # For each projected set satisfying the strict code condition, verify the size bound.
    for q in range(2,v+1):
        if v%q:continue
        R=sorted({normmod(k,q) for k in K}-{0})
        if not choices(N,q,R):
            assert R and q<(len(R)+1)*N**len(R)
