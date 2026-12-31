from glue import *
from crosscheck import direct
def cap(m,k):
    a,b=F(2,m),F(2,m+1)
    if k==1:return b
    u=max(a+b,a*(1+b)/(1-b))
    for j in range(3,k+1):
        s=(j-1)*a+b
        lim=[]
        if s<1:lim.append(s/(1-s))
        if u is not None and u<=1-a:lim.append(a+2*u)
        u=min(lim,default=None)
    return u
def tight(C,k):
    m=len(C)+k;N=m+1
    special=(C==(1,3) and k==3)
    assert special or cap(m,k) is not None
    count=Counter();leaves=[]
    def visit(P,r):
        nonlocal leaves
        K=list(cells(P,m))
        assert K
        count[r]+=1
        if r==1:
            old=[band(P,n,N) for n,l,b in K if l<=F(1,2)]
            height=min(ceil(F(2,N)/(b-a)) for a,b in old)
            for B in range(max(P)+1,height):
                count[0]+=1
                miss=all(ceil(B*a-1+F(1,N))>floor(B*b-F(1,N)) for a,b in old)
                assert miss!=direct(P,B)
                if miss:
                    leaves.append(P+(B,))
            return
        length=max(b-a for _,a,b in K)
        assert length>0
        high=45 if special and r==3 else ceil(cap(m,r)/length)
        for s in range(max(P)+1,high):visit(P+(s,),r-1)
    visit(C,k)
    return leaves,tuple(count[i] for i in range(k,-1,-1))
if __name__=='__main__':
    for k in (2,3):
        for C in sorted({V[:-k] for V in inputs() if not fastest(V)}):
            if not cap(len(C)+k,k) and (C,k)!=((1,3),3):continue
            B,J=tight(C,k)
            print(k,C,len(B),J,[V[-k:] for V in B])
            for V in B:
                if V[-1]>=3*V[-2] or not records(V)[0]:print('exception',V)
