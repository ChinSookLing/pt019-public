from fractions import Fraction as F
def ok(t,V):
    N=len(V)+1
    for v in V:
        x=(t*v)%1; d=min(x,1-x)
        if N*d<1: return False
    return True
V=(10,-40,-130,230,-1,19,186); t=F(4,30)
print("G3a t=4/30",ok(t,V),[ (4*v)%30 for v in V])
print("k=0 1/30",ok(F(1,30),V))
X=(1,4,13,23,4); print("child 1/3 N=6",ok(F(1,3),X))
for V in [(1,994,997,1000),(-997,1,1000,-994)]: print("C14c",ok(F(1171,5000),V))
K=1000; import math
a=math.ceil(F(7*K,30)-F(1,5)); print("t*",(a+F(1,5))/K)
print("CE1 13/60",ok(F(13,60),(20,30,40,50,1,49,48)),"CE2",ok(F(13,60),(10,30,40,50,1,11,6)))
print("1/42 orig",ok(F(1,42),(12,96,138,150,35,133,139)))
