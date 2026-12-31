import random, math
random.seed(20261229)
def safe_q(V,N,q):
    for a in range(1,q//2+1):
        if all(N*min((a*v)%q,q-(a*v)%q)>=q for v in V): return True
    return False
for N in range(3,9):
  worst=(0,None)
  for _ in range(150):
    rest=sorted(random.sample(range(1,31),N-2)); M=random.randint(31,600); V=rest+[M]
    if math.gcd(*V)!=1: continue
    j=1
    while not safe_q(V,N,M+j): j+=1
    if j>worst[0]: worst=(j,V)
  print(N,worst,flush=True)
