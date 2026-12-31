"""One prescribed input. Independent interval enumeration, no floating point."""
from fractions import Fraction as F
from math import gcd

def ceilfrac(a,b):
    return -(-a//b)

def slices(V,n):
    # Independent of Farey enumeration. Intersect the single-row
    # closed intervals in a balanced tree, comparing by cross products.
    rows=sorted(set(V))
    def rec(i,j):
        if i+1==j:
            v=rows[i]
            z=n*v
            return [(n*k+1,z,n*k+n-1,z) for k in range(v)]
        h=(i+j)//2
        left,right=rec(i,h),rec(h,j)
        k=l=0
        out=[]
        while k<len(left) and l<len(right):
            a,b,c,d=left[k]
            e,f,g,h=right[l]
            if a*h<=b*g and c*f>=d*e:
                A,B = (a,b) if a*f>=b*e else (e,f)
                C,D = (c,d) if c*h<=g*d else (g,h)
                out.append((A,B,C,D))
            if c*h<=g*d:
                k+=1
            if c*h>=g*d:
                l+=1
        return out
    return rec(0,len(rows))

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
    ss=slices(W,m)
    # u<1 implies n_1=n_2=0. These two mother inequalities leave only b=-1,0.
    ans=[]
    for num,den,num2,den2 in ss:
        for b in [-1,0]:
            lo_num,lo_den,hi_num,hi_den=0,1,1,1
            P=[]
            for v,w in zip(V,W):
                k=(num*w)//den-b*(v-w)
                P.append(k)
                l,r,div=n*k+1,n*k+n-1,n*v
                if l*lo_den>lo_num*div:
                    lo_num,lo_den=l,div
                if r*hi_den<hi_num*div:
                    hi_num,hi_den=r,div
                if lo_num*hi_den>hi_num*lo_den:
                    break
            else:
                # Peak by exact bisection-free envelope. Test a proposed
                # active pair, then verify ALL rows at that peak.
                x,y=F(num,den),F(num2,den2)
                i,j=(0,-2) if b==0 else (-2,0)
                S=V[i]+V[j]
                H=V[i]*(P[j]+1)-V[j]*P[i]
                peak=F(P[i]+P[j]+1,S)
                active=[]
                for v,k in zip(V[:-1],P[:-1]):
                    r=v*peak-k
                    assert H<=S*r<=S-H
                    if S*r==H or S*r==S-H:
                        active.append(v)
                assert active==[1,V[-2]]
                assert abs(-x-b)<1
                ans.append((H,n*H-S))
                print('P3:',b,x,y,'=>',F(lo_num,lo_den),F(hi_num,hi_den),'peak',peak,'H,S,r',H,S,n*H-S)
    print('P3 child intervals',len(ss),'successes',len(ans),'distinct (H,r)',sorted(set(ans)))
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
