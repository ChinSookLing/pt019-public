# A03 Hesper independent exact checks for PT-019 KEY-5 (fractions only; not derived from audit.py)
from fractions import Fraction as F
from math import comb, floor, ceil
def dist(x): x=x-floor(x); return min(x,1-x)
def D3(V,t):
    N=len(V)+1; a,d=t.numerator,t.denominator
    assert 0<a<d
    return all(N*min((a*w)%d,(-a*w)%d)>=d for w in V)
def comps(C,thr,lo=F(0),hi=F(1)):
    """closed components of {t in [lo,hi]: ||wt||>=thr all w in C}; endpoints 0,1 are forbidden"""
    iv=[]
    for w in C:
        h0=floor(lo*w-thr)-1; h1=ceil(hi*w+thr)+1
        for h in range(max(h0,0),h1+1):
            a,b=F(h)-thr,F(h)+thr; a/=w;b/=w
            if b>lo and a<hi: iv.append((a,b))
    iv.sort(); out=[]; cur=lo  # cur = start of possible safe region
    end=None
    # sweep union of open intervals
    merged=[]
    for a,b in iv:
        if merged and a<merged[-1][1]: merged[-1][1]=max(merged[-1][1],b)
        else: merged.append([a,b])
    pos=lo; res=[]
    for a,b in merged:
        if a>=pos and not (a==pos and pos==lo and lo==0): 
            if pos<=a: res.append((pos,a))
        pos=max(pos,b)
    if pos<=hi and hi!=1: res.append((pos,hi))
    # remove point at t=0 artefact
    res=[r for r in res if not (r[0]==0)]
    return res
def laps(C,x): return tuple(floor(w*x) for w in C)
def relaxed(C,x,th):
    p=laps(C,x)
    L=max((pw+th)/w for pw,w in zip(p,C)); R=min((pw+1-th)/w for pw,w in zip(p,C))
    return L,R
def sealed(b,L,R,th):
    h=floor(b*L+F(1,2))
    for hh in (h-1,h,h+1):
        if hh-th<b*L and b*R<hh+th: return True
    return False
out=[]
def P(*a): s=' '.join(str(x) for x in a); print(s); out.append(s)

# ---- 1. §3.2 example
V=[11,14,15,16,17,18]; N=7; m=6; th=F(1,N); be=F(1,m)
C=[w for w in V if w!=11]; x=F(1,84)
P("3.2 child x=1/84 on C_11 passes beta:", all(dist(w*x)>=be for w in C), "laps", laps(C,x))
L,R=relaxed(C,x,th); P("3.2 relaxed J =",L,R, "expect 1/98,1/21:", (L,R)==(F(1,98),F(1,21)))
P("3.2 11*L<theta (L fails):", dist(11*L)<th, " t=(0+theta)/11 =",th/11, "<=R:", th/11<=R)
t=F(1,77); P("3.2 t=1/77 D3:",D3(V,t)," min residue:",min(min((w)%77,(-w)%77) for w in V))

# ---- benchmark table
bench=[ ([1,3,4,5,9],1,F(21,25),F(5,6)),
 ([1,4,5,6,7,11],6,F(13,42),F(15,49)),
 ([1,2,3,4,5,7,12],1,F(43,49),F(7,8)),
 ([1,3,4,5,7,11,12],1,F(43,49),F(7,8)),
 ([1,3,4,5,7,11,18],1,F(43,49),F(7,8)),
 ([1,4,5,6,7,11,13],1,F(43,49),F(7,8)),
 ([2,6,7,8,10,13,14],2,F(1,42),F(1,16)),
 ([1,2,3,4],4,F(1,4),F(1,5)),
 ([2,7,10,12,13,16],16,F(37,42),F(99,112)),
 ([2,6,8,10,13,280],280,F(7,12),F(1121,1960)),
 ([1,27720,55440,271657,271703],271703,F(27721,138600),F(325999,1629942)),
 ([3,5,12,16],16,F(9,20),F(9,20))]
for i,(V,b,x,t) in enumerate(bench,1):
    N=len(V)+1; m=N-1; C=list(V); C.remove(b)
    cx=all(dist(w*x)>=F(1,m) for w in C)
    same=laps(C,x)==laps(C,t)
    L,R=relaxed(C,x,F(1,N)); inJ=L<=t<=R
    P(f"bench{i} V={V} b={b}: child x passes 1/m on C_b={cx}; same laps x,t={same}; t in relaxed J={inJ}; full-table D3(t)={D3(V,t)}")

# ---- row 13, N=30038
m=30037; N=m+1; A,E=60072,60060
V=[w for w in range(1,m+1) if w not in (30036,30030)]+[A,E]
assert len(V)==N-1
P("row13 len V =",len(V),"; 1/N D3:",D3(V,F(1,N)), "; (m-1)/m^2<1/N:",F(m-1,m*m)<F(1,N))
C=V[1:]  # delete 1
cs=comps(C,F(1,m),F(0),F(1,N))
a=F(1,2*m); x=F(m-1,m*m)
exp=[(a,a),(F(m+1,m*A),F(m-1,m*E)),(F(m+1,m*E),x)]
P("row13 components of S_m(C_1) in [0,1/N]:",len(cs), cs==exp)
for c in cs: P("   comp",c)
for c in cs:
    L,R=relaxed(C,c[0],F(1,N)); P("   relaxed",(L,R),"sealed by 1:",sealed(1,L,R,F(1,N)), "R<1/N:",R<F(1,N), "R==1/N:",R==F(1,N))
x13=F(30036,902221369); P("row13 table child x =",x13,"in a component:",any(c[0]<=x13<=c[1] for c in cs), "; laps same as 1/N:", laps(C,x13)==laps(C,F(1,N)))

# ---- 4.2 slow-list counts
tab={5:(60,1770),6:(50,19600),7:(39,82251),8:(33,237336),9:(28,376740),10:(25,480700),11:(23,490314),12:(22,497420),13:(21,352716),14:(20,167960)}
ok=True; tot=0
for n,(L,c) in tab.items():
    cc=comb(L,n-3); tot+=cc
    if cc!=c: ok=False; P("  MISMATCH",n,L,cc,c)
P("4.2 C(L_N,N-3) all match:",ok,"total",tot,"(paper 2706807)",tot==2706807)
P("4.2 row sums: 2-ceiling tables",sum([7313,14336,12871,17515,26221,31859,38763,55510,45916,34126]),
  "fastest",sum([7313,14304,12844,17420,26139,31845,38747,55439,45896,34010]),"switch",sum([0,32,27,95,82,14,16,71,20,116]))

# ---- (5.4) capacity: candidate family + greedy stabbing
def cands(b,C,N):
    m=N-1; th=F(1,N); be=F(1,m); S=set()
    for u in C:
        for v in C:
            for p in range(u):
                lb=(p+be)/u; rb=(p+1-be)/u
                qlo=max(0,ceil(v*lb-1+be)); qhi=min(v-1,floor(v*rb-be))
                for q in range(qlo,qhi+1):
                    l=(p+th)/u; r=(q+1-th)/v
                    if not (0<l<=r<1): continue
                    if max(lb,(q+be)/v)>min(rb,(q+1-be)/v): continue
                    if sealed(b,l,r,th): S.add((l,r))
    return S
def kappa(S):
    k=0; last=None
    for l,r in sorted(S,key=lambda z:z[1]):
        if last is None or l>last: k+=1; last=r
    return k
def demand(b,V):
    N=len(V)+1; C=list(V); C.remove(b); return C,comps(C,F(1,N-1))
for V,b,exp in [([1,3,4,5,9],1,(4,2)),([11,14,15,16,17,18],11,(10,10)),([11,14,15,16,17,18],14,(10,10)),
                ([1,4,5,6,7,11],6,(4,2)),([2,6,7,8,10,13,14],2,(6,4)),([1,2,3,4],4,(2,0)),([2,7,10,12,13,16],16,(8,0)),([3,5,12,16],16,(4,0)),([2,6,8,10,13,280],280,(6,0))]:
    N=len(V)+1; C,cs=demand(b,V); S=cands(b,C,N)
    nseal=sum(sealed(b,*relaxed(C,c[0],F(1,N)),F(1,N)) for c in cs)
    P(f"5.4 V={V} b={b}: demand D_b={len(cs)} |P_b|={len(S)} kappa={kappa(S)} (paper {exp[0]}/{exp[1]}) match={ (len(cs),kappa(S))==exp }; actually sealed old segs={nseal}/{len(cs)}")
V=[11,14,15,16,17,18]; N=7
S=cands(11,[w for w in V if w!=11],N)|cands(14,[w for w in V if w!=14],N)
P("5.4 joint H={11,14}: kappa(union) =",kappa(S),"(paper 18); demand 20 > 18:",20>kappa(S))
open('/workspace/work/sweep/key5/hv/hv.out','w').write('\n'.join(out)+'\n')
