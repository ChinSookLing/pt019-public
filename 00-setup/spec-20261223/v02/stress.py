import sys, random, time
sys.path.insert(0,'.')
from PT019_TFN_F_v01 import attempt, F
def accept(V,a,D):
    N=len(V)+1
    if not (0<a<D): return False
    for x in V:
        r=(a*x)%D
        if N*min(r,D-r)<D: return False
    return True
random.seed(int(sys.argv[1])); T=time.time(); tot=0; miss=[]; bad=[]
budget=float(sys.argv[2])
while time.time()-T<budget:
    n=random.randint(3,11); mode=random.random()
    if mode<0.4: hi=random.choice([10,20,40,100])
    else: hi=random.choice([1000,10**6,10**12])
    V=tuple(random.choice([-1,1])*random.randint(1,hi) for _ in range(n-1))
    if random.random()<0.2: V=V[:-1]+(V[0],)  # repeat
    pair,path=attempt(V); tot+=1
    if pair is None: miss.append(V); continue
    if not accept(V,*pair): bad.append((V,pair))
print('seed',sys.argv[1],'tested',tot,'miss',len(miss),'bad',len(bad)); print(miss[:5],bad[:3])
