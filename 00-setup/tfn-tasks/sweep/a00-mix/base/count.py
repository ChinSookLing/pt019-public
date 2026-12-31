"""PT-019 BREAK. Exact constant bounds and an arithmetic sieve.
No enumeration of velocity lists or tests of the conjecture for individual populations.
"""
from fractions import Fraction as F
from math import isqrt, prod
from itertools import combinations

LIMIT=65536
CUTS=(125,160,200,220,240,250)  # denominator 2000 for o/N
# (reciprocal coefficient in the upper bound on U, intervals for z/N)
GROUPS=(
 (F(6), ((0,F(1,8)),(F(1,4),F(2,7)),(F(1,3),F(1,2)))),
 (F(7), ((F(2,7),F(1,3)),)),
 (F(4), ((F(1,2),F(3,5)),(1,F(6,5)))),
 (F(10,3), ((F(3,5),1),(F(6,5),2))))
P=(3,5,7,11,13)
MOM={1:F(2,100),4:F(8,100),10:F(24,100),16:F(46,100),
     24:1,32:2,40:4,48:9}

def ceil(x):
    return -((-x.numerator)//x.denominator)

def moment_check():
    # Product rounded UP, each time, in units of 10^(-15).
    unit=10**15
    for k,cap in [(8,36)]+[(k,1+v) for k,v in MOM.items()]:
        r=unit
        for p in range(3 if k==8 else 17,2001,2):
            if any(p%j==0 for j in range(2,isqrt(p)+1)): continue
            den=p*(p-1)**k
            num=den+p**k-(p-1)**k
            r=(r*num+den-1)//den
        tail=F(k,2000)*F(2001,2000)**(k-1)
        assert tail<1
        bound=F(r,unit)/(1-tail)
        assert bound<cap
        print('moment',k,'starting at',3 if k==8 else 17,
              'upper (millionths)',ceil(bound*10**6),'cap',cap)
    assert 36*F(7,16)**8 < F(1,16)
    print('small ratio: 36*(7/16)^8 < 1/16')

def asymptotic():
    for cut,top in zip(CUTS,CUTS[1:]):
        subtotals=[]
        for w,ranges in GROUPS:
            L=sum(y-x for x,y in ranges)
            X=max(y for x,y in ranges)
            total=F(0)
            for r in range(len(P)+1):
                for chosen in combinations(P,r):
                    d=prod(chosen)
                    delta=prod((F(p-1,p) for p in P if p not in chosen),start=F(1))
                    box=L*delta/(2*d)+F(len(ranges)*2**(len(P)-r),LIMIT)
                    ratio=w*F(top,2000)*prod(F(p,p-1) for p in chosen)
                    if ratio<1:
                        mom=F(X)/(2*d)*min(cap*ratio**k/(1-ratio**k)
                                            for k,cap in MOM.items())
                        box=min(box,mom)
                    total+=box
            subtotals.append(ceil(total*10**6))
        assert sum(subtotals)<cut*500
        print('N >=',LIMIT,'cut',cut,top,'upper ppm by band',subtotals,
              'total',sum(subtotals),'<',cut*500)

def finite():
    # phi[2d]/d = U(2d). For L <= N <= R enlarge (l*N,r*N] to (l*L,r*R].
    phi=list(range(2*LIMIT+1))
    for p in range(2,len(phi)):
        if phi[p]==p:
            for j in range(p,len(phi),p):
                phi[j]-=phi[j]//p
    for cut,top in zip(CUTS,CUTS[1:]):
        pref=[]
        for w,ranges in GROUPS:
            a=[0]
            A=2000*w.denominator
            B=top*w.numerator
            for d in range(1,LIMIT+1):
                a.append(a[-1]+(phi[2*d]*A<=B*d))
            pref.append(a)
        L=2
        blocks=0
        worst=-LIMIT
        while L<LIMIT:
            R=min(LIMIT-1,L+L//100)
            bound=sum(a[int(r*R//2)]-a[int(l*L//2)]
                      for (_,ranges),a in zip(GROUPS,pref) for l,r in ranges)
            # o > cut*N/2000, so o >= 1 + floor(cut*L/2000).
            assert bound<=cut*L//2000,(L,R,cut,top,bound)
            worst=max(worst,bound-cut*L//2000)
            blocks+=1
            L=R+1
        print('2 <= N <',LIMIT,'cut',cut,top,'blocks',blocks,
              'max(upper-floor(lower))',worst)
if __name__=='__main__':
    moment_check()
    asymptotic()
    finite()
