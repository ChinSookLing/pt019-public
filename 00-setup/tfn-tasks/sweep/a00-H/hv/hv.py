from fractions import Fraction as F
def d(x): x=x-int(x//1); return min(x,1-x)
def M(V,t): return min(d(v*t) for v in V)
C=(1,2,3,4,5,7); 
# safe set of C at threshold 1/7 near [8/49,6/35]: scan grid 1/(49*35*8)
den=49*35*8*3; pts=[F(k,den) for k in range(den//2+1) if M(C,F(k,den))>=F(1,7)]
seg=[p for p in pts if F(1,7)<=p<=F(1,5)]; print("C@1/7 seg",min(seg),max(seg))
seg=[F(k,den) for k in range(den//2+1) if M(C,F(k,den))>=F(1,8) and F(1,7)<=F(k,den)<=F(1,5)]; print("C@1/8 seg",min(seg),max(seg))
print("12t range",12*F(9,56),12*F(7,40), F(15,8),F(17,8))
V=(1,2,3,4,5,7,12); print("M(V,1/8)",M(V,F(1,8)))
print("N5 M(1,2,3,5;1/4)",M((1,2,3,5),F(1,4)))
