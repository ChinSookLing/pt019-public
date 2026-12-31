from fractions import Fraction as F
import itertools, random
N=9
def nb(x):
    lo=(0,1);hi=(1,1)
    while True:
        m=(lo[0]+hi[0],lo[1]+hi[1])
        if m[1]>N: return lo,hi
        if F(*m)==x: return None
        if F(*m)<x: lo=m
        else: hi=m
for v,k,exp in [(11,3,(4,7,1,1)),(13,3,(9,4,1,1)),(13,4,(7,3,1,2)),(14,5,(3,8,2,1))]:
    (c,d),(f,e)=nb(F(k,v)); a=f*v-e*k; b=d*k-c*v
    print(v,k,'(d,e,a,b)=',(d,e,a,b),'expected',exp,'match',(d,e,a,b)==exp,
          '| d contains',N*b+d<=v,'e contains',N*a+e<=v, 'v=ad+be',v==a*d+b*e)
random.seed(3); bad=0; tested=0
for _ in range(4000):
    m=random.randint(2,6); pts=range(m+1)
    S=[set(random.sample(pts,random.randint(2,m+1))) for _ in range(m)]
    if set().union(*S)!=set(pts): continue
    ok=all(len(set().union(*[S[i] for i in J]))>=len(J)+1 for r in range(1,m+1) for J in itertools.combinations(range(m),r))
    if not ok: continue
    for r in range(1,m):
        for J in itertools.combinations(range(m),r):
            UJ=set().union(*[S[i] for i in J])
            if len(UJ)==len(J)+1:
                tested+=1
                rest=set().union(*[S[i] for i in range(m) if i not in J])
                if not rest&UJ: bad+=1
print('item2 tight proper J tested',tested,'outside union misses U_J',bad)
