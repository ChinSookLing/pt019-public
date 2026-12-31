import sys, time
sys.path.insert(0, sys.argv[1]); sys.path.insert(1, sys.argv[2])
import lr7ip as S
from fractions import Fraction as F
for e in (55,60,100):
    Q=2**e
    for name,u in (("XS0",(3,5,11,14,3*Q+5,3*Q+8)),("A00",(1,2,3,4,Q,Q+1))):
        t=time.time(); r=S.solve(list(u))
        print(name,e,r if not isinstance(r,dict) else {k:(v if k!='stats' else '...') for k,v in r.items()})
