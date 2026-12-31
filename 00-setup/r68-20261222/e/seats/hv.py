from fractions import Fraction as F
def d(x): x=x%1; return min(x,1-x)
C=[1,2,3,4,5,7,8,9,10,11,12,13]; v=C+[46]
th=F(1,14)
print("1/14 min", min(d(F(1,14)*x) for x in v), "4/25 min", min(d(F(4,25)*x) for x in v))
lo,hi=F(29,182),F(9,56)
# breakpoints of all d(xt) in [lo,hi]: multiples of 1/(2x)
pts={lo,hi}
for x in v:
    k=int(lo*2*x)
    while F(k,2*x)<=hi:
        if F(k,2*x)>=lo: pts.add(F(k,2*x))
        k+=1
pts=sorted(pts); m=min(min(d(p*x) for x in v) for p in pts)
print("interval min over breakpoints", m, m>=th)
# kernel peak: max over t of min_C d; exact via candidates j/(x+y), j/(2x)
cand=set()
for x in C:
  for y in C:
    s=x+y
    for j in range(s+1): cand.add(F(j,s))
  for j in range(2*x+1): cand.add(F(j,2*x))
best=max(cand,key=lambda t:min(d(t*x) for x in C)); M=min(d(best*x) for x in C)
print("kernel peak", M, sorted(t for t in cand if min(d(t*x) for x in C)==M))
# P68 failure at peak: rows 11,12,46 bound 46/11*(2/23-1/14)
print("bound", F(46,11)*(F(2,23)-F(1,14)), F(5,77))
