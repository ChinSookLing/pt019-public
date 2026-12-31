"""PT-019 Q289. Exact checks on one constructed 60-person input
and one prime example. Standard library. This is not a search over inputs."""
from fractions import Fraction
from math import gcd, lcm

def gap(vs, a, d):
    return min(min(v*a % d, (-v*a) % d) for v in vs)

def make_case(s):
    Q = 4**s
    L = Q//4
    n,m = Q-4, Q//2-2
    B = lcm(*(i for i in range(1,2*n+1) if i%L))
    T = n*B
    omit = {3,5,9,15,21,27} if s==3 else {3,9,15,21,27,33}
    offsets = ({0,L//2,-L//2,3*L//2} | set(range(1,2*L,2))
               | {-i for i in range(1,2*L-2,2) if i not in omit})
    V = list(range(1,m+1)) + [T+c for c in sorted(offsets)]
    return Q,L,n,m,T,offsets,V

def signed_pairs(vs,x,T,m):
    if x<=m:
        if x<=m//2:
            candidates=[(x+w,-w) for w in range(1,m-x+1) if w!=x]
        else:
            candidates=[(w,x-w) for w in range(1,(x+1)//2)]
    else:
        candidates=[(y,x-y) for y in vs if y>m and 0<abs(x-y)<=m]
    pairs=[]
    used={x}
    for a,b in candidates:
        assert abs(a)!=abs(b) and a+b==x
        if abs(a) in used or abs(b) in used:
            continue
        pairs.append((a,b))
        used.update([abs(a),abs(b)])
    return pairs

def check_60():
    q,L,n,m,T,C,V=make_case(3)
    assert len(V)==len(set(V))==n-1 and len(C)==m-1
    assert min(V)==1 and T%q==q//2 and T%m==0
    assert [j for j in range(1,2*n+1) if T%j]==[q]
    assert [v for v in V if v%n==0]==[T]
    assert [p for p in range(1,n+1) if T%(n*p)]==[L,2*L,3*L]
    for c in range(2,n):
        B=min(v for v in V if v%c==0)
        assert any((v%c==0 and v>(n-1)*B) or
                   (v%c!=0 and c*v>(n-c)*B) for v in V)
    for p in range(1,n+1):
        for k in range(p):
            assert gap(V,n*k+1,n*p)<p
    den=n*T
    jhit=[j for j in range(n) if gap(V,j*T+1,den)>=T]
    assert not jhit
    print('n',n,'T',T,'old p,k cells rejected',n*(n+1)//2,'j hits',jhit)
    assert all(gap(V,j,q)==j%2 for j in range(q))
    for j in range(1,q,2):
        assert {j*v%q for v in V} >= {1,q-1}
    print('local-peak orbit',q,'points, alternating heights 0 and 1/'+str(q))
    h=(n-1).bit_length()
    K=9 # 9 < 60/(2*pi) < 10
    for v in V:
        pairs=signed_pairs(V,v,T,m)
        for k in range(1,K+1):
            weights={}
            todo=k
            for a,b in pairs:
                if not todo: break
                r=min(h,todo)
                for term in (a,b):
                    assert abs(term) in V and abs(term)!=v and abs(term) not in weights
                    weights[abs(term)]=r if term>0 else -r
                todo-=r
            assert todo==0 and max(map(abs,weights.values()))<=h
            assert sum(weights.values())%2==0
            assert sum(a*b for a,b in weights.items())==k*v
    print('signed representations',len(V)*K,'h',h)
    ans=[z for z in range(n) if gap(V,T+z,den)>=T]
    assert 3 in ans and gap(V,T+3,den)==T+3
    print('safe z among 0..n-1',ans,'strict witness gap numerator above T',3)
    for c in C:
        bad={z for z in range(n) if gap([T+c],T+z,den)<T}
        assert len(bad) <= (1 if c==0 else 2)
    assert 2*sum(abs(v if v<=m else v-T) for v in V)<T
    # Encode product P=prod(1-X^v) as sums indexed by (coefficient of T, offset).
    # The checked width bound makes this index injective on all subset sums.
    def energy(vs):
        a={(0,0):1}
        for v in vs:
            x,y=(0,v) if v<=m else (1,v-T)
            b=a.copy()
            for (i,j),z in a.items():
                b[i+x,j+y]=b.get((i+x,j+y),0)-z
            a={key:val for key,val in b.items() if val}
        return sum(z*z for z in a.values())
    A=energy(V)
    B=sum(energy(V[:i]+V[i+1:]) for i in range(n-1))
    ratio=4*Fraction(B,A)-(n-2)
    assert (A,B)==(16669798068,1844056443722)
    assert ratio>375
    print('A',A,'sum A_i',B,'n+2D/Z',ratio,'>375')

def check_prime():
    n=61
    T=n*1000
    V=list(range(1,31))+[T+i for i in range(30)]
    coeff=[(0,i) for i in range(1,31)]+[(1,i) for i in range(30)]
    assert all(a*T+c==v and abs(c)*(n-1)<=T for v,(a,c) in zip(V,coeff))
    x=next(x for x in range(n) if all(gcd(x*v+a,n)==1 for v,(a,c) in zip(V,coeff)))
    good=[k for k in range(1,n) if gap(V,k*(x*T+1),n*T)>=T]
    assert good
    assert all(sum(gap([v],k*(x*T+1),n*T)<T for k in range(1,n))<=int(c!=0)
               for v,(a,c) in zip(V,coeff))
    print('prime n',n,'x',x,'safe k count',len(good))

if __name__=='__main__':
    check_60()
    check_prime()
    print('Q289 TEST PASS')
