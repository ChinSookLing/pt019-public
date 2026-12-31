"""Rational LP. Maximize coordinates on a bounded nonempty section, or give a separating multiplier."""
from fractions import Fraction as F

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def mult(M,x):
    return tuple(dot(row,x) for row in M)

def trans(M):
    return tuple(zip(*M,strict=True))

def inv(A):
    n=len(A)
    T=[[F(a) for a in row]+[F(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        k=next(i for i in range(j,n) if T[i][j])
        T[j],T[k]=T[k],T[j]
        g=T[j][j];T[j]=[a/g for a in T[j]]
        for i in range(n):
            if i!=j and T[i][j]:
                g=T[i][j]
                T[i]=[a-g*b for a,b in zip(T[i],T[j])]
    return tuple(tuple(r[n:]) for r in T)

class LP:
    """A x <= b with x free. Dictionary basic = constant + coeff * nonbasic."""
    def __init__(self,A,b):
        self.A=A;self.b=b
        self.d=d=len(A[0]); self.m=m=len(b)
        self.art=2*d+m
        self.B=list(range(2*d,2*d+m))
        self.J=list(range(2*d))+[self.art]
        self.M=[[F(rhs)]+[-F(a) for a in r]+[F(a) for a in r]+[F(1)] for r,rhs in zip(A,b)]
        self.empty=None
        i=min(range(m),key=lambda i:b[i])
        if b[i]<0:
            self.pivot(i,len(self.J)-1)
            self.optimize({self.art:-1})
            if self.art in self.B:
                i=self.B.index(self.art)
                if self.M[i][0]>0:
                    self.empty=self.dual({self.art:-1})
                    assert dot(self.empty,b)<0
                    return
                j=next(j for j,var in enumerate(self.J) if self.M[i][j+1])
                self.pivot(i,j)
        j=self.J.index(self.art)
        self.J.pop(j)
        for r in self.M:r.pop(j+1)

    def pivot(self,i,j):
        old=self.M[i];p=old[j+1]
        new=[-a/p for a in old];new[j+1]=1/p
        for k,r in enumerate(self.M):
            if i!=k and r[j+1]:
                q=r[j+1]
                row=[a+q*x for a,x in zip(r,new)]
                row[j+1]=q*new[j+1]
                self.M[k]=row
        self.M[i]=new
        self.B[i],self.J[j]=self.J[j],self.B[i]

    def reduced(self,c):
        row=[F(c.get(v,0)) for v in self.J]
        for v,r in zip(self.B,self.M):
            if c.get(v,0):row=[a+c[v]*b for a,b in zip(row,r[1:])]
        return row

    def optimize(self,c):
        while True:
            cost=self.reduced(c)
            pos=[(v,j) for j,v in enumerate(self.J) if cost[j]>0]
            if not pos:return
            _,j=min(pos)
            _,_,i=min((r[0]/-r[j+1],v,i) for i,(v,r) in enumerate(zip(self.B,self.M)) if r[j+1]<0)
            self.pivot(i,j)

    def dual(self,c):
        y=[F(0)]*self.m
        for v,z in zip(self.J,self.reduced(c)):
            if 2*self.d<=v<self.art:y[v-2*self.d]=-z
        return tuple(y)

    def maximize(self,h):
        d=self.d
        c={i:a for i,a in enumerate(h) if a}
        c.update({i+d:-a for i,a in enumerate(h) if a})
        self.optimize(c)
        vals=dict((v,r[0]) for v,r in zip(self.B,self.M))
        x=tuple(vals.get(i,0)-vals.get(i+d,0) for i in range(d))
        y=self.dual(c)
        if not (min(y)>=0 and mult(trans(self.A),y)==tuple(h) and dot(self.b,y)==dot(h,x)):
            raise ArithmeticError('dual inconsistency')
        return dot(h,x),x,y
