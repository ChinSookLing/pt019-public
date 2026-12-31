import math
def votes(V,d,N):
    tot=0
    for v in V:
        if v%d==0: continue
        g=math.gcd(v,d); e=d//g; tot+=g*math.ceil(2*e/N)
    return tot
V9=(1,230,15,196,36,780,816,924)
print('N9', {d:votes(V9,d,9) for d in (2,3,4,6,12)})
V25=[721,1321,2286,3006,1925,3483,1330]+[30*h for h in range(6,22)]
worst=0
for d in range(2,4000):
    if 30%d==0: continue
    c=sum(1 for v in V25 if v%d==0)
    if c>worst: worst=c; wd=d
print('25: max fixed among first 23 with d∤30:',worst,'at d',wd)
# with last row 660+3600k, check minimal moving count over d for k range
mn=99
for k in range(0,20):
    V=V25+[660+3600*k]
    for d in range(2,4000):
        if 30%d==0: continue
        m=sum(1 for v in V if v%d)
        if m<mn: mn=m; at=(k,d)
print('min moving rows',mn,at)
