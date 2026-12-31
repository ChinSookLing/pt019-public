import json, itertools, random, math, sys
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def primerange(a,b): return [p for p in range(a,b) if isprime(p)]
EX='/workspace/work/sweep/key18-22/a00/ex'
d=json.load(open(f'{EX}/22/expected.json'))
lists={}
import re
src=open(f'{EX}/22/key22.js').read()
P=json.loads(re.search(r'const P=(\{.*?\});',src).group(1))
klist={8:f'{EX}/18/audit.js',9:f'{EX}/19/audit.js',10:f'{EX}/20/audit.js'}
for n,f in klist.items():
    lists[n]=json.loads(re.search(r'const P=(\[.*?\]);',open(f).read()).group(1))
out={'packs':[]}
def prod(a): return math.prod(a)
for pk in d['packs']:
    N=pk['N'];k=pk['k'];r=pk['r'];B=pk['B'];m=N-1;H=(N*m//2)**(m-1)
    ok=dict(N=N,k=k,r=r,size=len(B),size_formula=(k-1)*m+r,all_prime=all(isprime(p) and p>N for p in B),
        increasing=all(B[i]<B[i+1] for i in range(len(B)-1)),subset_of_KEY_list=set(B)<=set(lists[N]),same_as_key22_P=(P[str(N)]==lists[N]),
        ineq1=prod(B[:k+1])>H, ineq2=r**r*prod(B[:k*r])>H**r, ineq1_val=str(prod(B[:k+1])), ineq2_ratio=float(r**r*prod(B[:k*r]))/float(H**r))
    out['packs'].append(ok)
def min_cover_sum(primes,m):
    # exact min over partitions of primes into <=m groups of sum of group products (empty group -> row could be 1, contributes 1 but rows count m: add (#empty) *1)
    n=len(primes); full=(1<<n)-1
    pr=[1]*(1<<n)
    for s in range(1,1<<n):
        lb=s&-s; i=lb.bit_length()-1; pr[s]=pr[s^lb]*primes[i]
    INF=float('inf'); dp=[INF]*(1<<n); dp[0]=0
    best=None
    for g in range(m):
        nd=[INF]*(1<<n)
        for s in range(1<<n):
            if dp[s]==INF: continue
            rest=full^s
            # add one group (possibly empty -> row value 1)
            v=dp[s]+1
            if v<nd[s]: nd[s]=v
            sub=rest
            while sub:
                v=dp[s]+pr[sub]
                if v<nd[s|sub]: nd[s|sub]=v
                sub=(sub-1)&rest
        dp=nd
    return dp[full]
# small-N exhaustive lemma test
small=[]
for N in (4,5,6):
    m=N-1;H=(N*m//2)**(m-1)
    pool=list(primerange(N+1,400))
    for k in range(1,5):
        for r in range(1,m+1):
            size=(k-1)*m+r
            if size>13 or size<k+1: continue
            # try several windows of consecutive primes
            for st in range(0,len(pool)-size,3):
                B=pool[st:st+size]
                c1=prod(B[:k+1])>H; c2=r**r*prod(B[:k*r])>H**r
                if not c1: continue
                mn=min_cover_sum(B,m)
                small.append(dict(N=N,k=k,r=r,B0=B[0],size=size,c2=c2,minS=mn,H=H,lemma_holds=(mn>H) if c2 else None,cover_le_H=(mn<=H)))
                if len(small)>4000: break
bad=[s for s in small if s['c2'] and not s['lemma_holds']]
tight=[s for s in small if (not s['c2']) and s['cover_le_H']]
out['small']=dict(cases=len(small),with_conditions=sum(1 for s in small if s['c2']),violations=bad[:5],cases_failing_ineq2_where_cover_le_H_exists=len(tight),example_tight=tight[:3])
print(json.dumps(out,default=str))
