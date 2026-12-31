"""PT019 M6 R19. Phase-ordered prefix counts with a bounded signed CRT mask.
Production code, exact integer arithmetic. None only describes the selected gate.
"""
from fractions import Fraction as F
from math import gcd
from gates15 import finish,veto_prefix
from gates17 import problem,rows,Row,row,crt,pair_total,bisect_positive,primes
from gates16 import add_mask

def build(V,s,P,unit=1,compress=True):
    V,s,P=problem(V,s,P)
    n=len(V)+1
    if type(unit)!=int or not 1<=unit<=n or P%unit:
        raise ValueError('unit must divide P and be <= N')
    terms={(0,1):1}
    for p in primes(unit):
        if unit%p==0:add_mask(terms,0,p)
    rem=[]
    for A in sorted(rows(V,s,P),key=lambda a:(a.size,a.e,a.v)):
        if A.size==0:continue
        if A.size==A.e:
            terms={}
            break
        if compress and A.size<=4:
            copy=terms.copy()
            for i in range(A.size):
                add_mask(copy,(A.z+i)*A.inv%A.e,A.e)
            if len(copy)<=16*n:
                terms=copy
                continue
        rem.append(A)
    return V,s,P,terms,tuple(rem)

class Chart:
    """Prefix in pivot phase order; second prefix along one arithmetic fibre."""
    def __init__(self,built,index):
        V,s,P,terms,rem=built
        n=len(V)+1
        if index is None:
            A=Row(0,1,0,0,0)
            others=rem
        else:
            A=rem[index]
            others=rem[:index]+rem[index+1:]
        E=A.e
        self.E=E;self.A=A;self.T=P//E;self.P=P;self.s=s;self.n=n
        self.L=A.z+A.size
        self.H=E-A.size
        self.terms=terms;self.others=others
        self.lines=[]
        alpha=pow(A.inv,-1,E) if E>1 else 0
        for (r,d),mu in terms.items():
            T=P//d
            c=gcd(d,E)
            B=E//c
            delta=(alpha*r-self.L)%c
            z0=(self.L+delta-alpha*r)//c
            inv=pow(alpha*(d//c),-1,B) if B>1 else 0
            start=s+F(r,P)
            charges=[row(b.v,n,start,T) for b in others]
            self.lines.append((mu,T,c,B,delta,z0,inv,charges))

    def prefix(self,h):
        if not 0<=h<=self.H:raise ValueError('bad phase length')
        ans=0
        for mu,T,c,B,delta,z0,inv,charges in self.lines:
            length=(h+c-1-delta)//c
            if not length:continue
            A=Row(0,B,inv,z0,length)
            ans+=mu*(length*(T//B)-sum(pair_total(A,b,T) for b in charges))
        return ans

    def fibre(self,i):
        if not 0<=i<self.H:raise ValueError('bad phase')
        E,P=self.E,self.P
        base=(self.L+i)*self.A.inv%E
        parts=[]
        for (r,d),mu in self.terms.items():
            sol=crt(base,E,r,d)
            if sol is None:continue
            z,q=sol
            parts.append((mu,(z-base)//E,q//E,self.s+F(z,P),P//q))
        def prefix(h):
            if not 0<=h<=self.T:raise ValueError('bad fibre length')
            value=0
            for mu,a,m,start,T in parts:
                length=(h+m-1-a)//m
                if length:
                    value+=mu*(length-sum(veto_prefix(b.v,self.n,start,T,length) for b in self.others))
            return value
        return base,prefix

    def read(self):
        i,n1=bisect_positive(self.H,self.prefix)
        if i is None:return None,0,0
        base,score=self.fibre(i)
        j,n2=bisect_positive(self.T,score)
        if j is None:raise ArithmeticError("positive phase with empty fibre")
        return base+self.E*j,n1,n2

def pivot(V,s,P,unit=1,compress=True):
    built=build(V,s,P,unit,compress)
    V,s,P,terms,R=built
    info=dict(terms=len(terms),residual=len(R),exact=len(R)<=2 or not terms,
              k=None,empty=None,unit=unit)
    if not terms:return None,dict(info,empty=True,total=0)
    best=None
    for i in (range(len(R)) if R else [None]):
        C=Chart(built,i)
        score=C.prefix(C.H)
        if best is None or score>best:best=score
        if score>0:
            k,n1,n2=C.read()
            if k is None or gcd(k,unit)!=1:raise ArithmeticError('failed extraction')
            t=finish(V,s+F(k,P))
            return t,dict(info,empty=False,k=k,credit=score,total=score if info['exact'] else None,
                          phase=n1,fibre=n2,pivot=C.A.v)
        if info['exact']:
            if score!=0:raise ArithmeticError('negative exact total')
            return None,dict(info,empty=True,total=0,credit=0)
    return None,dict(info,credit=best,total=None)

