from fractions import Fraction
import sys
def hit(N,V,maxD=None):
    # endpoints test: candidate t=(N k+1)/(N w)
    V=[abs(v) for v in V]
    for w in sorted(set(V)):
        for k in range(w):
            if 2*(N*k+1)>N*w: continue
            a=N*k+1; d=N*w
            if all(N*min((a*v)%d,d-(a*v)%d)>=d for v in V): return Fraction(a,d)
    return None
if __name__=="__main__":
 for N,V in [(6,[6,10,15,1,1]),(8,[5,7,11,13,17,19,23])]:
    print(N,V,hit(N,V))
