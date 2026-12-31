"""Targeted arithmetic checks only. Python 3.9+, no network or packages."""
from math import gcd, isqrt
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("assertions required")

def old(n,k):
    return 2*isqrt(3*(n-1)*(n*(n-k))**2//(16*k*k))+1

def tier(n,k):
    # Entries are (height, b, P). b=0 denotes the TREE fourth power.
    hp=old(n,k)
    p=(hp+1)//2
    assert 16*(p-1)**2*k*k <= 3*(n-1)*(n*(n-k))**2 < 16*p*p*k*k
    choices=[(hp,0,p)]
    for b in range(2,2*(n-1).bit_length()+2):
        power=2*(b-1)
        goal=(n-1)*b*(n*(n-k))**power
        # strict integer root bound, with equality rejected
        lo,hi=1,n*n
        if (2*hi*k)**power<=goal:
            continue
        while hi>lo+1:
            mid=(hi+lo)//2
            if (2*mid*k)**power>goal:
                hi=mid
            else:
                lo=mid
        assert (2*(hi-1)*k)**power<=goal<(2*hi*k)**power
        choices.append((b*(hi-1),b,hi))
    return min(choices)



def fold(x):return min(x%1,(-x)%1)
def rank(A):
    R=[{i:Q(v) for i,v in a.items() if v} for a in A]
    basis={}
    for row in R:
        while row:
            p=min(row)
            if p not in basis:
                basis[p]={i:v/row[p] for i,v in row.items()}
                break
            k=row[p]
            for i,b in basis[p].items():
                row[i]=row.get(i,0)-k*b
                if not row[i]: del row[i]
    return len(basis)
def ht(A):return max(map(abs,A.values()))
def example(n):
    assert n>=29 and all(n%p for p in range(2,isqrt(n)+1))
    m=n-1
    k=(m//4-1)//2
    r=2*k+1
    T=m**2+1
    u=Q(1,m)
    b=(n-1).bit_length()+2
    I=list(range(r,m-1))
    Z=[z for z in range(-k,k+1) if z]
    hs={z:1+((-2-pow(z,-1,n))%n) for z in Z}
    assert len(set(hs.values()))==2*k and min(hs.values())>=2
    S=['left']+['s'+str(z) for z in Z]
    ap,am=r+4,r+5
    base={i:n*i for i in I}
    base['B']=n*n-1
    base['left']=(m-1)**2
    for z in Z:base['s'+str(z)]=hs[z]*m-1
    v={i:T*w+m*((i==ap)-(i==am)) for i,w in base.items()}
    C=[v[i] for i in I]
    B=v['B']
    assert len(set(v.values()))==m and max(v.values())==B
    assert gcd(*C)==1 and min(v[j] for j in S)>B//m
    assert all(fold(v[j]*u)==u for j in S) and min(fold(c*u) for c in C)==2*u
    assert all(fold(v[i]*u)>Q(1,4) for i in (ap,am))
    assert all(any(w%q==0 for w in v.values()) for q in range(2,n+1))
    def hits(t):
        a,q=t.numerator,t.denominator
        return {i for i,w in v.items() if n*min(a*w%q,-a*w%q)<q}
    assert hits(u)=={'B'}
    assert hits(u-Q(1,n*B))=={'left'}
    assert hits(u+Q(1,n*B))==set(S[1:])
    # Explicit short matrix for all SIEVE rank tests.
    J=[i for i in I if i not in [ap,am]]
    rows=[]
    for a,d in zip(J[1:],J[2:]):
        row={d:1,a:-1}
        row[r+1]=row.get(r+1,0)-(d-a)
        row[r]=d-a
        rows.append(row)
    rows.extend([{2*r:1,r:-2},{ap:1,am:1,r+3:-1,r+6:-1}])
    assert len(rows)==m-r-3 and max(map(ht,rows))<=3
    a=r+2;d=m-a
    rows.append({'B':n,a:-n-1,d:-n-1})
    rows.append({'left':n,a:2-m,d:2-m,r+1:-1,r:1})
    for z,h in hs.items():
        rows.append({'s'+str(z):n,a:-h,d:-h,r+1:1,r:-1})
    assert len(rows)==m-2 and max(map(ht,rows))==n+1
    link={'B':1,r+1:-m,r:m-T,ap:-T,2*r+4:T}
    rows.append(link)
    key={name:i for i,name in enumerate(v)}
    assert all(sum(v[i]*c for i,c in row.items())==0 for row in rows)
    assert rank([{key[i]:c for i,c in row.items()} for row in rows])==n-2
    H=[tier(n,t)[0] for t in range(1,n-1)]
    assert all(x<=y for x,y in zip(sorted(map(ht,rows)),H[::-1]))
    for q in range(2,n):
        h=H[n-q-1]
        if q<=m-2:
            assert any(i%q==0 for i in J) and h>=3
        else:
            assert h>=n+1 and gcd(q,n)==1 and (base['left'] if q==m-1 else base['B'])%q==0
    # PEEL: even after all replacements are deleted the relation survives.
    assert ht(link)==T<=H[0]
    assert (n//12)*T <= b*((2*n+1)*n*m-1)
    # Character criterion for the smaller heights on the two interior rows.
    assert Q(m*b,4**(b-1))<Q(1,8) and 8*b<T and gcd(m,T)==1 and 2*r*u<=Q(1,2)
    assert base['B']%n and all(base[i]%n==0 for i in I)
    good=[]
    for l in range(n):
        bad=hits(u+Q(l,n*T))
        synthetic={i for i,w in v.items() if fold(u*w+Q(l*base[i],n))<u}
        # Here the auxiliary target is beta. B at +/-1 has equality at theta.
        assert synthetic==bad|({'B'} if l in [1,n-1] else set())
        expected=({'B'} if not l else set())|({'left'} if 4*l%n in [n-1,n-2] else set())
        expected.update('s'+str(z) for z in Z if l%n in [z%n,(2*z)%n])
        assert bad==expected
        if not bad:good.append(l)
    z0=k+1+k%2
    for j in [*Z,z0,-z0]:
        bad=hits(u+Q(j,n*T))
        if abs(j)<=k:assert 's'+str(j) in bad
        else:assert not bad
    assert min(min(z,n-z) for z in good)==z0
    print("N",n,"r",r,"T",T,"H1",H[0],"rank",n-2,"exceptional height",4*b)
    print("blocked +/- 1..",k,"first +/-",z0,"safe labels",len(good),"of",n)
    for j in [z0,-z0]:
        t=(u+Q(j,n*T))%1
        low=min(fold(t*w) for w in v.values())
        assert low>Q(1,n)
        print("t",t,"min",low)
    if n==101:
        print("hidden labels",list(hs.values()))
        print("B",B,"left",v['left'],"C exceptions",v[ap],v[am])
        print("low grid witness",next((Q(a,q) for q in range(n+1,2*n+1) for a in range(1,q) if not hits(Q(a,q))),None))
for n in (29,37,53,101,197):
    example(n)

def hard():
    # Every entry is integral. Use the previous SIEVE heights independently.
    n,m,r,k,b=101,100,25,12,9
    G=[261,148,355,469,427,295,282,473,328,403,53,437,17,
       199,197,193,191,181,179,173,167,163,471,151,149,139,137,
       131,127,113,109,107,103,101,97,89,83,79,73,143]
    idx=[28,29,36,30,31,32,*range(37,50),*range(51,73)]
    assert len(idx)==len(G)+1==41
    e={28:1}
    for i,j,g in zip(idx,idx[1:],G): e[j]=g*e[i]
    T=500*e[72]
    assert all(T%q==0 for q in range(2,203)) and e[36]%36==0
    I=list(range(25,99))
    J=[i for i in I if i not in idx]
    Z=[z for z in range(-k,k+1) if z]
    hs={z:1+((-2-pow(z,-1,n))%n) for z in Z}
    S=['left']+['s'+str(z) for z in Z]
    base={i:n*i if i!=28 else 0 for i in I}
    base.update({'B':n*n-1,'left':(m-1)**2})
    for z in Z:base['s'+str(z)]=hs[z]*m-1
    off={i:int(i in idx and 30<=i<=47 and i!=36) for i in I}
    pert={i:e.get(i,0)+off[i] for i in I}
    v={i:T*w+pert.get(i,0) for i,w in base.items()}
    B=v['B']
    assert len(set(v.values()))==100 and min(v.values())==1 and B==max(v.values()) and B>100
    assert gcd(*(v[i] for i in I))==1
    u=Q(1,2)+Q(1,m*T)
    assert min(fold(v[i]*u) for i in I)>Q(1,m)
    assert all(fold(v[j]*u)==Q(1,m) for j in S)
    assert fold(B*u)==0 and min(v[j] for j in S)>B//m
    def hits(t):
        a,q=t.numerator,t.denominator
        return {i for i,w in v.items() if n*min(a*w%q,-a*w%q)<q}
    assert hits(u)=={'B'}
    assert hits(u-Q(1,n*B))=={'left'}
    assert hits(u+Q(1,n*B))==set(S[1:])
    assert all(B%q==0 for q in range(2,203))
    # Short independent rows, stored as sparse dictionaries.
    def add(*terms):
        a={}
        for k,d in terms:
            for i,w in d.items(): a[i]=a.get(i,0)+k*w
        return {i:w for i,w in a.items() if w}
    def unit(i): return {i:1}
    D={26:1,25:-1}
    rows=[{27:1,26:-2,25:1},{50:1,25:-2},{75:1,50:-1,25:-1},{98:1,73:-1,25:-1}]
    rows.extend(add((1,{i+1:1,i:-1}),(-1,D)) for i in range(73,98))
    rows.extend({i:1,50:1,i+50:-1} for i in (33,34,35))
    assert len(rows)==len(J)-1==32 and max(map(ht,rows))<=2
    A={25:1,75:1}
    rows.append(add((n,unit('B')),(-n-1,A)))
    rows.append(add((n,unit('left')),(2-m,A),(-1,D)))
    for z,h in hs.items():rows.append(add((n,unit('s'+str(z))),(-h,A),(1,D)))
    assert len(rows)==58 and max(map(ht,rows))==102
    E={28:unit(28)}
    for i in idx[1:]:
        a=50 if i<=48 else 25
        assert i+a in J and a in J
        E[i]=add((1,{i:1,a:1,i+a:-1}),(-off[i],unit(28)))
        assert sum(c*v[j] for j,c in E[i].items())==e[i]
    for i,j,g in zip(idx,idx[1:],G):rows.append(add((1,E[j]),(-g,E[i])))
    assert len(rows)==98 and max(map(ht,rows[58:]))<=478
    assert max(map(ht,rows[58:60]))<=300
    link=add((1,unit('B')),(-m,D),(-500*m,E[72]))
    assert ht(link)==50000 and set(link).isdisjoint(S)
    rows.append(link)
    key={name:i for i,name in enumerate(v)}
    assert all(sum(v[i]*c for i,c in row.items())==0 for row in rows)
    assert rank([{key[i]:c for i,c in row.items()} for row in rows])==99
    H=[tier(n,t)[0] for t in range(1,n-1)]
    assert all(x<=y for x,y in zip(sorted(map(ht,rows)),H[::-1]))
    for q in range(2,n):
        h=H[n-q-1]
        if q in (99,100):
            assert h>=102 and gcd(q,n)==1 and base['left' if q==99 else 'B']%q==0
        elif q==36 or 51<=q<=72:
            assert e[q]%q==0 and off[q]==0 and max(map(ht,rows[:58+idx.index(q)]))<=h
        else:
            assert any(i%q==0 for i in J) and h>=2
    assert (n//12)*ht(link)<=b*((2*n+1)*n*m-1)
    # All allowed relations must also annihilate the base vector.
    margin={i:Q(1,5) if 51<=i<=72 else Q(1,n*m) for i in I}
    assert all(fold(v[i]*u)>=margin[i]+Q(1,n) for i in I)
    cap={i:b*(int(1/margin[i])-1) for i in I}
    cost=sum(cap[i]*pert[i] for i in I)
    assert 10*cost<T
    assert base['B']%n and all(base[i]%n==0 for i in I)
    good=[]
    for l in range(-100,101):
        t=u+Q(l,n*T)
        bad=hits(t)
        expected=({'B'} if not l else set())|({'left'} if 4*l%n in [n-1,n-2] else set())
        expected.update('s'+str(z) for z in Z if l%n in [z%n,(2*z)%n])
        assert bad==expected
        if not bad:
            if 0<=l<n: good.append(l)
            assert min(fold(w*t) for w in v.values())>Q(1,n)
    assert min(min(z,n-z) for z in good)==13
    print("HARD 101 T",T)
    print("rows",len(v),"C",len(I),"left",1,"right",24,"odd",sum(w%2 for w in v.values()))
    print("rank",len(rows),"link",ht(link),"H1,H41,H42,H50,H65,H99",*(H[i-1] for i in (1,41,42,50,65,99)))
    print("cost/T <",1,"/10","safe labels",len(good),"out of",n)
    print("first safe +/-13, all +/-1..12 blocked. B divisible by 2..202.")
    for l in [13,-13]:
        t=u+Q(l,n*T)
        print("sign",l,"min",min(fold(w*t) for w in v.values()))
hard()

def local_checks():
    pairs=0
    for P,b in [(2,6),(5,9),(11,8),(29,7)]:
        T=[P-abs(i) for i in range(-P+1,P)]
        power=[1]
        for _ in range(b):
            tmp=[0]*(len(power)+len(T)-1)
            for i,a in enumerate(power):
                for j,c in enumerate(T):
                    tmp[i+j]+=a*c
            power=tmp
        assert sum(power)==P**(2*b)
        for j in range(-P+1,P):
            assert b*power[b*(P-1)+j]>=T[j+P-1]*P**(2*b-2)
            pairs+=1
    print("kernel comparisons",pairs)
    cnt=0
    for N,a,gamma in [(12,Q(1,11),Q(1,11)),(12,Q(17,72),Q(1,11)),
                       (25,Q(3,25)-Q(1,101),Q(1,24)),(101,Q(1,100),Q(1,100))]:
        assert Q(1,N)<gamma<=a<3*Q(1,N)
        for d in [1,2,3,4,5,6,7,8,11,12,13,24,25,26,50,51,101,103]:
            count=sum(fold(a-Q(i,d))<gamma for i in range(d))
            assert count==sum(d*(a-gamma)<i<d*(a+gamma) for i in range(d))
            assert Q(count,d)<a+gamma
            if d*(a+gamma)<=1:assert not count
            if d>1:
                for x in [0,Q(1,6),Q(1,13),Q(1,N),Q(-1,N)]:
                    assert sum(fold(x+Q(i,d))<Q(1,6) for i in range(d))<=(d+2)//3<=d//2
            cnt+=1
    print("open-arc comparisons",cnt)

def multiples():
    # Directly count n in a periodic sequence, including the enormous scales.
    for N,r,alpha in [(12,1,Q(1,991)),(20,2,Q(2,5)),(29,7,Q(102,1019)),(101,25,Q(1,997))]:
        theta=Q(1,N)
        a=Q(1,N-1)
        D,d=a+theta,a-theta
        sig=1-2*r*D
        assert sig>0
        Q0=-(-8*r//sig)
        R=2*N*(N-1)**2
        assert R>=2*theta/(d*d)
        # Pick a rational Dirichlet approximation by checking the first Q0 denominators.
        q=next(i for i in range(1,Q0+1) if fold(i*alpha)<=Q(1,Q0))
        p=round(q*alpha)
        assert gcd(p,q)==1
        eps=abs(q*alpha-p)
        tab=[0]
        for n in range(1,alpha.denominator+1):
            tab.append(tab[-1]+(d<fold(n*alpha)<D))
        skipped=0
        for i in range(r+1):
            M=Q0*(Q0+1)*R**i
            assert M%2==0 and Q(4*r,Q0)<=sig/2
            j,k=divmod(M,alpha.denominator)
            count=j*tab[-1]+tab[k]
            if q*d<M*eps<2*theta/d:skipped+=1
            else:assert Q(count,M)<=2*D+Q(4,Q0)
        assert skipped<=1
        print("scales N",N,"row phase",alpha,"checked",r+1,"exceptional",skipped)

local_checks()
multiples()
print("TEST OK")
