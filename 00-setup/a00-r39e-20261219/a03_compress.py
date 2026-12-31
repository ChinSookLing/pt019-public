import random
from fractions import Fraction as F
random.seed(39)
def rref(M):
    M=[[F(x) for x in row] for row in M]; R=len(M); C=len(M[0]) if R else 0; piv=[]; r=0
    for c in range(C):
        p=next((i for i in range(r,R) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; pv=M[r][c]; M[r]=[x/pv for x in M[r]]
        for i in range(R):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        piv.append(c); r+=1
        if r==R: break
    return M,piv
def rank(M): return len(rref(M)[1]) if M and M[0] else 0
def null(M,C):
    R,piv=rref(M); out=[]
    for f in [c for c in range(C) if c not in piv]:
        v=[F(0)]*C; v[f]=F(1)
        for k,c in enumerate(piv): v[c]=-R[k][f]
        out.append(v)
    return out
def cols(A,J): return [[row[j] for j in J] for row in A]
def compress(A,n):
    r=rank(A); B=null(A,n); d=len(B)
    for h in range(0,n*(d-1)+2):
        z=[sum(B[k][i]*h**k for k in range(d)) for i in range(n)]
        if all(z): break
    s=[1 if c>0 else -1 for c in z]; m=min(abs(c) for c in z); z=[c/m for c in z]
    for _ in range(n+1):
        J=[i for i in range(n) if s[i]*z[i]>1]
        if not J: break
        ns=null(cols(A,J),len(J))
        if not ns: break
        e=[F(0)]*n
        for k,i in enumerate(J): e[i]=ns[0][k]
        if not any(s[i]*e[i]<0 for i in J): e=[-c for c in e]
        lam=min((s[i]*z[i]-1)/(-s[i]*e[i]) for i in J if s[i]*e[i]<0)
        z=[z[i]+lam*e[i] for i in range(n)]
    assert all(s[i]*z[i]>=1 for i in range(n))
    assert all(sum(F(A[a][i])*z[i] for i in range(n))==0 for a in range(len(A)))
    return r,len(set(abs(c) for c in z))
bad=cnt=0
for trial in range(3000):
    r=random.randint(1,6); n=random.randint(r+1,r+6)
    A=[[random.choice([-3,-2,-1,0,0,1,2,3]) for _ in range(n)] for _ in range(r)]
    if rank(A)!=r: continue
    if any(rank(cols(A,[j for j in range(n) if j!=i]))!=r for i in range(n)): continue
    rr,k=compress(A,n); cnt+=1
    if k>rr+1: bad+=1
print('A03 independent compression: tested',cnt,'violations',bad)
print('sec5',[sum(a*b for a,b in zip(row,[5,6,2,2])) for row in [[2,0,-3,-2],[0,3,-7,-2]]])
