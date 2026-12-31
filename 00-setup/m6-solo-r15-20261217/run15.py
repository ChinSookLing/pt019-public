"""Make deterministic examples and receipts, Python 3.10+. Offline."""
from fractions import Fraction as F
from math import gcd,lcm
import json
from gates15 import folded,order,product_step,structure,shifts,trial,safe,select15

def lift_family(n,b,scale=1):
    # H uses 3 through n-2-b inclusive. C divides all of H and W.
    L=lcm(*range(1,n+1))
    C=scale*n**3*L
    M=8*C*L
    x=9*M//8+1
    V=tuple(range(1,b+1))+tuple(M//j for j in range(n-2-b,2,-1))+(x,x+1,n*M)
    assert len(V)==n-1
    return V,C

def product_family(n,scale=1):
    b=n//2
    a=b-1
    L=lcm(*range(1,n+1))
    M=8*a*L*scale
    x=9*M//8+a
    X=tuple(sorted([a*k for k in range(2,n-2) if k!=b]+[b]))
    return X+(x,x+1,n*M),a*b

def demo16():
    M=720720
    return tuple(M//j for j in (16,15,14,13,12,10,8,7,6,5,4,3))+(791621,812692,11531520)

def release16():
    M=360360
    x=9*M//8
    return (1,)+tuple(M//j for j in range(13,2,-1))+(x,x+1,16*M)

def receipt(tag,V,t,**kw):
    if not safe(V,t): raise ArithmeticError(tag)
    if tag=="release13":
        assert select15(V) is None
    else:
        q=select15(V)
        assert q is not None and safe(V,q)
        U=tuple(v*(-31 if i%2 else 31) for i,v in enumerate(reversed(V)))
        assert select15(U)==q/31 and safe(U,q/31)
    a,d=t.as_integer_ratio()
    return dict(tag=tag,V=V,N=len(V)+1,a=a,D=d,
                folds=[folded(v,a,d) for v in V],**kw)

def check_tree(V):
    n=len(V)+1
    X=V[:-3]
    assert all(any(v%h==0 for v in X) for h in range(2,n-2))
    assert all(any(v%h==0 for v in V) for h in range(2,n+1))
    assert gcd(*V)==1
    if n>=15:
        _,s,_,B=structure(V)
        assert tuple(v for v in V if n*folded(v,s.numerator,s.denominator)<s.denominator)==B

def run():
    out=[]
    V=(3,5,6,12,21,24,35,2840,2841,27720)
    check_tree(V)
    t=product_step(V,15)
    assert t==F(20329,304920)
    print('N11  D=15  orders',*[order(v,15) for v in V],'  t=',t)
    out.append(receipt('15=3*5',V,t,base=15))
    V=demo16()
    check_tree(V)
    t,P,c,z=trial(V)
    assert t==F(57,20500480)
    out.append(receipt('R14-7-2N^2+1',V,t))
    out.append(receipt('R14-7-33*11',V,F(1,363)))
    print('R14-7',t,'min fold',min(out[-2]['folds']),'  1/363 min fold',min(out[-1]['folds']))
    V=release16()
    check_tree(V)
    _,s,H,B=structure(V)
    assert B==(1,) and trial(V)[:2]==(None,1)
    assert gcd(V[-1],*(v for v in H if v!=360360//13))==13
    t,c,z=shifts(V,s,13)
    assert (t,c,z)==(F(788537,10250240),4,4)
    print('Release N16 P=1 misses; P=13  c=',c,'t=',t,'steps=',z)
    out.append(receipt('release13',V,t,P=13,c=c,steps=z))
    ntest=0
    for n in range(10,151):
        for scale in (1,31):
            V,D=product_family(n,scale)
            check_tree(V)
            t=product_step(V,D)
            assert t and D>n and safe(V,t)
            ntest+=1
            if (n,scale)==(15,1): out.append(receipt('product15',V,t,base=D))
    print('product family',ntest,'certificates')
    counts=[0,0]; maxbits=0; maxsteps=0; maxslow=0; maxspeed=0
    for n in (*range(15,101),127,128,200):
        for b in (0,(n-1)//2-2):
            V,C=lift_family(n,b,scale=1 if n!=200 else 10**40+41)
            check_tree(V)
            t,P,c,z=trial(V)
            assert t and safe(V,t) and (c is None if not b else c<P) and P%C==0 and z<=(P-1).bit_length()
            counts[int(b>0)]+=1
            if b:
                maxbits=max(maxbits,P.bit_length()); maxsteps=max(maxsteps,z)
                maxslow=max(maxslow,b); maxspeed=max(maxspeed,len(str(V[-1])))
                assert gcd(*V[:-3])==1
            if (n,b) in ((15,0),(15,5),(16,5),(200,97)):
                out.append(receipt('shift'+str(n)+'-'+str(b),V,t,**(dict(P=P,c=c,steps=z) if b else {})))
    print('seed only',counts[0],'shift',counts[1],'max slow',maxslow,
          'max P bits',maxbits,'max splits',maxsteps,'max W digits',maxspeed)
    with open('receipts.json','w',encoding='utf-8') as f:
        json.dump(out,f,sort_keys=True,separators=(',',':'));f.write('\n')
    print('explicit receipts',len(out))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    run()
