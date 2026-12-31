from fractions import Fraction as F
from math import floor
V=(1,3,4,10);N=5;th=F(1,5);E=[2,5];O=[1,3]
def nm(x): x=x%1; return min(x,1-x)
# S components: ||2x||>=1/5 and ||5x||>=1/5 on [0,1]
grid=[F(i,4000) for i in range(4001)]
inS=lambda x: all(nm(e*x)>=th for e in E)
inH=lambda x: all(nm(e*x)>=F(1,3) for e in E)
def bl(x,eps): return any(abs(u*x-k)<2*th for u in O for k in range(floor(u*x)-1,floor(u*x)+3) if k%2==eps)
comps=[];cur=None
for x in grid:
    if inS(x):
        if cur is None: cur=[x,x,False,[]]
        cur[1]=x
        if inH(x): cur[2]=True
        if not(bl(x,0) and bl(x,1)): cur[3].append(x)
    elif cur: comps.append(cur);cur=None
if cur: comps.append(cur)
for c in comps: print("comp",c[0],c[1],"meetsH",c[2],"good x",(c[3][0],c[3][-1]) if c[3] else None)
# safe times of V directly
safe=[F(i,4000) for i in range(1,4000) if all(nm(v*F(i,4000))>=th for v in V)]
print("V safe t sample",safe[:3],safe[-3:],len(safe))
