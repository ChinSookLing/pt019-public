from fractions import Fraction as F
def fd(x): x=x%1; return min(x,1-x)
def ok(V,t,th): return all(fd(v*t)>=th for v in V)
# CE I: N=4, V=(3,15,16), delete 16; K={5/9}, J=[11/20,7/12]
N=4;V=[3,15,16];C=[3,15]
s=F(5,9); print("I: s strong child",ok(C,s,F(1,3)), "16s",16*s)
for b in (F(35,64),F(37,64)):
  print(" b",b,"parent ok",ok(V,b,F(1,4)),"same winding",all(int(v*s)==int(v*b) for v in C), [ (v*b)%1 for v in V])
# strong set near 5/9 for child: scan fine grid
import itertools
grid=[F(k,9*64*20) for k in range(9*64*20)]
Kc=[t for t in grid if ok(C,t,F(1,3)) and F(1,2)<t<F(3,5)]
print(" child strong near:",min(Kc) if Kc else None,max(Kc) if Kc else None)
# CE II: N=5, V=(1,3,5,11), delete 11
N=5;V=[1,3,5,11];C=[1,3,5]
print("II: K ends strong",ok(C,F(9,20),F(1,4)),ok(C,F(11,20),F(1,4)),"1/2 parent ok",ok(V,F(1,2),F(1,5)))
print(" b-",F(24,55),"b+",F(31,55),"J",F(11,25),F(14,25))
