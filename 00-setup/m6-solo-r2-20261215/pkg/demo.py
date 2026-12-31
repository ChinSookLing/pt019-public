from multi import *

def recurrence(N):
    n=N-1
    # x[i+1]=b[i]*x[i]+c[i]*x[0]
    B=[(j,0) for j in range(N//2+1,N+1)]
    B+=[(4,1)]*(n-1-len(B))
    def make(seed,j):
        x=[seed]
        for i,(b,c) in enumerate(B):x.append(b*x[-1]+c*seed+int(i==j))
        return tuple(x)
    u=make(1,-1)
    M=[make(0,j) for j in range(n-1)]
    steps=[(F(m[-1],u[-1]),m) for m in M]
    assert max(b+c+1 for b,c in B)<N*(N-1)//2
    assert all(any(x%h==0 for x in u) for h in range(2,N+1))
    assert all(gcd(*(u[:i]+u[i+1:]))==1 for i in range(n))
    return u,steps

def confirm(u,out):
    a,d=out['t'].as_integer_ratio()
    v=min(min(a*x%d,-a*x%d) for x in u)
    assert 0<a<d and (len(u)+1)*v>=d
    return v

def power(k):
    b=k;u=tuple(b**i for i in range(k+1))
    parts=[(F(1,b**j),tuple(x//(b**j) for x in u)) for j in range(1,k+1)]
    a0,m0=parts[0]
    return u,[parts[0]]+[(a+a0,tuple(x+y for x,y in zip(m,m0))) for a,m in parts[1:]]

if __name__=='__main__':
    for N in range(6,27):
        u,st=recurrence(N)
        out=lift(u,st);v=confirm(u,out)
        assert out['mode']=='row'
        if N<=7: print('N',N,'u',u,'t',out['t'],'min residue',v)
    print('recurrence N=6..26 all witnesses')
    for k in [12,14,16,18,20]:
        u,st=power(k)
        out=lift(u,st);v=confirm(u,out)
        t0=out['nearest']
        assert out['mode']=='balanced' and not accept(u,t0,1,k+2)
        print('N',k+2,'near fails',t0,'balanced',out['t'],'min residue',v)
    for N in (6,7,8,10,12,16,24,32,64,100,128,256):
        old,l,sq,T=bounds(N)
        assert (T+1==old or T+1==l or (T+1)**2>=sq) and T**2<sq
        print('N',N,'old',old if N<=10 else len(str(old)),'new',T+1 if N<=10 else len(str(T+1)),'(N>10 digits)','A' if T+1==old else 'B' if T+1==l else 'C')
