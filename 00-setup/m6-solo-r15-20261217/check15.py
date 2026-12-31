"""Independent integer receipt checker. Does not import constructions."""
from pathlib import Path
import json, math

def main():
    items=json.loads(Path('receipts.json').read_text(encoding='utf-8'))
    assert len(items)==9 and len({r['tag'] for r in items})==9
    equal=0
    for r in items:
        n,V,a,d=r['N'],r['V'],r['a'],r['D']
        assert n==len(V)+1 and 0<a<d and math.gcd(a,d)==1
        assert all(isinstance(v,int) and v!=0 for v in V)
        remainders=[v*a%d for v in V]
        assert all(d<=n*e<=(n-1)*d for e in remainders)
        assert [min(e,d-e) for e in remainders]==r['folds']
        eq=any(n*e in (d,(n-1)*d) for e in remainders)
        equal+=int(eq)
        assert all(any(v%i==0 for v in V) for i in range(2,n+1))
        assert all(any(v%i==0 for v in V[:-3]) for i in range(2,n-2))
        Y=[v for v in V if all(w%(n*v)!=0 for w in V)]
        x,y,W=V[-3:]
        assert Y==[x,y,W] and all(n*v!=W and 2*n*v!=W for v in V)
        assert W*(y-x)<=x*y and (3*n-2)*x*y<2*W*(x+y)<4*(n-1)*x*y
        if 'P' in r:
            P=r['P']
            # t - s is an integer multiple of 1/P. Check votes by counting
            # points on a translated orbit, not by the main prefix formula.
            A=2*n*n+1; D=n*W
            assert (P*(a*D-A*d))%(d*D)==0
            votes=0
            for v in V:
                z=P//math.gcd(P,v)
                # count integers m with -z/N < v*A*z/D + m < z/N
                top=z*W-v*A*z
                bottom=-z*W-v*A*z
                votes+=(P//z)*((top-1)//D-bottom//D)
            assert votes==r['c']<P
            assert 0<=r['steps']<=(P-1).bit_length()
        print(r['tag'],'N',n,'equality',int(eq))
    print('checked',len(items),'with equality',equal)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    main()
