"""Saturated coordinates, full component parity test and independent CENTER check."""
from audit import *
from itertools import combinations,permutations

def coordinates(V):
    A=closest(V)
    E=tuple(3*a-v for a,v in zip(A,V))
    lam=3*div(V,A)
    assert 0 in E and lam>0
    anchor=next(i for i,e in enumerate(E) if e)
    r=(V[anchor]*E[anchor])%lam
    U=tuple((v-r*e)//lam for v,e in zip(V,E))
    assert tuple(lam*x+r*e for x,e in zip(U,E))==V
    assert gcd(lam,r)==1 and r%3==2
    assert gcd(*(x*f-y*e for (x,e),(y,f) in combinations(zip(U,E),2)))==1
    return A,E,U,lam,r

def normal(V):
    A,E,U,lam,r=coordinates(V)
    G=lam//3
    all_dirs=set()
    for i,j in combinations(range(len(V)),2):
        if E[i]==E[j]:continue
        g=gcd(U[i]-U[j],E[i]-E[j])
        l=abs(E[i]-E[j])//g
        k=(U[j]-U[i])*l//(E[i]-E[j])
        W=tuple(l*a+k*e for a,e in zip(U,E))
        if min(W)<=0:continue
        assert W[i]==W[j] and gcd(*W)==1 and l in (1,2)
        h=gcd(G,l)
        D=G//h
        s=l//h
        d=(lam*k-r*l)//h
        c=(s-d)//3
        assert gcd(c,d)==1 and 3*c+d==s and d!=0
        assert tuple(c*v+d*a for v,a in zip(V,A))==tuple(D*w for w in W)
        all_dirs.add((c,d,l,k,h,D,W))
    assert sorted((c,d,tuple(D*w for w in W)) for c,d,l,k,h,D,W in all_dirs)==merges(V,A)
    return sorted(all_dirs)

def proj(V,n):
    """Project the closed parent polygon to lambda*z-r*x."""
    A,E,U,lam,r=coordinates(V)
    N=len(V)+1;lower=[];upper=[]
    for i,j in permutations(range(len(V)),2):
        K=U[j]*E[i]-U[i]*E[j]
        H=V[i]*(1+n[j])-V[j]*n[i]
        num=V[i]+V[j]-N*H
        if K:(lower if K>0 else upper).append(F(num,N*K))
        else:assert num<=0
    return max(lower),min(upper)

def support(V,n):
    """All generators of the child polygon, rational arithmetic."""
    A,E,U,lam,r=coordinates(V)
    m=len(V)
    beta=F(1,m)
    points=set()
    for i,j in combinations(range(m),2):
        det=U[i]*E[j]-U[j]*E[i]
        if det==0: continue
        for v in (n[i]+beta,n[i]+1-beta):
            for w in (n[j]+beta,n[j]+1-beta):
                x=(v*E[j]-w*E[i])/det
                z=(U[i]*w-U[j]*v)/det
                if all(beta<=p*x+e*z-a<=1-beta for p,e,a in zip(U,E,n)):
                    points.add((x,z))
    assert points
    return points

def hits(lo,hi,h=1,tag=0):
    t=tag+h*ceil((lo-tag)/h)
    return t if t<=hi else None

def full_table(V):
    A,E,U,lam,r=coordinates(V)
    N=len(V)+1
    for c,d,l,k,h,D,W in normal(V):
        for a,b,n in words(W,N-1):
            L,R=proj(V,n)
            J=hits(L,R,h)
            code='0' if hits(L,R) is None else ('P' if J is None else '1')
            # J = G b - (G/D) d f for one of the D lifts.
            old=set()
            for f in range(D):
                nn=tuple(x+f*w for x,w in zip(n,W))
                L0,R0=entry(V,A,nn)
                assert (L0[0]*lam/3-h*d*f,R0[0]*lam/3-h*d*f)==(L,R)
                for t in range(ceil(L0[0]),floor(R0[0])+1):
                    old.add(D*t-d*f)
            assert sorted(old)==list(range(ceil(L/h),floor(R/h)+1))
            if J is not None:
                y=J//h
                f=(-y*pow(d,-1,D))%D
                t=(y+d*f)//D
                vtime=max((x+w*f+F(1,N)-p*t)/v for x,w,p,v in zip(n,W,A,V))
                assert all(1<=N*(v*vtime+p*t-x-w*f)<=N-1 for v,p,w,x in zip(V,A,W,n))
            yield (l,k,h,W,n,L,R,code)

def verify():
    counts=Counter(); anypass=Counter(); lam1=Counter()
    parity=None
    allcases=list(narrow())
    for V in allcases:
        records=list(full_table(V))
        counts.update(w[-1] for w in records)
        codes=set(w[-1] for w in records)
        assert '1' in codes
        if parity is None and 'P' in codes:parity=V,next(w for w in records if w[-1]=='P')
        assert ('1' in codes)==bool(check_min(V))
        anypass[''.join(sorted(codes))]+=1
        lam1[div(V,closest(V))==1]+=1
    print('all records: 0=no integer, P=wrong parity only, 1=yes',counts,anypass)
    print('Lambda=1?',lam1,'one narrow wrong-parity component',parity)
    for V in [(1,3,4,7),(1,5,6,7),(1,11,12),Y,X]:
        print('V',V,'peak',peak(V)[0],'(A,E,U,lambda,r)',coordinates(V))
        for rec in full_table(V):
            l,k,h,W,n,L,R,code=rec
            print('child',l,k,h,n,'J',L,R,code)
        print('C',check_min(V))
    assert check_min((1,3,4,7))[-2:]==(-1,F(2,5))
    assert not check_min((1,5,6,7))
    assert all(w[-1]=='P' for w in full_table((1,5,6,7)))
if __name__=='__main__':verify()
