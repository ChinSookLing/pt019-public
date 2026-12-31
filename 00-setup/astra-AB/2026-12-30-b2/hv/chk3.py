import re,math,sys
sys.path.insert(0,'/workspace/work/astraAB2/hv')
from fractions import Fraction as F
from chk import h_exact
T=open('/workspace/work/astraAB2/AstraAB-089-170.txt').read()
tabs=set()
for m in re.finditer(r'\((\d+(?:,\s*\d+){2,11})\)',T):
    v=tuple(int(x) for x in m.group(1).replace(' ','').split(','))
    if len(set(v))==len(v) and 0 not in v: tabs.add(v)
for v in sorted(tabs,key=lambda x:(len(x),x)):
    N=len(v)+1
    if max(v)>600 or len(v)>9: print(N,v,'SKIP(big)'); continue
    h,t=h_exact(v); print(N,v,'h=',h,'t=',t,'safe' if h>=F(1,N) else 'NO-SAFE')
