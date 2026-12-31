"""Deterministic tests and export. The R21 solver only supplies controls."""
from gate21 import combined
from gate22 import first
from lift22 import forge,lift
from audit22 import first_ref
from fractions import Fraction as F
from math import ceil
import json,random
R=random.Random(20261217)
if not __debug__:raise RuntimeError
examples=[
((8,23,34,98),F(11,170)),
((6,24,28,106,193),F(31,636)),
((4,19,44,53,71,106),F(8,133)),
((7,36,61,89,105,143,165),F(11,280)),
((1,4157,4190,4195,4200,17640000),F(18055801,123480000)),
((12782735067,52956711763,74098394437,96015415931,118158868381,129859329600),F(15,518688761059))]
receipts=[]
for i,(V,target) in enumerate(examples):
    t,e,q,z,log=first(V)
    assert t==target and e
    if i<4:assert combined(V)[0] is None and t==first_ref(V)
    print(V,t,z)
    receipts.append(dict(V=V,t=str(t),exact=e,pending=str(q),log=log))
for h in [0,40,512,4096]:
    K=42*(100 if not h else 1<<h)
    V=(1,K-43,K-10,K-5,K,K*K)
    t,e,q,z,log=first(V)
    goal=F(7*ceil(F(44*(K-43),301)+F(1,7))+43,7*K)+F(1,7*K*K)
    assert e and t==goal
    print('R21 K^2 bits',V[-1].bit_length(),z)
maxsize=0;tested=0;largest=0
for h in [14,32,65,128]:
    for _ in range(32):
        X=R.randrange(2**h,2**(h+1));Y=R.randrange(2**h,2**(h+1))
        V=[]
        for _ in range(R.randrange(2,10)):
            while True:
                w=R.randint(-2,2)*X+R.randint(-2,2)*Y+R.randint(-2,2)
                if w:V.append(w);break
        t,e,q,z,log=first(V,B=8,A=2)
        assert e and t is not None
        tested+=1;largest=max(largest,max(map(abs,V)).bit_length())
        maxsize=max(maxsize,z.get('max_lines',0))
print('two scales',tested,'max speed bits',largest,'max lines',maxsize)
V=(1,777889,4963406,56640633,57858815,63590982)
t,e,q,z,log=first(V)
assert t is None and not e
print('full anchor OPEN',q)
a,tag,_=forge(V)
assert tag==(2,1,V[2])
a2,g=lift(V,F(1,2),F(1,V[2]))
assert a==a2 and g['singles']>=g['M']+1>g['cost']
print('phase rescue',a,tag,g)
receipts.append(dict(V=V,t=str(a),exact=False,pending=str(q),log=log,gate=tag,grid=g))
with open("cases22.json","w") as out:json.dump(receipts,out,indent=1);out.write("\n")

