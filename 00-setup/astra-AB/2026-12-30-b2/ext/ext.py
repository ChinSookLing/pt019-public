import math,random,sys
sys.path.insert(0,'.')
from fractions import Fraction as F
from chk import h_exact
random.seed(7); bad3=badcnt=bad2=0; n=0
for _ in range(400):
    N=random.randint(3,6); V=random.sample(range(1,25),N-1); L=math.lcm(*V); D=N*L
    if D>2_000_000: continue
    n+=1
    safe=[a for a in range(1,D) if all(N*min(a*v%D,D-a*v%D)>=D for v in V)]
    # lemma3 count
    for v in V:
        B=sum(1 for a in range(D) if N*min(a*v%D,D-a*v%D)<D)
        if B!=2*L-v: badcnt+=1
    if sum(V)>(N-2)*L and not safe: bad3+=1
    h,t=h_exact(V)
    if (h>=F(1,N)) != bool(safe): bad2+=1
print('tables',n,'count formula bad',badcnt,'lemma3 bad',bad3,'lemma2 (D=NL grid suffices) bad',bad2)
