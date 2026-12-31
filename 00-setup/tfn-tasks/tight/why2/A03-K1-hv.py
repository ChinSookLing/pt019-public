from fractions import Fraction as F
def strict(V,N):
    th=F(1,N); pts={F(0),F(1)}
    for v in V:
        for k in range(v+1):
            for e in (k-th,k+th):
                x=e/v
                if 0<=x<=1: pts.add(x)
    pts=sorted(pts)
    for a,b in zip(pts,pts[1:]):
        t=(a+b)/2
        if all(min((v*t)%1,1-(v*t)%1)>th for v in V): return True
    return False
bad=[];cnt=0
for N in range(5,15):
    for b in range(1,N):
        for c in list(range(1,2*N+3))+[5*N+1,7*N-1]:
            V=[x for x in range(1,N) if x!=b]+[c*N]; cnt+=1
            if not strict(V,N): bad.append((N,b,c))
print(cnt,"bad",bad[:10])
