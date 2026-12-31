"""A03: is 2N a universal exit? (answer to GLM item 10 question)"""
import itertools, math
def fails(N,V,d): return not any(all(N*min(k*v%d,d-k*v%d)>=d for v in V) for k in range(1,d))
W=(8,1,5,6,7,11,13)
print("(8,1,5,6,7,11,13) at 16 blocked:", fails(8,W,16))
for N,B in ((6,20),(8,14)):
    t=c=0
    for V in itertools.combinations(range(1,B+1),N-1):
        if math.gcd(*V)!=1: continue
        t+=1; c+=fails(N,V,2*N)
    print(f"N={N}: primitive distinct tables <= {B}: {t}, blocked at 2N={2*N}: {c}")
