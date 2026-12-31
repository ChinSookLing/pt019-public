"""Standalone finite comparison. Only Python standard library."""
from fractions import Fraction as F
import json
V=(1,840,654998400,46623860000,72017630000,8629073000000,611348400000000)
a,D=612076196658169,4890787200000000
s=F(655778161,5239987200)
t=F(a,D)
assert s==F(841,6720)+F(1,8*V[2])
assert V[2]*F(841,6720)%1==0 and 840*F(1,8)%1==0
print('residues',[(w*a)%D for w in V])
def ok(x):
    return all(8*min(x*w%1,-x*w%1)>=1 for w in V)
assert ok(t) and not ok(s)
count=0
for w in V:
    for k in range(s*w//1,t*w//1+1):
        x=F(8*k+1,8*w)
        if s<=x<t:
            assert not ok(x)
            count+=1
print('earlier endpoints from s',count)
assert ok(F(612076196664617,D))
data=json.load(open('cases23.json'))
assert len(data)==9
for item in data:
    W=item['V']
    row=item['rows'][-1]
    if 't' in row:
        assert all(8*min(w*F(row['t'])%1,-w*F(row['t'])%1)>=1 for w in W)
# Verify all 9 by a bounded endpoint comparison after at most 6 single jumps.
for item in data:
    W=item['V']
    y=F(1,8)
    target=F(item['rows'][-1].get('t',{119:'3155667481/25215321600',176:'594985974407217/4754228000000000'}.get(item['i'])))
    def valid(z):return all(1<=8*(v*z%1)<=7 for v in W)
    assert valid(target)
    for _ in range(6):
        bad=[w for w in W if not 1<=8*(w*y%1)<=7]
        if not bad:break
        v=min(bad)
        y=F(8*((v*y+F(1,2))//1)+1,8*v)
    assert y<=target and (y==target or not valid(y))
    assert (target-y)*max(W)<10**6
    c=0
    for w in W:
        for k in range(y*w//1,target*w//1+1):
            x=F(8*k+1,8*w)
            if y<=x<target:
                assert not valid(x)
                c+=1
    assert y==target
    print(item['i'],target,c)
