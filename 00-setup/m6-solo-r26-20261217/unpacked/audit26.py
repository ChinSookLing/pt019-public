from math import floor
from gate26 import *
from random import Random
from itertools import product
from collections import Counter
rng=Random(26)
for d in (1,2,3,4):
    for rep in range(15):
        A=[];b=[]
        for j in range(d):box(A,b,[int(i==j) for i in range(d)],-2,2)
        for _ in range(2):
            A.append(tuple(rng.randrange(-4,5) for _ in range(d)))
            b.append(rng.randrange(-5,6))
        if rep%2==0:A.append(A[0]);b.append(b[0])
        expect=sum(all(sum(i*j for i,j in zip(row,x))<=y for row,y in zip(A,b)) for x in product(range(-2,3),repeat=d))
        got=count(A,b)
        assert got==expect,(A,b,got,expect)
    print('box',d,15)
for d in [1,2]:
    for _ in range(50):
        m=rng.randrange(1,31)
        tests=[(rng.randrange(-30,31),rng.randrange(-100,101),p,rng.randrange(1,p)) for p in [rng.randrange(2,35) for j in range(d)]]
        got=rectangular(m,tests)
        assert got==sum(all((a*i+b)%p<s for a,b,p,s in tests) for i in range(m))
    print('train',d,50)
for _ in range(35):
    m=rng.randrange(2,14);a=rng.randrange(2,15);c=a+rng.randrange(-1,3);b=rng.randrange(-13,14);d=b+max(0,(a-c)*(m-1))+rng.randrange(0,6)
    tests=[(p,rng.randrange(-50,51),rng.randrange(1,p)) for p in (rng.randrange(2,20),rng.randrange(2,20))]
    exp=sum(all((q+B)%P<s for P,B,s in tests) for i in range(m) for q in range(a*i+b,c*i+d+1))
    got=piece((m,a,b,c,d),tests)
    assert got==exp,(got,exp,m,a,b,c,d,tests)
print('affine pieces 35')
def hits(V,L,E,D):
    return [q for q in range(-((-L*D)//1),floor(E*D)+1) if all((len(V)+1)*min(q*w%D,-q*w%D)>=D for w in V)]
for V,W in [((1,3,7),(1,)),((1,3,7,9),(3,7)),((1,2,3,4),(1,)),((1,4,6,7),(1,)),((1,3,4,5,7),(1,3))]:
    for full in [False,True]:
        t,h=slab(V,W,0,F(1,2),full)
        D=h['D'];z=hits(V,F(0),h['end'],D)
        assert h['total']<=len(z)
        if t:assert t*D in z
        if h['exact']:assert h['total']==len(z) and t==(F(z[0],D) if z else None)
        print('slab',V,W,full,t,h['raw'],h['total'],len(z))
for V in [(1,),(-2,-2),(2,3),(1,3,7),(1,2,3,4),(1,3,7,9),(1,2,3,4,5)]:
    D=(len(V)+1)*lcm(*V)
    z=hits(V,F(0),F(1,2),D)
    t,h=decide(V)
    assert h==len(z) and t==F(z[0],D)
    print('decide',V,t,h)
