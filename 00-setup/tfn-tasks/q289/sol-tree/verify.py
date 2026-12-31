"""PT-019 Q289. Deterministic integer and rational verification.
No solver or third-party package is needed. Run without Python -O."""
from fractions import Fraction as Q
from math import gcd, lcm
from itertools import combinations
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O")
N = 20
T = 106858629141264000
V = list(range(1,11)) + [k*T for k in range(1,9)] + [T+1]
d = len(V)
edges = list(combinations(range(d),2))
theta = Q(1,N)
assert d==19 and len(edges)==171 and T==20*lcm(*range(1,41))
def ab(x,y):
    g=gcd(x,y)
    return x//g, y//g

def H(x):
    k=x.numerator//x.denominator
    return (2*k+1)*x-k*(k+1)

def overlap(x,y,s):
    a,b=ab(x,y)
    return (H((a+b)*s)-H(abs(a-b)*s))/(a*b)

def peak(v,n):
    return max(Q((k-1)//n,k) for k in
               (sum(ab(x,y)) for x,y in combinations(v,2)))

def candidates(v,n):
    # Only the difference breakpoints can be internal.
    l,r=peak(v,n),Q(1,n)
    ans={l,r}
    for x,y in combinations(v,2):
        a,b=ab(x,y)
        for m in (a+b,abs(a-b)):
            if m==0: continue
            assert (r-l)*m<=1
            k=(l*m).__floor__()+1
            if l<Q(k,m)<r:
                assert m==abs(a-b)
                ans.add(Q(k,m))
    return sorted(ans)

def mst(v,s):
    # Prim, independent of the proposed Kruskal calculation
    reached={0}
    total=Q(0)
    selected=[]
    while len(reached)<len(v):
        w,i,j=max((overlap(v[i],v[j],s),i,j)
                  for i in reached for j in range(len(v)) if j not in reached)
        reached.add(j)
        total+=w
        selected.append((i,j))
    return 2*len(v)*s-total,selected

def check_sol():
    small=Q(9,40)
    assert peak([1,2,3],4)==Q(1,5)
    assert overlap(1,2,small)==small and overlap(2,3,small)==Q(23,120)
    assert 6*small-overlap(1,2,small)-overlap(2,3,small)==Q(14,15)
    print("N=4 specified tree U", Q(14,15))
    S=max(sum(ab(V[i],V[j])) for i,j in edges)
    assert S==9*T+1 and S%20==1
    assert beta==theta-Q(1,N*S)==Q(48086383113568800,961727662271376001)
    assert candidates(V,N)==[beta,theta]
    expected=[Q(1296356262066260092205990866235966401,
                 1027688995975517628551939506766400010),
              Q(4717808476586805641,3740052019944240035)]
    for x,y in zip((beta,theta),expected):
        u,_=mst(V,x)
        assert u==y and u>1
        print("N=20 endpoint",x,"U",u)
    for size,w in [(10,Q(737,105)),(8,Q(562,105))]:
        V0=list(range(1,size+1))
        u,e=mst(V0,theta)
        assert 2*size-u/theta==w
        assert sorted(max(ab(i+1,j+1)) for i,j in e)==(
            [2]*(size//2)+[3]*(2 if size==10 else 1)+[5,7])
        print("internal size",size,"tree slope",w)
    assert Q(897,35*25)-Q(8,625)==1+Q(54,4375)
    assert Q(54,4375)-Q(45,T)>0
    assert Q(897,35)*Q(39,1000)==Q(34983,35000)
    assert mst(V,Q(1,25))[0]>1 and mst(V,Q(39,1000))[0]<1
    for k in (39506,39507):
        s=Q(k,10**6)
        f=Q(897,35)*s-8*s*s
        assert (f+Q(45,T)<1 if k==39506 else f-Q(45,T)>1)
    print("U<1 at 0.039506 and U>1 throughout [0.039507,0.05]")

def phi(q):
    return sum(gcd(a,q)==1 for a in range(1,q+1))
def check_blocks():
    assert all(T%(20*i)==0 for i in range(1,11))
    assert gcd(T,T+1)==1 and T%20==0
    low,high=(1-Q(2,N)*sum(Q(phi(q),q) for q in range(1,r+1))
              for r in (10,8))
    assert (low,high)==(Q(793,2100),Q(339,700))
    lower=high*(low-Q(1,10))
    assert lower==Q(65879,490000)
    print("low and high survival",low,high,"full survival >=",lower)
    assert all(min(x*(T+1)%(N*T),-x*(T+1)%(N*T))>=T for x in V)
    print("direct witness (T+1)/(20T) OK")

def signature(mask):
    return (1,)+tuple((mask>>i)&1 for i in range(d))+tuple(
            (mask>>i)&(mask>>j)&1 for i,j in edges)

def moments(dist):
    result=[Q(0)]*(1+d+len(edges))
    for mask,weight in dist.items():
        for i,bit in enumerate(signature(mask)):
            if bit: result[i]+=weight
    return result

def read_certificate():
    dist={}
    for line in Path(__file__).with_name("masks.txt").read_text().splitlines():
        if not line or line.startswith("#"): continue
        a,b=line.split()
        k=int(a)
        assert 0<k<1<<d and k not in dist and Q(b)>0
        dist[k]=Q(b)
    assert len(dist)==342
    assert sum(dist.values())==1
    baseline=[Q(1)]+[Q(1,10)]*d
    for i,j in edges:
        if j<10:
            target=Q(gcd(i+1,j+1),10*(j+1))
        elif i>=10 and j<18:
            target=Q(gcd(i-9,j-9),10*(j-9))
        else:
            target=Q(1,100)
            a,b=ab(V[i],V[j])
            assert 10*a*b>=T
        baseline.append(target)
    assert moments(dist)==baseline
    keys=[1<<i for i in range(d)]+[(1<<i)|(1<<j) for i,j in edges]+[7]
    assert len(set(keys))==191
    assert min(dist[k] for k in keys)>=Q(1,10**7)
    assert 840*10**7 < T
    print("reference: 342 nonempty masks, all 191 moments exact")
    print("reserve min",min(dist[k] for k in keys),"robustness 840/T",Q(840,T))
    return dist,baseline

def corrected(dist,base,target):
    diff=[v-u for v,u in zip(target,base)]
    a,b=diff[1:1+d],dict(zip(edges,diff[1+d:]))
    triple=diff[0]-sum(a)+sum(b.values())
    out=dist.copy()
    out[7]+=triple
    for (i,j),x in b.items():
        out[(1<<i)|(1<<j)]+=x-(triple if j<3 else 0)
    for i in range(d):
        out[1<<i]+=a[i]-sum(x for e,x in b.items() if i in e)+(triple if i<3 else 0)
    assert min(out.values())>0 and moments(out)==target
    return out

def check_abstract():
    dist,base=read_certificate()
    for s in [beta,theta]:
        true=[Q(1)]+[2*s]*d+[overlap(V[i],V[j],s) for i,j in edges]
        assert max(abs(y-x) for x,y in zip(base,true))<Q(3,T)
        out=corrected(dist,base,true)
        print("abstract endpoint",s,"covered mass",sum(out.values()),"empty mask absent")
    # Bounds used in the simultaneous / unequal-threshold construction
    l=theta-beta
    assert 2*d*l < Q(1,4*T)
    assert 8*T*l<beta and l<Q(1,T+1)
    for i,j in combinations(range(10,19),2):
        a,b=ab(V[i],V[j])
        assert (a+b)*l<=theta and (a+b)%20 and (a-b)%20
    for i in range(10,18):
        for j in [*range(10),18]:
            assert 10*V[i]>=T*gcd(V[i],V[j])
    assert all(gcd(V[j],T+1)==1 for j in range(18))
    assert 11*(2*beta-Q(10,T))>1
    assert 18*(2*beta-Q(21,T+1))>1
    assert 3+Q(1,4)<4
    # Exact linear correction on each moment coordinate, without solving an LP
    for k in range(191):
        b=base.copy()
        b[k]+=Q(4,T)
        # coefficients of delta_0 / delta_i / delta_ij in the inverse
        diff=[v-u for v,u in zip(b,base)]
        du=diff[1:1+d]
        db=dict(zip(edges,diff[1+d:]))
        tr=diff[0]-sum(du)+sum(db.values())
        adjustments={7:tr}
        for (i,j),x in db.items():
            adjustments[(1<<i)|(1<<j)]=x-(tr if j<3 else 0)
        for i in range(d):
            adjustments[1<<i]=du[i]-sum(x for e,x in db.items() if i in e)+(tr if i<3 else 0)
        nz={i:z for i,z in adjustments.items() if z}
        assert moments(nz)==diff
    print("slab bounds and all 191 basis corrections OK")
    print("The continuum argument is in the report, not a finite grid test.")

if __name__=="__main__":
    beta=peak(V,N)
    check_sol()
    check_blocks()
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from area import verify_area
    verify_area(T)
    check_abstract()
    print("Q289 SOL TREE TEST PASS")
