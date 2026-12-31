from cycle import ok,choose,Counter,gcd,F
from holes import solve
from lifts import split
def small(V):
    N=len(V)+1
    assert sum(v%2 for v in V)==2 and N>=6
    X,Y=split(V,2)
    for d in range(2,N+1):
        if any(x%d==0 for x in X):continue
        if d%2:
            # R6: s=1/d,2/d. Three candidates suffice.
            T=[F(1,2*d),F(1+d,2*d),F(2+d,2*d)]
            t=next(t for t in T if ok(V,t))
            return 'odd d',t
        if 2*d<=N:
            t=F(1,2*d);assert ok(V,t)
            return 'small even d',t
        U=[a for a in range(1,d) if gcd(a,2*d)==1]
        skip={min(pow(y,-1,2*d),(-pow(y,-1,2*d))%(2*d)) for y in Y if gcd(y,2*d)==1}
        for a in U:
            if a not in skip:
                t=F(a,2*d);assert ok(V,t)
                return 'even d',t
        assert d in (4,6) and N<12
    return None
def first(V):
    V=tuple(map(abs,V));N=len(V)+1
    if N<6 or sum(x%2 for x in V)!=2 or 0 in V:raise ValueError
    ans=small(V)
    if ans:return ans
    typ,t=choose(V)
    if t:return typ,t
    ans=solve(V)
    if ans:return 'holes',ans[1]
    return 'OPEN',None
if __name__=='__main__':
    c=Counter()
    for line in open('narrow.txt'):
        if not line[0].isdigit():continue
        V=tuple(map(int,line.split()));N=len(V)+1
        if N<6 or sum(x%2 for x in V)!=2:continue
        mode,t=first(V);c[mode]+=1
        assert t and ok(V,t)
        print(N,V,mode,t,'min',min(min(x*t.numerator%t.denominator,-x*t.numerator%t.denominator) for x in V))
    print(c,sum(c.values()))
    V=(1,2,3,4,14,16,18,20,22,24,46)
    assert first(V)==('OPEN',None)
    t=F(2,17);assert ok(V,t)
    print('local miss',V,t,[min(v*2%17,-v*2%17) for v in V])
