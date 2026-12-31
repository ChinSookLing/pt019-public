"""Two speeds of order change. Comparisons are TEST only."""
from gate21 import forge,combined,walk,ok,window,prefix
from fractions import Fraction as F
from math import ceil
from audit21 import first
if not __debug__:raise RuntimeError

def clocks(V,limit):
    n=len(V)+1;k=n//2
    s,b=V[:-k],V[-k:];t=F(0)
    for j in range(limit):
        a,_=walk(n,s,t);t,_=walk(n,b,a)
        if ok(n,s,t):return t,j+1
    return None,limit
def special(K):
    v=(1,K-43,K-10,K-5,K,K*K)
    z=ceil(F(44*(K-43),301)+F(1,7))
    s=(z+F(43,7))/K
    t=s+F(1,7*K*K)
    assert s==window(7,v[1:-1],F(1,7),F(1,5),1)[0]
    assert forge(v)[0] is None
    result,name,extra=combined(v)
    assert name=='prefix' and extra[0]==1 and result==t and ok(7,v,t)
    return v,s,t

for i in range(100,180):
    v,s,t=special(42*i)
    assert first(7,v[0:-1],F(1,7),s)==s
    assert not ok(7,v,s) and v[-1]*s%1==0
print('three-scale small',80)
for i in (100,1000,10000):
    v,s,t=special(42*i)
    ans,count=clocks(v,20000)
    assert ans==t
    print('K',v[-2],'paired iterations',count,'first',t)
for i in (50,512,2048,4096):
    v,s,t=special(42*2**i)
    print('K bits',v[-2].bit_length(),'W bits',v[-1].bit_length(),'d bits',t.denominator.bit_length())
for m in (1,2,10,100,1000,2**4096):
    v=(1,3,4,5,30*m)
    t=F(13,30)+F(1,180*m)
    assert clocks(v,2)==(t,2)
    assert forge(v)[0] is None
print('six runner paired jumps',6)
for V in ((8,23,34,98),(6,24,28,106,193),(4,19,44,53,71,106),(7,36,61,89,105,143,165)):
    t,n,meta=combined(V)
    print('combined',V,t,n)
    assert t is None
    ans,j=clocks(V,2)
    assert j==2 and ans is not None and first(len(V)+1,V,F(0),ans)==ans
    print("paired",j,ans)

