from scale import *
def maxima(V,M):
    return sorted({F(a,q) for q in {v+w for v,w in combinations(V,2)} for a in range(1,q//2+1) if min(min(v*a%q,-v*a%q) for v in V)*M.denominator==q*M.numerator})
def extremal(V,t,other=False):
    a,q=t.numerator,t.denominator
    m=len(V);stats=set()
    for s in (0,1):
        A=tuple((2*v*a+q-s)//(2*q) for v in V)
        h=[v*a-x*q for v,x in zip(V,A)]
        hmax=max(map(abs,h));hmin=min(map(abs,h))
        mu,xi=F(hmin,q),F(hmax,q)
        P=tuple(v*a//q for v in V)
        Q=tuple(k+z for k,z in zip(P,A))
        assert F(1,2)<mu+xi<1 and (m-1)*mu>=xi
        assert rad(V,A)<F(1,2)
        for i,j in permutations(range(m),2):
            v,w=V[i],V[j]
            assert H(V,Q,i,j)==2*H(V,P,i,j)-v*(h[j]>0)-w*(h[i]<0)
            if h[i]==hmin and h[j]==-hmin:
                assert H(V,P,i,j)==mu*(v+w)
                assert H(V,Q,i,j)==2*mu*(v+w)
            if h[i]>0>h[j] and (other or sorted([abs(h[i]),abs(h[j])])==[hmin,hmax]):
                c=A[j]-A[i];d=V[i]-V[j]
                W=tuple(c*v+d*x for v,x in zip(V,A))
                if other and not check_S(V,W,d,F(q,h[i]-h[j])):continue
                assert check_S(V,W,d,F(q,h[i]-h[j]))
                if gcd(c,d)==1 and min(W)>0:
                    t0,u,b,n,tau=lift(V,A,c,d,W,F(q,h[i]-h[j]))
                    assert t0==t
                    if not other:
                        assert b-1<d*u<b
                        assert norm(V,P)==norm(V,tuple(o-b*z for o,z in zip(n,A)))
                        assert norm(V,Q)==norm(V,tuple(o-(b-1)*z for o,z in zip(n,A)))
                stats.add((gcd(c,d)==1,min(W)>0))
    return stats
C=Counter()
for m in range(3,20):
 for V in candidates(19,m):
  if gcd(*V)!=1 or all(v%2 for v in V):continue
  M,ph=peak(V); ts=maxima(V,M)
  stats=set.union(*(extremal(V,t) for t in ts));assert stats
  opt=(True,True) in stats
  opt2=any((True,True) in extremal(V,t,True) for t in ts)
  if not opt2: print('alt fail',V,M,stats,ts)
  C[opt,opt2,M==F(1,m+1)]+=1
print(C)
assert C=={(True,True,False):100,(False,True,False):37,(True,True,True):21,(False,False,False):5}
V=(3,4,7,10)
M,t=peak(V)
assert M==F(4,17) and maxima(V,M)==[F(3,17)]
assert extremal(V,-t,True)=={(False,True)}
print('peak guard', V, 'M',M,'at',-t)
