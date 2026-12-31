from search import *
from fractions import Fraction as F
def shortest(X,N):
    d,S=intervals(X,N)
    T=S
    for r in range(2,N//2+1):
        T=plus(T,S,d)
        if r%2==1 and T[0][0]==0:return r
    return 0
def dense(hi):
    maxr=3
    for N in range(6,hi+1):
        ct=0
        for i,j in combinations(range(1,N),2):
            if any(x%2 and 2*x>=N for x in (i,j)):continue
            X=tuple(x for x in range(1,N) if x not in (i,j))
            r=shortest(X,N)
            if r==0 or r>maxr:
                print('NEW',N,i,j,r)
                if r==0: return
                maxr=r
            if r>=5:ct+=1
        print(N,ct)
if __name__=='__main__':dense(64)
