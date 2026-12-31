"""One-dimensional sufficient test for (G), using exact rational arithmetic."""
from star import *
def intervals(V,c,d,W):
    # 1 <= scale <= N/2. Subtract open intervals only.
    m=len(V); N=m+1; D=abs(d)
    lo=F(1); hi=F(N,2)
    for v,w in zip(V,W):
        lo=max(lo,F(2*v,2*w+D),F(m*v-(m-1)*D,m*w))
        hi=min(hi,F(m*v+(m-1)*D,m*w))
        if 2*w>D:hi=min(hi,F(2*v,2*w-D))
    if lo>hi:return []
    keep=[(lo,hi)]
    for v,w in zip(V,W):
        left=min(F(m*v-D,m*w),F(N*v,N*w+D))
        right=max(F(m*v+D,m*w),F(N*v,N*w-D)) if N*w>D else F(N)
        keep=[(a,b) for x,y in keep for a,b in [(x,min(y,left)),(max(x,right),y)] if a<=b]
        if not keep:break
    return keep
def check_S(V,W,d,s):
    m=len(V);D=abs(d)
    return 1<=s<=F(m+1,2) and all(max(F(1,m),s/(m+1))<=abs(v-s*w)/D<=min(F(m-1,m),s/2)
                                for v,w in zip(V,W))
def lift(V,A,c,d,W,s):
    # d*k - c*l = 1-c. A particular solution suffices.
    assert W==tuple(c*v+d*a for v,a in zip(V,A))
    assert rad(V,A)<F(1,2) and check_S(V,W,d,s)
    m=len(V); N=m+1
    x=(1-c*s)/d
    t=(1/s-c)/d
    l=((c-1)*pow(c,-1,abs(d)))%abs(d)
    k=(1-c+c*l)//d
    assert d*k-c*l==1-c
    u=(1-s-l)/d
    assert c*u==x-k
    b=-l
    h=floor(u); u-=h; b-=d*h
    tau=t-k-c*h
    n=tuple(floor(w*u) for w in W)
    for v,a,w,o in zip(V,A,W,n):
        y=(v-s*w)/d
        z=int(y<0)
        assert w*u-o==z+y and F(1,m)<=z+y<=1-F(1,m)
        assert v*tau+a*b-o==z+y/s and F(1,N)<=z+y/s<=1-F(1,N)
        assert v*t-a==y/s
    assert safe(V,t)
    return t%1,u,b,n,tau
def find(V):
    m=len(V);fixed=F(m+1,m); other=None; cnt=0
    for _,A in dirs(V):
        for c,d,W in merges(V,A):
            if not any(W[j]==W[i] and abs(V[j]-V[i])==abs(d) for i,j in combinations(range(m),2)):
                continue
            cnt+=1
            cells=intervals(V,c,d,W)
            assert check_S(V,W,d,fixed)==any(a<=fixed<=b for a,b in cells)
            if not cells: continue
            # An equal pair of difference exactly |d| implies g(A) may
            # still exceed one. Do not restrict to primitive A for this test.
            if check_S(V,W,d,fixed):
                return ('fixed',A,c,d,W,fixed,cells,0)
            if other is None:other=('variable',A,c,d,W,cells[0][0],cells,0)
    if other:return (*other[:-1],cnt)
def cases():
    C=Counter()
    for m in range(3,20):
        for V in candidates(19,m):
            if gcd(*V)!=1 or all(v%2 for v in V):continue
            ans=find(V)
            if not ans: print('unknown',V);C['unknown']+=1;continue
            typ,A,c,d,W,s,cells,cnt=ans
            t,u,b,n,tau=lift(V,A,c,d,W,s)
            C[typ]+=1
            if typ=='variable' or V in [Y,(3,4,7,10)]:
                print(' ',typ,V,'A',A,'c d',c,d,'W',W,'scale',s,'t',t,'u',u,'b',b,'n',n,'tau',tau,'cells',[(str(i),str(j)) for i,j in cells],'if variable, rays tested',cnt)
    print('scale counts',sorted(C.items()))
    assert C=={'fixed':151,'variable':12}
if __name__=='__main__':cases()
