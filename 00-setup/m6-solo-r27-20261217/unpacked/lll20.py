"""Exact LLL subroutine extracted from A00 R1 decide.py. Columns stored as tuples."""
from fractions import Fraction as F
from math import gcd,lcm,floor,ceil
from linear import dot,mult,trans,inv,LP
def lll(A):
    # A rational matrix, columns are independent. U returned as a list of columns.
    B=trans(A);n=len(B)
    U=[tuple(int(i==j) for i in range(n)) for j in range(n)]
    mu=[[F(0)]*n for _ in range(n)]
    norms=[]
    for i in range(n):
        for j in range(i+1):
            q=F(dot(B[i],B[j]))-sum(mu[i][k]*mu[j][k]*norms[k] for k in range(j))
            if j<i:mu[i][j]=q/norms[j]
            else:norms.append(q)
    k=1
    while k<n:
        for j in reversed(range(k)):
            r=floor(mu[k][j]+F(1,2))
            if r:
                U[k]=tuple(a-r*b for a,b in zip(U[k],U[j]))
                for t in range(j):mu[k][t]-=r*mu[j][t]
                mu[k][j]-=r
        u=mu[k][k-1];x=norms[k-1];y=norms[k];z=y+u*u*x
        if z>=F(3,4)*x:k+=1;continue
        U[k-1],U[k]=U[k],U[k-1]
        for j in range(k-1):mu[k][j],mu[k-1][j]=mu[k-1][j],mu[k][j]
        v=u*x/z;mu[k][k-1]=v
        norms[k-1],norms[k]=z,x*y/z
        for j in range(k+1,n):
            t=mu[j][k]
            mu[j][k]=mu[j][k-1]-u*t
            mu[j][k-1]=t+v*mu[j][k]
        k=max(1,k-1)
    return U,mu

