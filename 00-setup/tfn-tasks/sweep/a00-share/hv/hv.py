from fractions import Fraction as Fr
def mn(V,t):
  D=t.denominator;a=t.numerator;best=D
  for v in V:
    r=(a*v)%D; best=min(best,r,D-r)
  return Fr(best,D)
# §3 N=480
V=set(range(1,241))-{1,4}-set(range(131,186))|(set(range(482,961,2))-{484})|set(range(481,594,2))
a=len(set(range(1,241))-V); print('N480 rows',len(V),'a',a,'divisors ok',all(any(v%q==0 for v in V) for q in range(2,481)),'643,647 absent',643 not in V and 647 not in V, pow(643,-1,1290), mn(V,Fr(967,1290)))
# §5.2 N=64
V=(set(range(1,64))-{59,63})|{118,126}
print('N64', mn(V,Fr(47,126)), [v for v in V if mn([v],Fr(47,126))<=Fr(1,64)], mn(V,Fr(125,127)), mn(V,Fr(125,127))>Fr(1,64))
# §6 m=16384
m=16384;b=m-4;C=(set(range(1,m))-{b})|{2*b};V=C|{49152}
t=Fr(24577,402677760); print('m16384', mn(V,t), mn(V,t)==Fr(1,m+1))
# §7 N=65536
V=set(range(1025,66556))|set(range(163837,163841)); print('N65536 rows',len(V), mn(V,Fr(133119,133121)), 1 not in V, 66560 not in V, 66561 not in V)
