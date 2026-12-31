from lifts import *
from itertools import count, islice
def makeX(d,r):
    return list(islice((x for x in count(1) if x%d),r))
def before(p,K):
    d=p**(K-1)+1;N=p*d-1;s=F(1,d)
    pos=list(shifts(s,p,K))
    Y=[]
    for i,h,t in pos[:-1]:
        if i==0 and h==p-1:y=d
        else:
            a=pow(p**i,-1,d)
            b=(p**i*a-1)//d
            j=(-(b+h*a)*pow(p**i+d*h,-1,p))%p
            y=a+j*d
        y+=len(Y)*p*d
        assert gcd(y,p)==1 and N*dist(y*t)<1
        Y.append(y)
    assert Y[0]==1 and N*dist(Y[0]*pos[-1][-1])<1
    X=makeX(d,N-1-len(Y));V=sorted([p*x for x in X]+Y)
    return N,V,s
def extra(p,K):
    N=p**K+p;d=N-1;s=F(1,d)
    Y=[pin(p,K,N,i,h)+k*p*d for k,(i,h,t) in enumerate(shifts(s,p,K))]
    X=makeX(d,N-1-len(Y));V=sorted([p*x for x in X]+Y)
    return N,V,s
def verify(N,V,p,K,s):
    assert len(V)==len(set(V))==N-1
    X,Y=split(V,p)
    assert all(safe(X,s*p**i,N) for i in range(K))
    for i in range(K):
        for h in range(p):
            t=((s*p**i+h)/p)%1
            assert not safe(V,t,N),(i,h,t)
    print('N,p,K,m',N,p,K,len(Y),'all',p*K,'blocked')
if __name__=='__main__':
    for p,K in [(2,2),(2,3),(2,4),(3,2),(3,3),(5,2),(7,2)]:
        for build in (before,extra):
            N,V,s=build(p,K)
            verify(N,V,p,K,s)
            if p==K==2:print(V,s)
    verify(5,[1,2,3,4],2,2,F(1,3))
    assert safe([1,2,3,4],F(1,5),5)
