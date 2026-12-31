"""Exact tests at all branch boundaries of the two-row construction.
No enumeration of speed sets or search for mother solutions."""
def orient(N,s):
    a=min(s,N-1-s)
    assert 1<=a and s<=N-2 and N>=8
    if a%2:
        p=a
        q=N-1 if N%2 else N-2
    else:
        p=a-1
        if N<=3*a:
            q=N-3 if N%2 else N-4
        else:
            q=2*((p*N+2*a+1)//(2*a+2))
    if a!=s:
        p=q-p
    assert p%2 and q%2==0 and 0<q<N and q*s<=N*p<=q*(s+1)
    return q//2, q*s!=p*N

def check(N,s):
    j,up=orient(N,s)
    def A(v):
        return (2*j*v+N-int(not up))//(2*N)
    assert A(s+1)==A(s)+1
    m=N-1
    n=N-j
    assert 2*j<N and (2*n-N//2)*m>=N*n
    for r in {1,2,s,s+1,N//2,N-2,N-1}:
        for z in [0,10**60+1]:
            v=N*z+r
            w=v-A(v)
            assert w>0 and n<=m*(w-n*z)<=n*(m-1)
    print(N,s,j,'up' if up else 'down')
for N,s in [(8,2),(11,2),(12,2),(13,4),(14,4),(9,4),(10,4),(18,6),
            (17,6),(19,6),(12,1),(13,1),(12,10),(2313,2310),
            (10**40+1,10**39),(10**40,10**40-3)]:
    check(N,s)
