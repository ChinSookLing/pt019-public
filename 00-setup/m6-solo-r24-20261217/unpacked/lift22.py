"""R22 sufficient gate. Closed safe intervals, integer arithmetic, no grid loop."""
from fractions import Fraction as F
from math import lcm
from collections import defaultdict
if not __debug__:raise RuntimeError("assertions required")

def band(N,D,phi,a,b):
    assert 0<a<=b and 0<=phi<1 and D%(a*N*phi.denominator)==0 and D%(b*N*phi.denominator)==0
    A,C=D//a,D//b
    return A,int(A*(F(1,N)-phi)),C,int(C*(1-F(1,N)-phi))

def count(H,l,r):
    """Number of q in [l,r] in some closed [Aj+B,Cj+E]."""
    A,B,C,E=H
    i=-((E-l)//C);j=(r-B)//A
    if A>C:j=min(j,(E-B)//(A-C))
    if i>j:return 0
    n=j-i+1
    exact=(C-A)*((i+j)*n//2)+(E-B+1)*n
    exact-=max(0,l-(A*i+B))+max(0,C*j+E-r)
    assert 0<=exact<=r-l+1
    return exact

def partition(N,D,phi,V,M):
    dp=[0];link=[]
    for j,b in enumerate(V):
        best=None
        for i in range(j+1):
            g=band(N,D,phi,V[i],b)
            cost=dp[i]+M+1-count(g,0,M)
            if best is None or cost<best[0]:best=(cost,i,g)
        dp.append(best[0]);link.append(best[1:])
    parts=[];j=len(V)
    while j:
        i,h=link[j-1];parts.append((V[i],V[j-1],phi,h));j=i
    return dp[-1],parts[::-1]

def lift(V,s,T):
    V=tuple(V);N=len(V)+1
    if not V or any(type(v)!=int or not v for v in V):raise ValueError
    if type(s) not in (F,int) or type(T) not in (F,int) or s<0 or T<0 or s+T>=1:raise ValueError
    s,T=F(s),F(T)
    U=sorted(set(map(abs,V)))
    D=128*N*s.denominator*lcm(T.denominator,*U);M=int(D*T)
    groups=defaultdict(list);raw=0
    for v in U:
        p=s*v%1;groups[p].append(v)
        raw+=M+1-count(band(N,D,p,v,v),0,M)
    parts=[];cost=0
    for phi,G in sorted(groups.items()):
        val,w=partition(N,D,phi,G,M)
        cost+=val;parts.extend(w)
    def slack(l,r):
        return r-l+1-sum(r-l+1-count(h,l,r) for a,b,p,h in parts)
    assert cost<=raw and slack(0,M)==M+1-cost
    summary={'D':D,'M':M,'singles':raw,'cost':cost,
             'groups':[(a,b,str(p)) for a,b,p,_ in parts],'splits':0}
    if cost>=M+1:return None,summary
    l=0;r=M
    while l<r:
        m=(l+r)//2
        if slack(l,m)>0:r=m
        else:l=m+1
        summary['splits']+=1
    t=s+F(l,D)
    assert slack(l,l)==1 and 0<t<1 and all(N*min(w*t%1,-w*t%1)>=1 for w in V)
    # Same individual circle numbers, return the exact left endpoint.
    summary['q']=l
    ans=max(s,*(F(N*(w*t//1)+1,N*w) for w in U))
    assert 0<ans<=t and all(N*min(w*ans%1,-w*ans%1)>=1 for w in V)
    return ans,summary


def forge(V):
    """Partial selector, None means OPEN, even after every trial."""
    from gate22 import first
    V=tuple(V)
    t,e,q,stats,record=first(V)
    if t is not None:return t,"anchor",e
    N=len(V)+1
    for d in range(2,N+1):
        s=F(1,d)
        for m in (1,N,4*N):
            for v in sorted(set(map(abs,V))):
                T=F(m,v)
                if s+T>=1:continue
                a,_=lift(V,s,T)
                if a is not None:return a,(d,m,v),False
    return None,"OPEN",False
