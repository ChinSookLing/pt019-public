from transfer import *
def locked(n,K):
    D=4*n*(n-1)
    B=tuple(K*D+4*n+1+j for j in range(n-2))
    s=F(1,D)
    _,w,_,d,z=demand(B,1,s)
    assert B[1]-B[0]==1 and d[0]+d[1]<z and good(B+(1,),F(1,n),n)
    return B,s
def free(n,K):
    b=K*K;h=K+1
    B=tuple(b+j*h for j in range(n-2))
    s=F(1,(n-1)*b)
    H=widths(n)
    assert K%2==0 and K>2*n*n and K>H*(n-2)*(n-3)//2+1
    assert gcd(*B)==1 and K%lcm(*range(1,n+1))==0
    assert all(any(x%a==0 for x in B) for a in range(2,n+1))
    assert (1-K)*h%b==1
    x=F(K-1,2*K)
    t=lift(B,1,s,x)
    return B,s,t
if __name__=='__main__':
    for n in range(5,81):
        K=10**100*lcm(*range(1,n+1))
        V,s=locked(n,K)
        B,a,t=free(n,K)
        if n<=10:
            p,_,stats=guard(V,1,s)
            assert p is None
            j,st=joint((1,),V,F(1,2),s)
            assert j is None
            q,_,stat2=guard(B,1,a)
            assert q is not None and good(B+(1,),q,n)
            print('N cap guard-locked-nodes joint-locked-nodes guard-free-nodes',n,widths(n),stats['nodes'],st['nodes'],stat2['nodes'])
    print('N=5..80 both explicit families checked. N=5..10 exact lattice comparison.')
    print('all-guard cap H(N)',[(n,widths(n)) for n in (5,6,7,8,10,12,16,100,10**8)])
