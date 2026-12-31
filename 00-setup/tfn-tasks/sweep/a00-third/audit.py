"""Exact, finite checks for PT-019. Python 3.10+ standard library."""
from g2 import F, gcd, peak, dirs, div, rad, entry, words, merges, candidates, Y, X, Counter
from math import floor, ceil

def closest(V):
    return tuple((v+1)//3 for v in V)

def comp_peak(W,n):
    m=len(W)
    pairs=tuple(zip(W,n))
    left=max((a+F(1,m))/v for v,a in pairs)
    right=min((a+1-F(1,m))/v for v,a in pairs)
    # Inc = min_i W_i*u-n_i, Dec = min_j n_j+1-W_j*u.
    # Their crossing attains the peak, including singleton components.
    height,i,j=min((F(v*(b+1)-w*a,v+w),i,j) for i,(v,a) in enumerate(pairs) for j,(w,b) in enumerate(pairs))
    u=F(n[i]+n[j]+1,W[i]+W[j])
    assert left<=u<=right and min(min(w*u-a,a+1-w*u) for w,a in pairs)==height
    return left,right,u,height

def block(V,A,primitive=False):
    for c,d,W in merges(V,A):
        if primitive and d<0: # orient d positive, as requested for Omega'
            aa=tuple(-a for a in A)
            dd=-d
        else: aa=A;dd=d
        for _,_,n in words(W,len(V)):
            L,R=entry(V,aa,n)
            yield c,dd,W,n,L[0],R[0]

def check_omega(V,full=False):
    q=len(V)+1
    theta=F(1,q)
    stats=Counter()
    ratios=set()
    best=None
    for r,A in dirs(V):
        if div(V,A)!=1: continue
        for c,d,W,n,L,R in block(V,A,True):
            lo,hi,u,f=comp_peak(W,n)
            assert floor(d*lo)==floor(d*hi) and not (d*lo).denominator==1
            k=floor(d*u)
            omega=k+int(R-d*u>=d*u-L)
            if L<=omega<=R and not full:return True
            if not full:continue
            stats['components']+=1
            ok=ceil(L)<=floor(R)
            stats['C']+=int(ok)
            stats['Omega']+=int(L<=omega<=R)
            stats['nearest']+=int(L<=round(d*u)<=R)
            # On every side of d*u=k+1/2, the objective is a min of
            # affine functions. Test endpoints and all line intersections.
            lines=[(w,-a) for a,w in zip(n,W)]+[(-w,a+1) for a,w in zip(n,W)]
            pts={lo,hi,F(2*k+1,2*d)}
            pts|={F(b-a,w-v) for w,a in lines for v,b in lines if v!=w}
            val=max(min(a+w*x for w,a in lines)-theta-r*abs(d*x-round(d*x)) for x in pts if lo<=x<=hi)
            if best is None or val>best:best=val
            if ok:ratios.add((str(R-L),str(d*(hi-lo)+2*(F(1,q-1)-theta)/r)))
    if full:return dict(stats),str(best),sorted(ratios)
    return False

def narrow():
    for m in range(3,11):
        for V in candidates(19,m):
            if gcd(*V)!=1 or all(v%2 for v in V):continue
            M,_=peak(V)
            assert F(1,m+1)<=M<F(1,m)
            yield V

def check_min(V):
    A=closest(V)
    for c,d,W,n,L,R in block(V,A):
        if ceil(L)<=floor(R):
            b=ceil(L)
            t=max((p+F(1,len(V)+1)-b*a)/v for v,p,a in zip(V,n,A))
            assert all(1<=(len(V)+1)*(v*t+b*a-p)<=len(V) for v,p,a in zip(V,n,A))
            return c,d,W,n,b,t%1
    return None

if __name__=='__main__':
    cases=list(narrow())
    assert len(set(cases))==len(cases)
    h=[0,0,0,0,12,12,12,14,13,13]
    print('N B<=19 smaller-window overlap')
    for N in range(4,12):
        z=[V for V in cases if len(V)==N-1]
        sub=sum(V[-1]<=h[N] for V in z) if N<=9 else 0
        print(N,len(z),sub,sub if N>=5 else 0)
    print('narrow',len(cases),'R',sum(bool(check_min(V)) for V in cases),'Omega-prime',sum(check_omega(V) for V in cases))
    print('round(V over 3) radii',sorted(Counter(str(rad(V,closest(V))) for V in cases).items()))
    print('X,Y all directions up to first successful radius')
    for V in [X,Y]:
        for r,A in dirs(V):
            if r > (F(1,3) if V==Y else F(2,5)):break
            print(V,r,A,div(V,A),any(ceil(L)<=R for *_,L,R in block(V,A)))
    for V in [(1,2,3),(1,3,4,5,9)]:
        print('Opus audit',V,check_omega(V,True))
        if len(V)==3:
            for r,A in dirs(V):
                for c,d,W,n,L,R in block(V,A,True):
                    _,_,u,f=comp_peak(W,n)
                    print('row',r,c,d,W,n,'u',u,'f',f,'L,R',L,R)
    assert len(cases)==152 and Y in cases
    assert all(check_min(V) and check_omega(V) for V in cases)
    assert len([r for r,A in dirs(Y) if r==F(1,3)])==1
    assert check_omega((1,2,3),True)[1]=='-1/36'
    assert check_omega((1,3,4,5,9),True)[1]=='0'
    for V in [(1,3,4,7), (1,2,3,4,5), (3,4,7,10), (2,5,7,12,17,19)]:
        print('guard',V, 'M',peak(V)[0],'R',check_min(V))
