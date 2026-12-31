import re,math
from fractions import Fraction as F
from chk import h_exact
T=open('AstraAB-2026-12-30.txt').read()
tabs=set()
for m in re.finditer(r'\((\d+(?:,\s*\d+){2,9})\)',T):
    v=tuple(int(x) for x in m.group(1).replace(' ','').split(','))
    if max(v)<=500 and len(set(v))==len(v): tabs.add(v)
for v in sorted(tabs,key=lambda x:(len(x),x)):
    N=len(v)+1
    if math.prod(v)>10**14: continue
    h,t=h_exact(v)
    print(N,v,'h=',h,'t=',t,'safe' if h>=F(1,N) else 'NO-SAFE')
# Scene 086 identity on random tables
import random
random.seed(5); bad=0
for _ in range(300):
    n=random.randint(2,7); V=random.sample(range(1,40),n); S=sum(V)
    c=sorted(F(k,v) for v in V for k in range(v))
    lhs=sum(1-c[j-1]-c[S+n-j-1] for j in range(n,S+1))
    rhs=1+2*sum(c[:n-1])
    if lhs!=rhs: bad+=1
print('identity086 random 300 bad',bad)
u,w=31,34
rows=[(7,26),(9,24),(10,23),(19,13),(20,12),(27,4),(28,3),(29,2),(30,1)]
X=[(u*w-w*k-u*l)//math.gcd(u,w) for k,l in rows]; print('088 X',X,sum(X),'H',(u+w-1)//7)
