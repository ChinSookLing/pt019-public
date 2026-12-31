from construct28 import *
from itertools import combinations_with_replacement as comb
from random import Random
rng=Random(28)
def ok(C):
    return all(any(det(a,b) for a,b in combinations(C[:i]+C[i+1:],2)) for i in range(len(C)))
def run(cases):
    count=Counter()
    for C in cases:
        if ok(C):count[solve(C)[0]]+=1
    print(sum(count.values()),sorted(count.items()))
D=[(a,b) for a in range(4) for b in range(-3,4) if a>0 or b>0]
run(comb(D,3))
run(comb(D,4))
run([[(1,1),(1,-1),(1,0),(0,1)]])
run([[(rng.randrange(-10**20,10**20),rng.randrange(-10**20,10**20)) for _ in range(rng.randint(3,12))] for _ in range(1500)])
for a in range(1,31):
    for b in range(a,51):
        for c in range(b,81):
            t,_=triple((a,b,c))
            assert all(Q<=(z//gcd(a,b,c))*t%1<=1-Q for z in (a,b,c))
print('triple PASS')
U=[1,2,3,72,2520,27720,304920]
assert all(z>10*sum(U[:i]) for i,z in enumerate(U) if i>=3)
print(sum(U),28**6)
print('regression',solve([(0,1),(1,-3),(2,-3)]))
print('sharp',solve([(-2,-3),(1,0),(0,1)]+[(0,0)]*4))
assert 7*F(22,7)**2/242 < F(29,100) and F(71,100)**2>H
assert all(any(z%d==0 for z in U) for d in range(2,9))
