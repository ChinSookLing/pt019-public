from fractions import Fraction as F
import random, math
def d(x): f=x-math.floor(x); return min(f,1-f)
random.seed(2)
# (A) identity
bad=0
for _ in range(20000):
    u1,u2=sorted(random.sample(range(1,60,2),2)); s=F(random.randint(0,9999),10000)
    lhs=max(min(d(u*(s+k)/2) for u in (u1,u2)) for k in (0,1))
    rhs=(1-d(F(u2-u1,2)*s)-d(F(u2+u1,2)*s))/2
    bad+= lhs!=rhs
print('identity (A) 20000 random, mismatch',bad)
# family parents (1,2,3,4,24h)
for h in range(1,13):
    t=F(1,5) if h%5 else F(1,5)+F(1,144*h)
    ok=all(d(v*t)>=F(1,6) for v in (1,2,3,4,24*h)); print('h',h,ok,end='; ')
print()
print('N-2 CE parent (1,2,4,6,7,8,10) t=3/16:',[str(d(v*F(3,16))) for v in (1,2,4,6,7,8,10)])
