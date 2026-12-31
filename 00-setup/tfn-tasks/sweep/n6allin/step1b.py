import numpy as np, collections
from fractions import Fraction as F
z=np.load('step1.npz'); T,least,besta,strict=z['T'],z['least'],z['besta'],z['strict']
N=6
def safe_intervals(vs):
    # exact safe set in [0,1/2]: ||t v||>=1/6 for all v; return list of closed intervals
    ints=[(F(0),F(1,2))]
    for v in vs:
        # unsafe open: |t - k/v| < 1/(6v)
        new=[]
        for (lo,hi) in ints:
            pieces=[(lo,hi)]
            for k in range(0,v+1):
                c=F(k,v); w=F(1,6*v); a,b=c-w,c+w
                nxt=[]
                for (x,y) in pieces:
                    if b<=x or a>=y: nxt.append((x,y)); continue
                    if x<=a: nxt.append((x,a))
                    if b<=y: nxt.append((b,y))
                pieces=nxt
            new+=pieces
        ints=new
    return ints
out=open('step1-report.txt','w')
def P(*a):
    s=' '.join(map(str,a)); print(s); out.write(s+'\n')
P('N=6 primitive non-decreasing 5-tuples, max<=40:',len(T))
h=collections.Counter(least.tolist()); P('least-denominator histogram:',sorted(h.items()))
P('max least d =',least.max())
for thr in (18,30):
    idx=np.nonzero(least>thr)[0]; P('tables with least d >',thr,':',len(idx))
    if len(idx)<=200:
        for i in idx: P('  ',tuple(T[i].tolist()),'t=%d/%d'%(besta[i],least[i]))
# isolated-only
iso=[]
for i in np.nonzero(strict==0)[0]:
    vs=tuple(T[i].tolist()); I=safe_intervals(vs)
    pos=[x for x in I if x[1]>x[0]]
    P('no strict with d<=80:',vs,'safe set in [0,1/2]:',[(str(a),str(b)) for a,b in I],'has interior:',bool(pos))
    if not pos: iso.append(vs)
P('tables with ONLY isolated (equality) safe points:',iso)
# which tables need equality at least denominator
eqonly=(strict>least).sum(); P('tables whose least-denominator pass needs equality (strict needs larger d):',int(eqonly))
