from round2 import gate2,gate5
from itertools import combinations,combinations_with_replacement
from collections import Counter
import pair
def run(name,Vs):
    c=Counter()
    for V in Vs:
        a=gate5(V)
        if a and a[-1]!='choice':c['R1_sufficient']+=1;continue
        hit=gate2(V)
        if hit:
            p,q=hit[:2];N=len(V)+1
            assert 0<p<q and all(q<=N*(p*v%q)<=(N-1)*q for v in V)
            c[hit[-1]]+=1
        else:c['miss']+=1
    print(name,sum(c.values()),dict(sorted(c.items())))
if __name__=='__main__':
    run('old6434',(tuple(w if j%2 else -w for j,w in enumerate(T)) for n in range(1,8) for T in combinations_with_replacement(range(1,9),n)))
    run('distinct16',(T for n in range(1,8) for T in combinations(range(1,17),n)))
    run('fresh24',(T for n in (4,5) for T in combinations(range(1,25),n) if max(T)>16))
    run('holdout32',(T for T in combinations(range(1,33),4) if max(T)>24))
    print(pair.stats)
