import sys
import sys, ast, time
from math import gcd
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import pf
lines=[l for l in open('/tmp/g3/PT019-Q040-A02/sample7.out') if l.startswith('u=')]
ks=range(int(sys.argv[1]),int(sys.argv[2])+1)
for key in ks:
    t=time.time(); ln=lines[key-1]
    Hb=ast.literal_eval(ln.split('HNF=')[1].split(' key=')[0]); A=[(Hb[0][k],Hb[1][k]) for k in range(6)]
    L=max(abs(a)+abs(b) for a,b in A); X=21*L; mem=miss=0; ms=[]
    for s in range(-X,X+1):
        for p in range(-(X-abs(s)),X-abs(s)+1):
            if gcd(s,p)!=1: continue
            u=[a*s+b*p for a,b in A]
            if u[0]<=0 or any(u[k]>=u[k+1] for k in range(5)): continue
            mem+=1
            if pf(u) is None: miss+=1; ms.append(u)
    print('KEY',key,'L',L,'members',mem,'pairmiss',miss,ms[:5],round(time.time()-t,1),flush=True)
