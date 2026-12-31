from glue import *
def make(C,g):
    m=len(C)+2;N=m+1
    Y=sorted(set(C)|{s-g for s in C if s>g})
    parts0=[]
    for p,l,r in cells(C,m):
        if l>F(1,2):continue
        a,b=band(C,p,N)
        for h in range(ceil(g*l-1+F(2,m)),floor(g*r+1-F(2,m))+1):
            ys=tuple(y for y in Y if interval(l,r,y,g,h,m))
            if not ys:continue
            L=max(a,(h-1+F(2,N))/g); R=min(b,(h+1-F(2,N))/g)
            X=max(0,g*L-h)-1+F(1,N)
            Z=min(0,g*R-h)-F(1,N)
            assert R>L
            parts0.append((p,h,ys,L,R,X,Z))
    return parts0
def allbad(C,g):
    m=len(C)+2; N=m+1
    lo=max(max(C)+1,g//2+1)
    H=make(C,g)
    assert H
    hi=max(lo,min(ceil((1+X-Z)/(R-L)) for p,h,ys,L,R,X,Z in H))
    bad=[]
    for w in range(lo,hi):
        if not any(ceil(w*L+X)<=floor(w*R+Z) for p,h,ys,L,R,X,Z in H):bad.append(w)
    return lo,hi,bad
if __name__=='__main__':
    for V in inputs():
        if fastest(V):continue
        C=V[:-2]; w,v=V[-2:]
        lo,hi,bad=allbad(C,v-w)
        print(C,v-w,lo,hi,bad,[w1 for w1 in bad if not fastest(C+(w1,w1+v-w))])
