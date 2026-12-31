exec(open('verify_neon.py').read().split('hits=collections.Counter()')[0])
import itertools,math
opens=[]
for V in itertools.combinations(range(1,41),5):
    if math.gcd(*V)!=1: continue
    br=branches(V)
    if not any(ok(V,t%1) for ts in br.values() for t in ts if t is not None and 0<t%1): opens.append(V)
def astra(V):
    m3=[v for v in V if v%3==0]
    if len(m3)!=1 or m3[0]%6: return False
    M=m3[0]; return len({v for v in V if v>M})>=2
a=[V for V in opens if astra(V)]
allA=sum(1 for V in itertools.combinations(range(1,41),5) if math.gcd(*V)==1 and astra(V))
print('neon open',len(opens),'also meet Astra cond',len(a),'Astra-cond tables total',allA)
print(a[:15])
open('overlap.txt','w').write('\n'.join(map(str,a)))
