"""Read only the original matrices (and declared comparison results) via a return hook.
Recalculate bounds, pivots and all height/rank checks with exact arithmetic."""
import csv, io, sys, runpy, contextlib
from fractions import Fraction as F
from pathlib import Path
if not __debug__: raise RuntimeError("require assertions")
src=Path(sys.argv[1]).resolve()
out=Path(sys.argv[2])
samples=[]
def capture(frame,event,arg):
    f=frame.f_code
    if event=='return' and f.co_name in ('example','hard') and f.co_filename==str(src):
        samples.append((f.co_name,frame.f_locals.copy()))
sys.setprofile(capture)
try:
    with contextlib.redirect_stdout(io.StringIO()):
        runpy.run_path(str(src))
finally:
    sys.setprofile(None)
assert [s['n'] for _,s in samples]==[29,37,53,101,197,101]

def floorroot(x,r):
    # Integer Newton method starting strictly above the positive r-th root.
    b=1 << ((x.bit_length()+r-1)//r)
    while True:
        z=((r-1)*b+x//b**(r-1))//r
        if z>=b:
            assert b**r<=x<(b+1)**r
            return b
        b=z

def height(n,s):
    m=n-1
    a=n*(n-s)
    p=1+floorroot((3*m*a*a)//(16*s*s),2)
    choices=[(2*p-1,0,p)]
    for l in range(2,2*m.bit_length()+2):
        r=2*(l-1)
        x=m*l*a**r
        p=max(2,1+floorroot(x//(2*s)**r,r))
        if p<=n*n:
            assert (2*(p-1)*s)**r<=x<(2*p*s)**r
            choices.append((l*(p-1),l,p))
    return min(choices)

def label(i):
    return 'C'+str(i) if type(i) is int else str(i)
def height_row(a):
    return max(abs(c) for c in a.values())
def fold(x):
    return min(x%1,(-x)%1)

with (out/'pivots101.csv').open('w',newline='') as p, (out/'tiers.csv').open('w',newline='') as t:
    pw=csv.writer(p,lineterminator='\n')
    tw=csv.writer(t,lineterminator='\n')
    pw.writerow(('row','group','height','pivot','before_normalizing','sparse_terms'))
    tw.writerow(('family','N','s','min_height','b_0_means_TREE','P','rank_required','rank_from_rows','height_needed'))
    for kind,sample in samples:
        n=sample['n']; m=n-1
        v=sample['v']; rows=sample['rows']; end=28 if kind=='hard' else sample['r']
        cols=[i for i in v if i!=end]+[end]
        assert len(v)==m and len(rows)==m-1
        basis={}
        for i,a in enumerate(rows,1):
            assert sum(v[k]*w for k,w in a.items())==0
            y={k:F(w) for k,w in a.items() if w}
            for old,vec in basis.items():
                if old not in y: continue
                coeff=y[old]
                for k,w in vec.items():
                    y[k]=y.get(k,0)-coeff*w
                    if y[k]==0: del y[k]
            assert y
            new=next(x for x in cols if x in y)
            assert new not in basis and new!=end
            divisor=y[new]
            basis[new]={k:c/divisor for k,c in y.items()}
            if kind=='hard':
                group='base' if i<=32 else 'B_S' if i<=58 else 'chain' if i<=98 else 'link'
                pw.writerow((i,group,height_row(a),label(new),str(divisor),' '.join(f'{label(k)}={w}' for k,w in a.items() if w)))
        assert len(basis)==n-2
        H=[]
        heights=sorted(map(height_row,rows))
        for s in range(1,m):
            h,l,p=height(n,s)
            H.append(h)
            k=sum(x<=h for x in heights)
            assert k>=m-s and h==sample['H'][s-1]
            tw.writerow((kind,n,s,h,l,p,m-s,k,heights[m-s-1]))
        print(kind,n,'independent',len(basis),'levels',len(H),'free',label(end))
        if kind=='hard':
            assert (H[0],H[64],H[49])==(57444,300,556)
            for lo,hi in [(0,32),(32,58),(58,60),(58,98),(98,99)]:
                print('rows',lo+1,hi,'max height',max(map(height_row,rows[lo:hi])))
            T=sample['T']
            assert T%100==0 and all(T%q==0 for q in range(2,203))
            u=F(1,2)+F(1,100*T)
            scores={j:min(fold(w*(u+F(j,n*T))) for w in v.values()) for j in range(-100,101)}
            assert all(scores[e*13]==F(1,50) for e in (-1,1))
            assert sum(scores[j]>F(1,n) for j in range(101))==62
            assert all(scores[j]<F(1,n) for j in range(-12,13))
            print('H1 H65 H50',H[0],H[64],H[49],'safe',62,'first +/-13',scores[13])
print('BENCH TEST OK')
