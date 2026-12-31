from fractions import Fraction as F
from collections import Counter
def bad(v,t,N): x=(v*t)%1; return min(x,1-x)<F(1,N)
def data(u,d,N=8):
    others=[v for v in u if v!=d]; rows=[]
    for k in range(d):
        t=F(N*k+1,N*d); rows.append((t,[1 if bad(v,t,N) else 0 for v in others]))
    return others,rows
u=(2,3,4,5,6,7,32); others,rows=data(u,32)
print('hist',[Counter(sum(b) for _,b in rows)[m] for m in range(7)])
w={3:-1,4:-2,5:1,6:-1,7:-1}
Q=sum((1-sum(b))*(3+sum(w.get(v,0)*bi for v,bi in zip(others,b)))**2 for _,b in rows)
print('Q',Q,'safe k',[int(t*256) for t,b in rows if sum(b)==0])
# example 2
u=(32,40,130,292,329,446,80); others,rows=data(u,80)
n=len(others)+1; M=[[F(0)]*n for _ in range(n)]
for _,b in rows:
    z=[1]+b; c=1-sum(b)
    for i in range(n):
        for j in range(n): M[i][j]+=c*z[i]*z[j]
def det(A):
    A=[r[:] for r in A]; n=len(A); D=F(1)
    for c in range(n):
        p=next((i for i in range(c,n) if A[i][c]!=0),None)
        if p is None: return F(0)
        if p!=c: A[c],A[p]=A[p],A[c]; D=-D
        D*=A[c][c]
        for i in range(c+1,n):
            f=A[i][c]/A[c][c]; A[i]=[a-f*b for a,b in zip(A[i],A[c])]
    return D
negM=[[-x for x in r] for r in M]
print('minors',[int(det([r[:k] for r in negM[:k]])) for k in range(1,n+1)])
print('safe k ex2',[int(t*640) for t,b in rows if sum(b)==0])
