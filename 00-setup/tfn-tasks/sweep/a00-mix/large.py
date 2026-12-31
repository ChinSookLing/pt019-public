"""All bounds use rational numbers. A rate is a count divided by N."""
from fractions import Fraction as F
from math import prod, isqrt
from functools import lru_cache

L=2**21
UNIT=10**15
PQ=[i for i in range(3,4001,2) if all(i%d for d in range(3,isqrt(i)+1,2))]
P=PQ[:6]
assert P == [3,5,7,11,13,17]
R=101
EXTRA=[p for p in PQ if P[-1]<p<=R]
def up(n,d): return (n+d-1)//d
def ppm(f): return up(f.numerator*10**6,f.denominator)

@lru_cache(None)
def mom(p0):
    # C_k(p>p0) - 1, rounded up and scaled by UNIT.
    ans=[]
    ks=([1,8,16,24,32,40,48,60,72,84,96,112,128,144,160,176,192]
        if p0==17 else [p0*i for i in (2,4,6,8,10)])
    for k in ks:
        y=UNIT
        for p in PQ:
            if p<=p0: continue
            d=(p-1)**k
            y=up(y*(p*d+p**k-d),p*d)
        den=4000**k
        num=k*4001**(k-1)
        assert den>num
        ans.append((k,up(y*den,den-num)-UNIT))
    return ans

@lru_cache(None)
def tail(z,p0):
    # min(1, (C_k - 1)/(z^k - 1)) rounded UP in units of UNIT.
    if z<=1:return F(1)
    a,b=z.numerator,z.denominator
    r=UNIT
    for k,cap in mom(p0):
        t=b**k
        r=min(r,up(cap*t,a**k-t))
    return F(r,UNIT)

# pattern (fraction among integers, 1/F_S, discrepancy, selected product)
patterns=[(F(1),F(1),1,1)]
for p in P:
    patterns=([(d/p,u*(1-F(1,p)),e,g*p) for d,u,e,g in patterns]
             +[(d*(1-F(1,p)),u,e*2,g) for d,u,e,g in patterns])

def cost(a,b,t,base,w,kind):
    # a<s/N<=b. One class modulo t, all terms divisible by base.
    # kind 0: U<=w.  1,2: s*U<=N*w.  2 adds a first-prime split.
    a,b=F(a),F(b)
    ans=F(0)
    for d,u,e,g in patterns:
        def count(x):
            return (x-a)*d/t+F(e,L) if x>a else F(0)
        full=b/(base*g)
        bound=count(b)
        y=w/u
        if not kind:
            if y<1: bound=min(bound,full*tail(1/y,17))
        elif y<b:
            left=max(a,y)
            for i in range(16):
                x=left+(b-left)*i/16
                bound=min(bound,count(x)+full*tail(x/y,17))
            if kind==2:
                for i in range(7):
                    x=max(a,y*(1+F(i,R)))
                    if x>=b:continue
                    first=count(x)+full*tail(x/y,R)
                    if first>=bound:continue
                    for p in EXTRA:
                        yp=y*p/(p-1)
                        best=(b-x)/(t*g*p)+F(1,L)
                        for j in range(6):
                            xx=min(b,max(x,yp*(1+F(j,p))))
                            q=F(0)
                            if xx>x:
                                q=min((xx-x)/(t*g*p)+F(1,L),
                                      (xx-x)*d/(t*p)+F(e,L))
                            if xx<b:q+=full*tail(xx/yp,p)/p
                            best=min(best,q)
                        first+=best
                        if first>=bound:break
                    bound=min(bound,first)
        ans+=bound
    return ppm(ans)

def main():
    assert 128*8192<=L and prod(PQ[:7])*2*2>256*8192
    assert F(1,12)+F(1,48)-F(1,96)-F(1,384)==F(35,384)
    D1=cost(F(5,6),1,2,2,F(2,5),2)
    D2=cost(1,2,2,2,F(4,5),2)
    print('N >=',L,'upper ppm D1,D2,D:',D1,D2,D1+D2)
    print('h/1000 bands (right closed), A if needed, B_low, B_high, C, D, slack ppm')
    lo=0
    for hi in [110,120,130,140,150,160,170,180,184,186,188,190,192,194,196,198,200]:
        h=F(hi,1000)
        w=5*(h+F(1,8192))
        A=cost(0,F(2,3),4,2,w,0) if not lo else 0
        B0=min(ppm(F(35,384)+F(4,L)),
               cost(0,F(1,3),4,4,w,0)+cost(F(1,3),F(1,2),8,4,w,0))
        B1=cost(F(1,2),F(2,3),8,4,2*h,1)
        C=cost(F(2,3),F(5,6),2,2,2*h,1)
        margin=(lo*1000 if lo else 125000)-(A+B0+B1+C+D1+D2)
        print(lo,hi,A if not lo else '-',B0,B1,C,D1+D2,margin,flush=True)
        assert margin>0
        lo=hi
    print('large arithmetic TEST OK')

if __name__=='__main__':main()
