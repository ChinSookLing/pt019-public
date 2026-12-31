"""One prescribed input. Independent interval enumeration, no floating point."""
from fractions import Fraction as F
from math import gcd

def ceilfrac(a,b):
    return -(-a//b)

def slices(V,n):
    # At each stage: closed intervals, integral numerator pairs and shared
    # denominators for each endpoint. Clipping at equality keeps a point.
    # Start with a complete prefix of length L. Consecutive Farey
    # neighbours a/b < c/d of order L have b+d>L. Every 1..L row
    # is safe exactly on [(a+1/n)/b,(c-1/n)/d] if b+d<=n.
    E=set(V)
    L=0
    while L+1 in E:
        L+=1
    assert L>0
    a,b,c,d=0,1,1,L
    sl=[]
    while c<=L:
        if b+d<=n:
            sl.append((n*a+1,n*b,n*c-1,n*d))
        if c==d: break
        g=(L+b)//d
        a,b,c,d=c,d,g*c-a,g*d-b
    for v in sorted(x for x in E if x>L):
        new=[]
        nv=n*v
        for a,b,c,d in sl:
            lo=ceilfrac(nv*a-(n-1)*b,n*b)
            hi=(nv*c-d)//(n*d)
            for k in range(lo,hi+1):
                l=n*k+1
                r=n*k+n-1
                i,j=(a,b) if a*nv>=l*b else (l,nv)
                f,g=(c,d) if c*nv<=r*d else (r,nv)
                assert i*g<=j*f
                new.append((i,j,f,g))
        sl=new
    return sl

def folds(v,x):
    k,r=divmod(v*x.numerator,x.denominator)
    return k,min(r,x.denominator-r)

def old(C,m,n,B):
    # Find the active circle at beta, relax it to theta, and test the
    # entire interval with B. Store no array of circle words.
    sl=slices(C,m)
    escaped=0
    worst=F(0)
    pin=None
    for num,den,num2,den2 in sl:
        x,y=F(num,den),F(num2,den2)
        a,b,c,d=0,1,1,1
        for v in C:
            k=(v*num)//den
            l,r,div=n*k+1,n*k+n-1,n*v
            if l*b>a*div:
                a,b=l,div
            if r*d<c*div:
                c,d=r,div
        assert F(a,b)<=x<=y<=F(c,d)
        if ceilfrac(B*n*a-(n-1)*b,n*b)<=(B*n*c-d)//(n*d):
            escaped+=1
        else:
            # endpoints lie in the same open exclusion interval
            j=(2*B*a+b)//(2*b)
            cur=max(abs(B*F(a,b)-j),abs(B*F(c,d)-j))
            if cur>worst:
                worst=cur
                pin=(x,y,F(a,b),F(c,d),j)
    print('PB old=%d through=%d worst=%s < 1/%d'%(len(sl),escaped,worst,n))
    print('attained at',*(str(z) for z in pin))
    assert sl and not escaped and worst*n<1

def third(V,m,n):
    W=[v-(v+1)//3 for v in V]
    assert W[:2]==[1,1]
    # Mother first. Every possible positive merge has W=V-A.
    # u reduced to [0,1) forces n_1=n_2=0. Thus b=-1 or 0.
    ss=slices(V,n)
    ans=[]
    for num,den,num2,den2 in ss:
        b=-(2*num//den)
        assert b in (0,-1)
        lo_num,lo_den,hi_num,hi_den=0,1,1,1
        P=[]
        for v,w in zip(V,W):
            r=(num*v)//den
            k=r+b*(v-w)
            P.append(r)
            l,h,div=m*k+1,m*k+m-1,m*w
            if l*lo_den>lo_num*div:
                lo_num,lo_den=l,div
            if h*hi_den<hi_num*div:
                hi_num,hi_den=h,div
            if lo_num*hi_den>hi_num*lo_den:
                break
        else:
            x,y=F(lo_num,lo_den),F(hi_num,hi_den)
            # Peak on C computed by exact increasing threshold operation.
            # Candidate pairs are obtained as active left and right rows.
            L,R=F(num,den),F(num2,den2)
            z=F(1,n)
            for _ in range(len(V)**2):
                lower,i=max(((k+z)/v,v) for v,k in zip(V[:-1],P))
                upper,j=min(((k+1-z)/v,v) for v,k in zip(V[:-1],P))
                if lower==upper:
                    break
                # Directly examine all rows against each successive upper
                # bound until the optimum is found.
                z1=z+(upper-lower)*i*j/(i+j)
                if z1==z:
                    raise AssertionError
                z=z1
            else:
                raise AssertionError
            S=i+j
            H=z*S
            assert H.denominator==1
            H=int(H)
            peak=lower
            active=[]
            for v,k in zip(V[:-1],P):
                r=v*peak-k
                assert H<=S*r<=S-H
                if S*r==H or S*r==S-H:
                    active.append(v)
            assert active==[1,V[-2]]
            assert abs(-x-b)<1
            ans.append((H,n*H-S))
            print('P3:',b,x,y,'=>',L,R,'peak',peak,'H,S,r',H,S,n*H-S)
    print('P3 mother intervals',len(ss),'successes',len(ans),'distinct (H,r)',sorted(set(ans)))
    assert ans and set(ans)=={(3,2)}

def main():
    h,k=2310,3
    m=h+2
    n=m+1
    B=(k+1)*h
    Y=k*m
    V=[v for v in range(1,m) if v!=h]+[Y,B]
    assert len(V)==m and V==sorted(set(V)) and h%3==0
    print('N,m,h,Y,B',n,m,h,Y,B)
    q=min(a for a in range(2,h) if gcd(a,h)==1)
    print('first unit >=2:',q,'>',3*(k+1))
    assert q>3*(k+1)
    old(V[:-1],m,n,B)
    third(V,m,n)
    u,t=F(3,2*n+2),F(1,n)
    for v in V:
        k1,r1=folds(v,t)
        k2,r2=folds(v-(v+1)//3,u)
        assert k1==k2 and n*r1>=t.denominator and m*r2>=u.denominator
    print('all common turns verified:',len(V),'u,t',u,t)
if __name__=='__main__':
    main()
