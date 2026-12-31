# Fable RV-PRIVATE check item 2: theta-components of (R) list, conflict graph, star centre
from fractions import Fraction as F
from math import floor
V=(1,5,6,7,8,11,13,19,54); N=10; m=9; th=F(1,N); be=F(1,m)
pts=sorted({F(j*2+1,2*v) for v in V for j in range(v)}|{(j+th)/v for v in V for j in range(v+1)}|{(j+1-th)/v for v in V for j in range(v)}|{F(0),F(1)})
seen=set(); comps=[]
for a,b in zip(pts,pts[1:]):
    for x in (a,(a+b)/2):
        if 0<x<1 and all(min((v*x)%1,1-(v*x)%1)>=th for v in V):
            p=tuple(floor(v*x) for v in V)
            if p not in seen: seen.add(p); comps.append(p)
for p in comps:
    I=[((pi+th)/v,(pi+1-th)/v) for pi,v in zip(p,V)]; l=max(i[0] for i in I); r=min(i[1] for i in I)
    B=[((pi+be)/v,(pi+1-be)/v) for pi,v in zip(p,V)]
    E=[(V[i],V[j]) for i in range(len(V)) for j in range(len(V)) if i!=j and B[i][0]>B[j][1]]
    verts=set(V)
    centres=[c for c in V if all(c in e for e in E)]
    print('comp',[str(l),str(r)],'edges',E,'star centres',centres if E else 'no edges (beta ok)')
