import sys,itertools,math,time
sys.path.insert(0,'.')
from PT019_TFN_F_v01 import attempt
n=int(sys.argv[1]); hi=int(sys.argv[2]); T=time.time()
cnt=0;miss=[]
for c in itertools.combinations(range(1,hi+1),n-1):
    if math.gcd(*c)!=1: continue
    p,_=attempt(c); cnt+=1
    if p is None: miss.append(c)
print(n,hi,cnt,'miss',len(miss),miss[:5],round(time.time()-T))
