"""Finite TEST controls only. Small brute force is not used by the gates."""
from gates15 import F,order,safe,veto_prefix,shifts
from math import gcd
from random import Random

def main():
    rng=Random(150019)
    counts=[0,0,0,0]
    for D in range(2,51):
        units=[a for a in range(1,D) if gcd(a,D)==1]
        for v in range(1,D+1):
            mn=min(min(a*v%D,(-a*v)%D) for a in units)
            for n in range(2,21):
                assert (n*mn>=D)==(2<=order(v,D)<=n)
                counts[0]+=1
    for n in range(2,10):
        for P in range(1,24):
            for v in range(-13,14):
                if not v:continue
                for t in (F(0),F(1,n),F(n-1,n),F(3,22)):
                    c=0; a,d=t.as_integer_ratio()
                    for i in range(P+1):
                        assert veto_prefix(v,n,t,P,i)==c
                        e=v*(P*a+i*d)%(P*d)
                        c+=int(n*e<P*d or n*e>(n-1)*P*d)
                        counts[1]+=1
    for j in range(2400):
        n=rng.randint(2,18)
        V=tuple(rng.randint(1,60)*rng.choice((-1,1)) for _ in range(n-1))
        P=rng.randint(1,68)
        t=F(rng.randint(-300,300),rng.randint(1,97))
        cert,c,z=shifts(V,t,P)
        good=[]
        veto=0
        for i in range(P):
            f=(t+F(i,P))%1
            a,d=f.as_integer_ratio()
            u=sum(not(d<=n*(a*v%d)<=(n-1)*d) for v in V)
            veto+=u
            if not u:good.append(f)
        assert c==veto and (cert is not None)==(veto<P)
        assert z<=(P-1).bit_length()
        if cert is not None:assert cert in good and c==veto
        counts[2]+=1
        counts[3]+=int(veto>=P and bool(good))
    V=(1,2,3)
    assert shifts(V,F(0),4)==(None,4,0) and safe(V,F(1,4))
    print('order equivalences',counts[0],'prefixes',counts[1])
    print('shift cases',counts[2],'condition failed but grid had an answer',counts[3])
    print('N4 (1,2,3) P=4 s=0 votes=4; 1/4 passes')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    main()
