"""Separate verifier: rational linear algebra only. Does not call LP, LLL, or the search."""
from fractions import Fraction as F
from math import floor,ceil,gcd,lcm
import json

def require(cond):
    if not cond:raise ValueError('invalid certificate')

def inverse(A):
    # Solve by elementary row operations with elimination above and below pivots.
    d=len(A)
    require(all(len(row)==d for row in A))
    M=[list(map(F,row))+[F(i==j) for j in range(d)] for i,row in enumerate(A)]
    for i in range(d):
        idx=next(j for j in range(i,d) if M[j][i]!=0)
        M[i],M[idx]=M[idx],M[i]
        for j in range(d):
            if i!=j:
                r=M[j][i]/M[i][i]
                if r:M[j]=[a-r*b for a,b in zip(M[j],M[i])]
    return [[a/M[i][i] for a in M[i][d:]] for i in range(d)]

def product(a,b):
    require(len(a)==len(b))
    return sum(x*y for x,y in zip(a,b))
def verify(A,b,node):
    d=len(A[0])
    def linear(y):
        require(len(y)==len(A) and all(isinstance(a,(int,F)) and a>=0 for a in y))
        return [product(col,y) for col in zip(*A)],product(b,y)
    kind=node[0]
    if kind=='line':
        require(d==1)
        if any(not t[0] and a<0 for t,a in zip(A,b)):return
        lo=max(ceil(F(a,t[0])) for t,a in zip(A,b) if t[0]<0)
        hi=min(floor(F(a,t[0])) for t,a in zip(A,b) if t[0]>0)
        require(lo>hi)
    elif kind in ('flat','void'):
        y=list(node[1])
        require(all(a>=0 for a in y))
        if kind=='flat':y[node[2]]+=1
        h,rhs=linear(y)
        require(not any(h) and rhs<=0 and sum(y)>0)
    elif kind=='split':
        _,U,lo,hi,kids=node
        require(d>=2 and len(U)==d and all(type(a)==int for v in U for a in v))
        # U lists columns. The inverse of its transpose is integral iff unimodular.
        W=inverse(U)
        require(all(v.denominator==1 for row in W for v in row))
        functional=[row[-1] for row in W]
        h,l=linear(lo);j,r=linear(hi)
        require(j==functional and h==[-x for x in functional])
        L=ceil(-l);H=floor(r)
        require(len(kids)==max(0,H-L+1))
        Q=[[product(row,col) for col in U] for row in A]
        for k in range(L,H+1):
            verify([row[:-1] for row in Q],[a-row[-1]*k for a,row in zip(b,Q)],kids[k])
    else:raise ValueError(kind)

def check(V,p,q,cert):
    require(V and all(type(v)==int and v!=0 for v in V) and 0<2*p<=q)
    g=gcd(*V);u=sorted(set(abs(x)//g for x in V));n=len(u)
    D=2*q*max(u)**2;L=ceil(F(D*p,q)-F(max(u),2))
    # Reconstruct B. Check by inclusion that every legitimate residue vector is represented.
    B=[[0]*n for _ in range(n)]
    for j,v in enumerate(u):
        a=gcd(D,*u[:j]);b=gcd(a,v)
        h=a//b
        t=0 if h==1 else pow(v//b,-1,h)*(D//a)
        B[j][j]=D//h
        for i in range(j+1,n):B[i][j]=t*u[i]%D
    C=inverse(B)
    require(all(product(row,u).denominator==1 and all((x*D).denominator==1 for x in row) for row in C))
    A=[[2*x for x in row] for row in B]+[[-2*x for x in row] for row in B]
    b=[2*(D-L)+1]*n+[1-2*L]*n
    verify(A,b,cert)
    return True

def dump(cert):
    def pack(obj):
        if isinstance(obj,F):return f'{obj.numerator}/{obj.denominator}'
        if isinstance(obj,dict):return {str(k):pack(v) for k,v in obj.items()}
        if isinstance(obj,(tuple,list)):return [pack(v) for v in obj]
        return obj
    return json.dumps(pack(cert),separators=(',',':'))
def load(s):
    def unpack(obj):
        if isinstance(obj,str) and '/' in obj:return F(obj)
        if isinstance(obj,dict):return {int(k):unpack(v) for k,v in obj.items()}
        if isinstance(obj,list):return [unpack(v) for v in obj]
        return obj
    return unpack(json.loads(s))
