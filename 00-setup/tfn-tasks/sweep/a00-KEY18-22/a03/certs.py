import csv, json
from fractions import Fraction as F
from math import floor
EX='/workspace/work/sweep/key18-22/a00/ex'
CFG={18:(8,[[1,2,3,4,5,6,7],[1,2,3,4,5,7,12],[1,4,5,6,7,11,13]],367),19:(9,[[1,2,3,4,5,6,7,8]],383),20:(10,[[1,2,3,4,5,6,7,8,9]],269)}
out={}
for k,(N,T,p) in CFG.items():
    rows=list(csv.DictReader(open(f'{EX}/{k}/intervals.csv')))
    seen={}; ok=0; minlen={}
    for r in rows:
        t=int(r['template']); mask=int(r['mask']); A,B,M=int(r['A']),int(r['B']),int(r['M'])
        D=T[t-1]
        assert 0<A<B<M
        e=[0]+[(mask>>(i-1))&1 for i in range(1,len(D))]
        # independent check by exact rationals: every row safe on whole [A/M,B/M] (same integer part, distance>=1/N at both ends)
        for d,ei in zip(D,e):
            a=F(d*A,M)+F(ei,2); b=F(d*B,M)+F(ei,2); z=floor(a)
            assert floor(b-F(1,10**12))<=z+1
            assert a-z>=F(1,N) and z+1-b>=F(1,N), (k,t,mask)
        L=F(B-A,M); minlen[t]=min(minlen.get(t,1),L)
        seen.setdefault(t,set()).add(mask); ok+=1
    full=all(seen[t]==set(range(1,2**(len(T[t-1])-1))) for t in seen)
    out[k]=dict(rows=ok,all_masks_present=full,minlen={t:str(v) for t,v in minlen.items()},min_ge_1_over_p_first={t:v>=F(1,p) for t,v in minlen.items()})
print(json.dumps(out))
