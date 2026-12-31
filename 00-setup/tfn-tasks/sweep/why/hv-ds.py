def isp(n): return n>1 and all(n%i for i in range(2,int(n**.5)+1))
def blocked(N,V):
    for w in V:
        D=N*w
        for k in range(w):
            a=N*k+1
            if 2*a>D: break
            if all(N*min(a*v%D,D-a*v%D)>=D for v in V): return False
    return True
tot=hit=0
for N in range(44,61):
    L=(9*N)//4-30
    for p in [q for q in range(3*N//2+1,2*N+1) if isp(q) and 2*q>3*N]:
        seg=[d for d in range(2*N-p+1,p-N)]
        for i,r in enumerate(seg):
            for s in seg[i+1:]:
                V=[v for v in range(1,N+1) if v not in (r,s)]+[p]
                tot+=1
                if blocked(N,V): hit+=1; print('BLOCKED',N,p,r,s)
print('DeepSeek shape {1..N}\\{r,s}∪{p}, r,s in middle segment, N=44..60:',tot,'tables, blocked',hit)
