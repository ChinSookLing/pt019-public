from reduce_n import *
from itertools import combinations
from collections import Counter
from random import Random
def test():
    count=Counter()
    for n in range(2,5):
        for u in combinations(range(1,12),n):
            if normal(u)[0]>1:continue
            H=n*(n+1)//2
            # Independent finite oracle for existence of a nonparallel approximation:
            # shift alpha to a boundary of a feasible interval.
            def near(t):
                m=[floor(v*t+F(1,2)) for v in u]
                slopes={F(x,v) for x,v in zip(m,u)}
                return len(slopes)>1 and all(H*abs(v*t-x)<=1 for v,x in zip(u,m))
            ok=any(near(F(H*j+1,H*v)) for v in u for j in range(v))
            h=collision(u)
            assert bool(h)==ok,(u,h,ok)
            count['nonparallel' if h else 'none']+=1
    print('small',dict(count))
    rng=Random(620)
    for N in range(3,9):
        H=N*(N-1)//2;bound=H**(N-2)
        for j in range(6):
            V=tuple(sorted({1,*rng.sample(range(bound,2*bound+5),N-2)}))
            assert len(V)==N-1
            trace=[]
            t,cert=forge(V,trace)
            assert trace[0][0]=='drop' and t and not cert
            a,b=t.numerator,t.denominator
            assert all(b<=N*(a*v%b)<=(N-1)*b for v in V)
        print('large',N,6)
    for V in [(1,2),(1,2,3),(1,2,3,4,5),(1,2,3,4,5,6,7),(-10,15,-25,25),(1,3,8,1011),(1,3,10**100+9),(46657,46662,699876,700056,701136,707616)]:
        trace=[];t,no=forge(V,trace)
        assert t and not no
        print(V,t,trace)
if __name__=='__main__':test()
