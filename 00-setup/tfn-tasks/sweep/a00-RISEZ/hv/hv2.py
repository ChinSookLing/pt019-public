# §2 sharpened: prime branch, all residues but c present -> shift candidate k=S-c must win
import random
from hvlib import good, isprime
random.seed(7)
bad=0;tot=0
for n in [46,52,58,60,66,70,72,78,82,88,96,100,102,106,108,112,126,130,136,138,148,150,156]:
    S=n+1; B=15*n//7
    for c in range(1,n):
        for rep in range(3):
            V=[]
            for r in range(1,n):
                if r==c: continue
                V.append(random.choice([w for w in range(r,B+1,S)]))
            k=S-c; j=next(j for j in range(k) if (S*j+1)%k==0)
            tot+=1
            if not good(n,V,n*j+1,n*k): bad+=1
print(f'sec2 missing-one-residue tables {tot}, shift(k=S-c) fails {bad}')
