import sys, json, random, subprocess, itertools, math, time
from math import gcd
from functools import reduce
EX='/workspace/work/sweep/key18-22/a00/ex'
CFG={8:dict(k=18,p=367,T=[[1,2,3,4,5,6,7],[1,2,3,4,5,7,12],[1,4,5,6,7,11,13]]),
     9:dict(k=19,p=383,T=[[1,2,3,4,5,6,7,8]]),
     10:dict(k=20,p=269,T=[[1,2,3,4,5,6,7,8,9]])}
def d3(V,a,d,N):
    if not (0<a<d): return False
    for v in V:
        r=(v*a)%d
        if N*min(r,d-r)<d: return False
    return True
def run(N,tables):
    k=CFG[N]['k']; inp='\n'.join(' '.join(map(str,t)) for t in tables)+'\n'
    o=subprocess.run(['node',f'{EX}/{k}/lib.js'],input=inp,capture_output=True,text=True,check=True).stdout
    return [json.loads(l) for l in o.strip().split('\n')]
def verify(N,tables,label):
    t0=time.time(); res=run(N,tables); dt=time.time()-t0
    stats={}; fails=[]
    for t,r in zip(tables,res):
        if r['err'] or not r.get('t'):
            fails.append((t,r)); stats['FAIL']=stats.get('FAIL',0)+1; continue
        a,d=int(r['t'][0]),int(r['t'][1])
        if not d3(t,a,d,N): fails.append((t,r,'D3 FAIL')); stats['D3FAIL']=stats.get('D3FAIL',0)+1; continue
        stats[r['how']]=stats.get(r['how'],0)+1
        ps=r['p']; stats.setdefault('primes',{}); stats['primes'][ps]=stats['primes'].get(ps,0)+1
    return dict(label=label,N=N,n=len(tables),secs=round(dt,1),stats=stats,fails=fails[:10],nfail=len(fails))
def prim(t): return reduce(gcd,[abs(x) for x in t])==1
def exhaustive(N,mx):
    return [t for t in itertools.combinations_with_replacement(range(1,mx+1),N-1) if prim(t)]
def rnd(N,n,hi,seed,signed=True):
    R=random.Random(seed); out=[]
    while len(out)<n:
        t=[R.randint(1,hi)*(R.choice([1,-1]) if signed else 1) for _ in range(N-1)]
        g=reduce(gcd,[abs(x) for x in t]); t=[x//g for x in t]; out.append(t)
    return out
def forced(N,n,seed,lift=10**9):
    """tables congruent to a scaled/permuted template mod p, so grid on p fails and shift/exact branch is used"""
    R=random.Random(seed); p=CFG[N]['p']; T=CFG[N]['T']; out=[]
    while len(out)<n:
        D=R.choice(T); c=R.randint(1,p-1); L=R.choice([0,1,2,10,1000,lift,10**30])
        t=[]
        for d in D:
            base=(c*d)%p
            if R.random()<0.5: base=base-p   # other sign representative
            x=base+p*R.randint(-L,L) if L else base
            if x==0: x=base
            t.append(x*R.choice([1,-1]))
        R.shuffle(t)
        if any(x==0 for x in t): continue
        g=reduce(gcd,[abs(x) for x in t])
        if g!=1: continue
        out.append(t)
    return out
if __name__=='__main__':
    which=sys.argv[1]; N=int(sys.argv[2])
    if which=='ex': tabs=exhaustive(N,int(sys.argv[3])); lab=f'exhaustive nondecr primitive max<={sys.argv[3]}'
    elif which=='rnd': tabs=rnd(N,int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])); lab=f'random signed {sys.argv[3]} up to {sys.argv[4]} seed {sys.argv[5]}'
    elif which=='forced': tabs=forced(N,int(sys.argv[3]),int(sys.argv[4])); lab=f'forced-template mod p {sys.argv[3]} seed {sys.argv[4]}'
    elif which=='one': tabs=[list(map(int,sys.argv[3:]))]; lab='single'
    r=verify(N,tabs,lab); print(json.dumps(r,default=str))
